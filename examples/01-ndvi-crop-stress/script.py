"""
Example 01 — Crop stress monitoring with Sentinel-2 NDVI.

Pipeline:
    Search Sentinel-2 L2A on Microsoft Planetary Computer for an AOI + date range
        ↓ stack red, NIR, SCL bands as a lazy xarray
        ↓ mask clouds via the SCL classification layer
        ↓ NDVI per scene
        ↓ median composite over the date range
        ↓ flag pixels >= K stdevs below the AOI median
    [Output: stress mask GeoTIFF + summary JSON]

Run:
    pip install -r requirements.txt
    python script.py

No authentication required — MPC signs asset URLs on the fly via the
`planetary_computer.sign_inplace` modifier on the STAC client.

Reference: ../../03-insights/agriculture/crop-stress-monitoring.md
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import planetary_computer
import pystac_client
import rioxarray  # noqa: F401  registers .rio accessor on xarray
import stackstac
import xarray as xr

# -----------------------------------------------------------------------------
# Configuration — edit these for your AOI and use case.
# -----------------------------------------------------------------------------
AOI_BBOX = (-100.5, 40.0, -100.4, 40.1)  # (minlon, minlat, maxlon, maxlat)
DATE_RANGE = "2024-06-01/2024-08-31"
MAX_CLOUD_COVER = 30
STRESS_K = 1.0  # stdevs below median to flag as stressed
RESOLUTION = 20  # output meters/pixel; S2 native is 10/20/60

OUT_DIR = Path("out")
STAC_URL = "https://planetarycomputer.microsoft.com/api/stac/v1"

# SCL classes to keep (vegetation, bare, water, unclassified-but-clear)
# See ../../01-data-sources/satellite-optical/sentinel-2.md
SCL_CLEAR = [4, 5, 6, 7]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Search MPC for Sentinel-2 L2A scenes covering AOI + date range
    catalog = pystac_client.Client.open(
        STAC_URL,
        modifier=planetary_computer.sign_inplace,
    )
    search = catalog.search(
        collections=["sentinel-2-l2a"],
        bbox=AOI_BBOX,
        datetime=DATE_RANGE,
        query={"eo:cloud_cover": {"lt": MAX_CLOUD_COVER}},
    )
    items = search.item_collection()
    if len(items) == 0:
        print(
            f"No scenes found for {AOI_BBOX} {DATE_RANGE} cloud<{MAX_CLOUD_COVER}%. "
            "Widen the search.",
            file=sys.stderr,
        )
        return 2

    print(f"Searched scenes: {len(items)}")

    # 2. Stack the bands we need as a lazy xarray (dask-backed)
    stack = stackstac.stack(
        items,
        assets=["B04", "B08", "SCL"],
        bounds_latlon=AOI_BBOX,
        resolution=RESOLUTION,
        epsg=3857,  # Web Mercator for visualization; switch to local UTM for area math
        chunksize=2048,
    )

    # 3. Cloud mask via SCL
    scl = stack.sel(band="SCL")
    clear = scl.isin(SCL_CLEAR)
    red = stack.sel(band="B04").where(clear).astype("float32")
    nir = stack.sel(band="B08").where(clear).astype("float32")

    # 4. NDVI per scene
    ndvi = (nir - red) / (nir + red)
    ndvi = ndvi.rename("ndvi")

    # 5. Median composite over the time dimension
    ndvi_med = ndvi.median(dim="time", skipna=True)
    ndvi_med = ndvi_med.compute()  # materialize from dask graph

    # 6. Flag pixels meaningfully below the AOI median
    aoi_median = float(ndvi_med.median().item())
    aoi_std = float(ndvi_med.std().item())
    stress_threshold = aoi_median - STRESS_K * aoi_std
    stress_mask = (ndvi_med < stress_threshold) & ndvi_med.notnull()

    valid_pixels = int(ndvi_med.notnull().sum().item())
    stressed_pixels = int(stress_mask.sum().item())
    stressed_pct = (stressed_pixels / valid_pixels * 100.0) if valid_pixels else 0.0

    print(f"Used scenes (cloud_cover<{MAX_CLOUD_COVER}%): {len(items)}")
    print(f"AOI median NDVI: {aoi_median:.3f}")
    print(f"Stress threshold (median - {STRESS_K}*std): {stress_threshold:.3f}")
    print(f"Pixels flagged as stressed: {stressed_pct:.2f}% ({stressed_pixels}/{valid_pixels})")

    # 7. Write outputs
    ndvi_out = OUT_DIR / "ndvi_median.tif"
    stress_out = OUT_DIR / "stress_mask.tif"
    summary_out = OUT_DIR / "summary.json"

    ndvi_med.rio.write_crs("EPSG:3857", inplace=True)
    ndvi_med.rio.to_raster(
        ndvi_out,
        driver="COG",
        compress="DEFLATE",
        BLOCKSIZE=512,
        OVERVIEWS="AUTO",
        dtype="float32",
    )
    print(f"Wrote {ndvi_out}")

    stress_mask.astype("uint8").rio.write_crs("EPSG:3857", inplace=True)
    stress_mask.astype("uint8").rio.to_raster(
        stress_out,
        driver="COG",
        compress="DEFLATE",
        BLOCKSIZE=512,
        OVERVIEWS="AUTO",
        dtype="uint8",
        nodata=255,
    )
    print(f"Wrote {stress_out}")

    summary = {
        "aoi_bbox": list(AOI_BBOX),
        "date_range": DATE_RANGE,
        "max_cloud_cover": MAX_CLOUD_COVER,
        "scenes_used": len(items),
        "resolution_m": RESOLUTION,
        "aoi_median_ndvi": aoi_median,
        "aoi_std_ndvi": aoi_std,
        "stress_k": STRESS_K,
        "stress_threshold": stress_threshold,
        "valid_pixels": valid_pixels,
        "stressed_pixels": stressed_pixels,
        "stressed_pct": stressed_pct,
    }
    summary_out.write_text(json.dumps(summary, indent=2))
    print(f"Wrote {summary_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
