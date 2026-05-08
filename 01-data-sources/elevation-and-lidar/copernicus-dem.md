# Copernicus DEM (GLO-30 / GLO-90)

> The best free global DEM today. Derived from TanDEM-X (X-band InSAR), shipped at 30 m and 90 m. Beats SRTM in most regions.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Airbus / DLR for ESA Copernicus Programme |
| **Cost** | Free |
| **License** | Free, full, and unrestricted use (Copernicus terms; commercial OK) |
| **Source data** | TanDEM-X (X-band SAR, Airbus), 2010–2015 acquisitions |
| **Coverage** | Global, including poles |
| **Spatial resolution** | GLO-30: 30 m (1″ lat at equator); GLO-90: 90 m (3″) |
| **Vertical accuracy** | ~2 m absolute, often better |
| **Reference** | EGM2008 geoid (height above sea level) |
| **Format** | GeoTIFF, tiled 1°×1° |

## What it's good for

- Default DEM for any global workflow today.
- Hydrologic conditioning (with caveats — see gotchas).
- Orthorectification of optical / SAR imagery.
- Slope / aspect / curvature inputs.
- Visualization basemap (hillshade).

## What it's not good for

- Sub-meter accuracy — use lidar (USGS 3DEP for US, OpenTopography for elsewhere).
- Very recent topography — TanDEM-X acquired 2010–2015. Doesn't reflect post-2015 changes (mining, urban growth, glacial retreat).
- Bare-earth in dense canopy — X-band penetrates only the top few meters of canopy. Result is closer to a DSM than a DTM in forests.

## How to access

### MPC
```python
import pystac_client, planetary_computer
catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(collections=["cop-dem-glo-30"], bbox=[-100.5, 40.0, -100.4, 40.1])
items = list(search.items())
```

### AWS Open Data
Bucket `s3://copernicus-dem-30m/` (and 90 m equivalent) — keyed by tile name (`Copernicus_DSM_COG_10_N40_00_W101_00_DEM.tif`).

### Earth Engine
`COPERNICUS/DEM/GLO30`.

## Gotchas

- **DSM, not DTM.** Tree canopies and buildings are *included* in the elevation. Subtract a canopy-height map (Lang et al. 2023, GEDI) for bare-earth approximation.
- **EGM2008 geoid reference** — if your other data is on WGS84 ellipsoid, convert with `pyproj` or expect a 0–100 m offset.
- **Tile boundaries don't align with MGRS** — use STAC search to find the tile(s) covering your AOI.
- **Voids over open ocean** — value is 0 or `nodata` over water. Check before doing math near coastline.

## Related entries

- [`srtm.md`](srtm.md) — predecessor
- [`nasadem.md`](nasadem.md) — improved SRTM, similar quality
- [`arcticdem-rema.md`](arcticdem-rema.md) — better at high latitudes
- `02-processing/elevation-and-terrain/`

## References

- [Copernicus DEM at ESA](https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model)
- [Product handbook (Airbus)](https://docs.sentinel-hub.com/api/latest/data/dem/)
- [MPC collection page](https://planetarycomputer.microsoft.com/dataset/cop-dem-glo-30)
