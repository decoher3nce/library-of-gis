"""
Example 02 — Flood extent mapping with Sentinel-1 SAR.

Pipeline:
    Search Sentinel-1 RTC on Microsoft Planetary Computer for an AOI + pre-event window
        ↓ stack VV, take median of dB backscatter (multi-temporal speckle reduction)
        ↓ threshold low backscatter → pre-event water mask
    Same for post-event window
        ↓ post-event water mask
    Pull JRC Global Surface Water (max-extent layer)
        ↓ permanent water mask
    Flood = post-event water AND NOT permanent water
    [Output: flood mask GeoTIFF + summary JSON]

This is a simplified pipeline. Production work should use Otsu thresholding
within the AOI (not a fixed -17 dB), apply HAND-based hydrologic filtering,
and cross-tabulate against buildings + population for exposure counts.
See ../../03-insights/disaster/flood-mapping.md for the full pattern.

Run:
    pip install -r requirements.txt
    python script.py

No authentication required.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import planetary_computer
import pystac_client
import rioxarray  # noqa: F401  registers .rio accessor
import stackstac
import xarray as xr

# -----------------------------------------------------------------------------
# Configuration — edit for your AOI and event.
# -----------------------------------------------------------------------------
AOI_BBOX = (-95.6, 29.6, -95.4, 29.8)  # near Houston, TX (illustrative)
PRE_DATE_RANGE = "2024-04-01/2024-05-15"
POST_DATE_RANGE = "2024-07-01/2024-07-15"
WATER_THRESHOLD_DB = -17.0  # VV backscatter; refine with Otsu in production
RESOLUTION = 20  # m
EPSG_OUTPUT = 3857  # Web Mercator for visualization

OUT_DIR = Path("out")
STAC_URL = "https://planetarycomputer.microsoft.com/api/stac/v1"


def _km2_per_pixel(epsg: int, res_m: float) -> float:
    """Approximate ground area per pixel in km² for the chosen CRS+resolution."""
    # Both 3857 (Web Mercator) and 326xx (UTM) report meters.
    # For Web Mercator the "meters" distort with latitude; this is approximate.
    return (res_m * res_m) / 1e6


def fetch_vv_db_median(catalog, date_range: str) -> xr.DataArray:
    """Search Sentinel-1 RTC for a date range, stack VV, return dB median composite."""
    search = catalog.search(
        collections=["sentinel-1-rtc"],
        bbox=AOI_BBOX,
        datetime=date_range,
    )
    items = search.item_collection()
    if len(items) == 0:
        raise RuntimeError(
            f"No Sentinel-1 RTC scenes for {AOI_BBOX} {date_range}. "
            "Widen the date range or check coverage."
        )
    print(f"  Scenes found: {len(items)}")

    stack = stackstac.stack(
        items,
        assets=["vv"],
        bounds_latlon=AOI_BBOX,
        resolution=RESOLUTION,
        epsg=EPSG_OUTPUT,
        chunksize=2048,
    )

    # RTC is in linear power (gamma-naught). Convert to dB. Mask zero/negative.
    vv = stack.sel(band="vv").astype("float32")
    vv = vv.where(vv > 0)
    vv_db = 10.0 * np.log10(vv)

    # Median across time = robust speckle reduction
    return vv_db.median(dim="time", skipna=True).compute()


def fetch_jrc_permanent_water(catalog) -> xr.DataArray:
    """Fetch JRC Global Surface Water, return boolean permanent-water mask aligned to AOI."""
    search = catalog.search(
        collections=["jrc-gsw"],
        bbox=AOI_BBOX,
    )
    items = search.item_collection()
    if len(items) == 0:
        raise RuntimeError(f"No JRC GSW tiles for {AOI_BBOX}.")

    print(f"  JRC GSW tiles found: {len(items)}")
    stack = stackstac.stack(
        items,
        assets=["max_extent"],
        bounds_latlon=AOI_BBOX,
        resolution=RESOLUTION,
        epsg=EPSG_OUTPUT,
        chunksize=2048,
    )
    # max_extent is 1 where any-time water observed in record, 0 otherwise (with 255 nodata)
    me = stack.sel(band="max_extent").astype("uint8")
    perm = (me == 1)
    return perm.max(dim="time").compute()  # collapse if multiple tiles


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    catalog = pystac_client.Client.open(
        STAC_URL,
        modifier=planetary_computer.sign_inplace,
    )

    print("Pre-event Sentinel-1:")
    pre_db = fetch_vv_db_median(catalog, PRE_DATE_RANGE)
    print("Post-event Sentinel-1:")
    post_db = fetch_vv_db_median(catalog, POST_DATE_RANGE)
    print("JRC Global Surface Water:")
    permanent = fetch_jrc_permanent_water(catalog)

    # Align all three to the same grid via reproject_match (uses pre as reference)
    post_db = post_db.rio.reproject_match(pre_db)
    permanent = permanent.rio.reproject_match(pre_db).astype(bool)

    water_pre = (pre_db < WATER_THRESHOLD_DB) & pre_db.notnull()
    water_post = (post_db < WATER_THRESHOLD_DB) & post_db.notnull()

    flood = water_post & ~permanent

    # Areas
    pix_km2 = _km2_per_pixel(EPSG_OUTPUT, RESOLUTION)
    pre_water_km2 = float(water_pre.sum().item()) * pix_km2
    post_water_km2 = float(water_post.sum().item()) * pix_km2
    permanent_km2 = float(permanent.sum().item()) * pix_km2
    flood_km2 = float(flood.sum().item()) * pix_km2

    print()
    print(f"Pre-event water (within AOI):              {pre_water_km2:7.2f} km²")
    print(f"Post-event water (within AOI):             {post_water_km2:7.2f} km²")
    print(f"Permanent water (JRC max-extent baseline): {permanent_km2:7.2f} km²")
    print(f"Estimated NEW water (post − permanent):    {flood_km2:7.2f} km²")
    print()
    print("Note: Web-Mercator area is approximate; reproject to local UTM for accurate area.")

    # Write outputs
    for name, arr, nodata in [
        ("water_pre", water_pre.astype("uint8"), 255),
        ("water_post", water_post.astype("uint8"), 255),
        ("flood_mask", flood.astype("uint8"), 255),
    ]:
        out = OUT_DIR / f"{name}.tif"
        arr.rio.write_crs(f"EPSG:{EPSG_OUTPUT}", inplace=True)
        arr.rio.to_raster(
            out,
            driver="COG",
            compress="DEFLATE",
            BLOCKSIZE=512,
            OVERVIEWS="AUTO",
            dtype="uint8",
            nodata=nodata,
        )
        print(f"Wrote {out}")

    summary = {
        "aoi_bbox": list(AOI_BBOX),
        "pre_date_range": PRE_DATE_RANGE,
        "post_date_range": POST_DATE_RANGE,
        "water_threshold_db": WATER_THRESHOLD_DB,
        "resolution_m": RESOLUTION,
        "epsg_output": EPSG_OUTPUT,
        "pre_water_km2": pre_water_km2,
        "post_water_km2": post_water_km2,
        "permanent_water_km2": permanent_km2,
        "new_water_km2": flood_km2,
        "notes": (
            "Areas in Web-Mercator are distorted; reproject AOI to local UTM for "
            "accurate area accounting."
        ),
    }
    summary_out = OUT_DIR / "summary.json"
    summary_out.write_text(json.dumps(summary, indent=2))
    print(f"Wrote {summary_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
