# NASA Earthdata

> The umbrella for NASA's Earth science data — most of the planetary atmospheric, hydrology, biosphere, and cryosphere products live here, plus Landsat (in partnership with USGS).

## At a glance

| Field | Value |
|---|---|
| **Operator** | NASA Earth Science Data and Information System (ESDIS), via 12 DAACs |
| **Cost** | Free |
| **Terms** | Mostly public domain (U.S. government work) — per-product attribution requested |
| **Auth** | Free Earthdata Login account; some products require additional EULA acceptance |
| **APIs** | CMR (Common Metadata Repository) search; per-DAAC OPeNDAP, Harmony, AppEEARS |

## What it's good for

- NASA-specific products: MODIS, VIIRS, ECOSTRESS, EMIT, GEDI, ICESat-2, GPM, OCO-2/3, MISR, AIRS, SMAP.
- Long-term climate and atmospheric records.
- Custom subsetting, regridding, and reprojection via Harmony for many datasets.
- Tabular point-extraction over time series via AppEEARS — friendly for non-engineers.

## What it's not good for

- Sentinel data — go to [Copernicus Data Space](copernicus-data-space.md) instead.
- "Just give me a notebook" cloud-native workflow — MPC and Earth Engine are easier starting points.

## How to access

### CMR search (Python)
```python
import requests

r = requests.get(
    "https://cmr.earthdata.nasa.gov/search/granules.json",
    params={
        "short_name": "MOD13Q1",          # MODIS NDVI 16-day 250 m
        "version": "061",
        "bounding_box": "-100.5,40.0,-100.4,40.1",
        "temporal": "2024-06-01T00:00:00Z,2024-08-31T23:59:59Z",
        "page_size": 50,
    },
)
granules = r.json()["feed"]["entry"]
```

### `earthaccess` (recommended Python helper)
```python
import earthaccess

earthaccess.login()
results = earthaccess.search_data(
    short_name="MOD13Q1",
    version="061",
    bounding_box=(-100.5, 40.0, -100.4, 40.1),
    temporal=("2024-06-01", "2024-08-31"),
)
files = earthaccess.download(results, "./data")
```

### AppEEARS (point/area extraction, no code)
[appeears.earthdatacloud.nasa.gov](https://appeears.earthdatacloud.nasa.gov/) — submit an AOI/point and date range, get a CSV/NetCDF back. Excellent for time series.

## Useful product short names

| Short name | What it is |
|---|---|
| `MOD13Q1` | MODIS NDVI/EVI 16-day 250 m |
| `MOD11A1` | MODIS LST 1 km daily |
| `VNP46A2` | VIIRS Black Marble nightlights daily |
| `ECO_L2_LSTE` | ECOSTRESS land surface temperature 70 m |
| `EMITL2ARFL` | EMIT surface reflectance hyperspectral |
| `EMITL2BCH4PLM` | EMIT methane plume detections |
| `GEDI02_A` | GEDI L2A canopy heights |
| `ATL08` | ICESat-2 land/vegetation heights |
| `IMERG` | GPM precipitation 0.1° half-hourly |
| `SMAP_L3_SM_P_E` | SMAP soil moisture passive enhanced |

Catalog: [Earthdata Search](https://search.earthdata.nasa.gov/).

## Gotchas

- **Earthdata Login is per-app.** Some DAACs require a separate EULA acceptance the first time.
- **NetCDF/HDF format dominance.** Many NASA products are HDF or NetCDF, not COG. Use `xarray` with `engine="netcdf4"` or `"h5netcdf"`.
- **Grid systems vary by product.** MODIS sinusoidal, EASE-grid for some products, geographic for others.

## Related entries

- [`stac.md`](stac.md) — many NASA products are now in STAC catalogs (e.g., NASA Earthdata Cloud STAC)
- `01-data-sources/satellite-other/viirs-nightlights.md`
- `01-data-sources/satellite-thermal/ecostress.md`

## References

- [Earthdata home](https://www.earthdata.nasa.gov/)
- [Earthdata Search](https://search.earthdata.nasa.gov/)
- [`earthaccess` Python](https://earthaccess.readthedocs.io/)
- [DAAC list](https://www.earthdata.nasa.gov/eosdis/daacs)
- [AppEEARS](https://appeears.earthdatacloud.nasa.gov/)
