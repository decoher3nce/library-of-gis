# Copernicus Data Space Ecosystem (CDSE)

> The authoritative source for Sentinel mission data, plus Copernicus DEM and a growing set of derived products. Replaces the legacy SciHub.

## At a glance

| Field | Value |
|---|---|
| **Operator** | ESA / European Commission (operated by a consortium led by T-Systems) |
| **Cost** | Free (registration required) |
| **Terms** | Free, full, and unrestricted (Copernicus open data policy) |
| **Required citation** | "Contains modified Copernicus Sentinel data [year]" |
| **Auth** | Free CDSE account; OData/STAC/S3 access via tokens |
| **Catalog** | All Sentinels (1, 2, 3, 5P, 6), Copernicus DEM, soon Sentinel-2 NextGen |
| **Compute** | Optional via CDSE Workspaces (paid tiers) — but raw data access is free |

## What it's good for

- **Canonical Sentinel data** — same products as SciHub, with full QA flags and the long-term archive.
- Bulk download workflows (S3 access, OData API).
- When mirrors (MPC, AWS) lag a day or two on the latest acquisition.
- Sentinel-3 (ocean color, SLSTR thermal) and Sentinel-5P (TROPOMI) — better coverage here than at MPC.

## What it's not good for

- "Just give me a notebook" workflows — MPC is friendlier for that.
- Continental aggregations — Earth Engine wins.
- Workflows that need exotic derived products — many are still being added.

## How to access

### STAC API
```python
import pystac_client

catalog = pystac_client.Client.open("https://stac.dataspace.copernicus.eu/v1")
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=[-100.5, 40.0, -100.4, 40.1],
    datetime="2024-07-01/2024-07-31",
)
items = list(search.items())
```

Note: data download from CDSE STAC requires authentication — fetch tokens from the [CDSE auth endpoint](https://documentation.dataspace.copernicus.eu/APIs/Token.html).

### OData API (legacy-style, well documented)
```bash
curl "https://catalogue.dataspace.copernicus.eu/odata/v1/Products?\$filter=Collection/Name eq 'SENTINEL-2'&\$top=10"
```

### S3 access
CDSE exposes data via S3 (`eodata` bucket). Get credentials in account settings, then standard `boto3` / `s3fs` works. Free egress within the CDSE region.

## Useful collections

- `SENTINEL-1` (GRD, SLC, OCN)
- `SENTINEL-2` (L1C, L2A)
- `SENTINEL-3` (OLCI ocean color, SLSTR thermal)
- `SENTINEL-5P` (TROPOMI atmospheric — NO2, CH4, CO, O3, SO2, HCHO, aerosol)
- `SENTINEL-6` (sea surface height)
- `COP-DEM` (GLO-30 global DEM)
- `LANDSAT-5/7/8` mirror

## Gotchas

- **Auth tokens expire fast.** Refresh tokens before bulk downloads.
- **L1C vs L2A.** L1C = top-of-atmosphere; L2A = surface reflectance after Sen2Cor. Most workflows want L2A.
- **Sentinel-2 tile vs scene.** S2 data is tiled in MGRS 100×100 km tiles. AOIs near a tile boundary may need multiple tiles per acquisition.
- **CDSE workspaces are paid.** Free tier is data access only.

## Related entries

- [`stac.md`](stac.md)
- [`microsoft-planetary-computer.md`](microsoft-planetary-computer.md) (mirror that's easier for ad-hoc work)
- `01-data-sources/satellite-optical/sentinel-2.md`
- `01-data-sources/satellite-sar/sentinel-1.md`

## References

- [Copernicus Data Space Ecosystem](https://dataspace.copernicus.eu/)
- [Documentation portal](https://documentation.dataspace.copernicus.eu/)
- [STAC API docs](https://documentation.dataspace.copernicus.eu/APIs/STAC.html)
- [Sentinel mission overviews (ESA)](https://sentinel.esa.int/)
