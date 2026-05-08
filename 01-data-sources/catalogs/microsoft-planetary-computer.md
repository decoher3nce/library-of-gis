# Microsoft Planetary Computer

> The single best free starting point for cloud-native EO work in Python. STAC catalog + signed asset URLs + free compute Hub.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Microsoft AI for Earth |
| **Cost** | Free for catalog + asset access; Hub compute free with approval |
| **Terms** | Per-collection terms (Copernicus open, Landsat public domain, etc.) |
| **Data hosting** | Azure Blob Storage |
| **Auth** | None for browsing; SAS token signing for asset reads |
| **Catalog scope** | 100+ datasets — Sentinel-1/2/3/5P, Landsat, MODIS, NAIP, ESA WorldCover, JRC GSW, ERA5, NASADEM, ALOS, Cop-DEM, GBIF, and many more |

## What it's good for

- Default Python notebook environment for any EO question against the major free missions.
- Skipping the download step — read COGs directly from blob storage with rasterio/rioxarray/stackstac.
- Composites and time series at AOI scale without spinning up your own infra.
- Hub provides a free Jupyter environment with all the geospatial libraries pre-installed (subject to approval).

## What it's not good for

- Continental-scale aggregation that doesn't fit in a single dask cluster — Earth Engine is better.
- Strictly canonical Sentinel L2A products with full QA — go to [Copernicus Data Space](copernicus-data-space.md).
- Workflows where data must stay on your own infra — use AWS Open Data buckets directly.

## How to access

```python
import pystac_client
import planetary_computer

catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)

search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=[-100.5, 40.0, -100.4, 40.1],
    datetime="2024-07-01/2024-07-31",
    query={"eo:cloud_cover": {"lt": 20}},
)

items = list(search.items())
print(f"{len(items)} scenes")
print(items[0].assets["B04"].href)  # signed URL ready to read
```

To stack to xarray:
```python
import stackstac
da = stackstac.stack(items, assets=["B04", "B08"], resolution=10)
```

## Useful collections (selection)

| Collection ID | What it is |
|---|---|
| `sentinel-2-l2a` | Sentinel-2 surface reflectance, 10/20/60 m, 2015–present |
| `sentinel-1-rtc` | Sentinel-1 radiometrically terrain corrected, 10 m, 2014–present |
| `landsat-c2-l2` | Landsat Collection 2 Level-2 surface reflectance, 30 m + thermal |
| `modis-09Q1-061` | MODIS surface reflectance 8-day, 250 m |
| `cop-dem-glo-30` | Copernicus DEM 30 m global |
| `nasadem` | NASADEM (improved SRTM) 30 m |
| `esa-worldcover` | 10 m global land cover |
| `io-lulc-9-class` | Impact Observatory land cover (annual) |
| `jrc-gsw` | JRC Global Surface Water |
| `naip` | NAIP aerial — 60 cm CONUS |
| `hgb` | Harmonized global biomass |
| `chloris-biomass` | Annual biomass for tropical regions |
| `era5-pds` | ERA5 reanalysis on AWS mirrored |

Full list: [planetarycomputer.microsoft.com/catalog](https://planetarycomputer.microsoft.com/catalog).

## Gotchas

- **SAS tokens expire.** Sign URLs late, not early. The `sign_inplace` modifier handles this for fresh searches.
- **Egress fees** if you process from outside Azure at scale. For small AOIs no concern.
- **Different collections expose different asset names.** `sentinel-2-l2a` uses `B04`/`B08`; `landsat-c2-l2` uses `red`/`nir08`.
- **Hub access requires approval.** Apply at the [Hub access page](https://planetarycomputer.microsoft.com/account/request).

## Related entries

- [`stac.md`](stac.md) — the underlying spec
- [`aws-open-data.md`](aws-open-data.md) — alternative for cloud-native COG access
- [`copernicus-data-space.md`](copernicus-data-space.md) — canonical Sentinel source

## References

- [Planetary Computer home](https://planetarycomputer.microsoft.com/)
- [Catalog](https://planetarycomputer.microsoft.com/catalog)
- [`planetary-computer` Python package](https://github.com/microsoft/planetary-computer-sdk-for-python)
- [Examples gallery](https://planetarycomputer.microsoft.com/docs/quickstarts/reading-stac/)
