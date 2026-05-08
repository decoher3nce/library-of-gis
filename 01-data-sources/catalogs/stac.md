# STAC — SpatioTemporal Asset Catalog

> Open spec for cataloging geospatial assets. Learn this one pattern and you can search 90% of modern free-data sources.

## At a glance

| Field | Value |
|---|---|
| **Spec governance** | Open, community-driven (STAC Project Steering Committee) |
| **License (spec)** | Apache 2.0 |
| **Current version** | 1.x (check [stacspec.org](https://stacspec.org)) |
| **Implementations** | Microsoft Planetary Computer, AWS Earth Search, USGS, Element 84, Radiant Earth, Maxar, Planet, etc. |

## What it is

STAC defines a small JSON schema for describing geospatial assets — a `Catalog` contains `Collections`, which contain `Items`, which contain `Assets` (files like a GeoTIFF). A `STAC API` (search endpoint) lets you filter Items by bbox, datetime, and properties.

The crucial insight: **the catalog metadata is independent of the data hosting**. You query a STAC API to find Items, then download (or stream) the underlying assets from wherever they live (S3, Azure Blob, etc).

## Why it matters

Before STAC, every data provider had a custom API. Now most of them speak STAC, so a single Python pattern works against many sources.

## Minimal Python pattern

```python
import pystac_client

# Open any STAC API endpoint
catalog = pystac_client.Client.open("https://earth-search.aws.element84.com/v1")

# Search
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=[-100.5, 40.0, -100.4, 40.1],
    datetime="2024-06-01/2024-08-31",
    query={"eo:cloud_cover": {"lt": 30}},
)

# Iterate Items
for item in search.items():
    print(item.id, item.properties["eo:cloud_cover"], item.assets["red"].href)
```

For Microsoft Planetary Computer add `planetary_computer.sign_inplace` to handle SAS-token signing — see [`microsoft-planetary-computer.md`](microsoft-planetary-computer.md).

## Companion libraries

| Library | Purpose |
|---|---|
| [`pystac`](https://pystac.readthedocs.io/) | Read/write STAC objects |
| [`pystac-client`](https://pystac-client.readthedocs.io/) | Search a STAC API |
| [`stackstac`](https://stackstac.readthedocs.io/) | Turn search results into a `xarray.DataArray` (lazy via dask) |
| [`odc-stac`](https://odc-stac.readthedocs.io/) | Same idea, integrates with Open Data Cube |
| [`stactools`](https://stactools.readthedocs.io/) | Build STAC items for your own data |
| [`titiler`](https://devseed.com/titiler/) | Dynamic tile server over COGs from STAC |
| [`pgstac`](https://github.com/stac-utils/pgstac) | PostgreSQL backend for hosting your own STAC API |

## Known STAC endpoints (cheat sheet)

```
Microsoft Planetary Computer   https://planetarycomputer.microsoft.com/api/stac/v1
AWS Earth Search v1            https://earth-search.aws.element84.com/v1
USGS Landsat                   https://landsatlook.usgs.gov/stac-server
Sentinel Hub                   https://services.sentinel-hub.com/api/v1/catalog/1.0.0
Copernicus Data Space          https://stac.dataspace.copernicus.eu/v1
Radiant Earth MLHub            https://api.radiant.earth/mlhub/v1
EOX (xCube)                    https://stac.eox.at
```

## Gotchas

- **Asset URLs may be signed and short-lived.** Microsoft Planetary Computer in particular requires per-asset SAS-token signing. Use the `planetary_computer.sign_inplace` modifier.
- **Bands across providers are not standardized.** "B04" on Sentinel-2 ≠ "red" on Landsat ≠ "B4" on a custom collection. Always read the collection definition.
- **Cloud-cover filtering uses the `eo:cloud_cover` property** — this is per-scene, not per-AOI. Filter further on actual masks during processing.
- **Search by bbox returns Items that *intersect* the bbox**, not Items that contain it. You may need `intersects=` (geometry) for tighter filtering.

## Related entries

- [`microsoft-planetary-computer.md`](microsoft-planetary-computer.md)
- [`google-earth-engine.md`](google-earth-engine.md)
- [`aws-open-data.md`](aws-open-data.md)
- `02-processing/io-and-formats/cogs-cloud-optimized.md`

## References

- [STAC spec](https://github.com/radiantearth/stac-spec)
- [STAC API spec](https://github.com/radiantearth/stac-api-spec)
- [stacspec.org](https://stacspec.org/)
- [stacindex.org](https://stacindex.org/) — directory of public STAC catalogs
