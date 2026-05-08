# AWS Open Data (Registry of Open Data on AWS)

> Free public datasets hosted on S3 — fast, cloud-native, ideal when your compute is on AWS or you want raw COGs to feed your own pipeline.

## At a glance

| Field | Value |
|---|---|
| **Operator** | AWS Public Sector Open Data |
| **Cost** | Data free; egress within AWS region free; egress to internet billed normally |
| **Storage** | S3 buckets, mostly `us-west-2` for big EO datasets |
| **Auth** | None for public buckets; standard AWS for requester-pays |
| **Format bias** | Strongly cloud-native (COG, Zarr, NetCDF) |

## What it's good for

- Streaming COGs directly into rasterio/rioxarray with byte-range reads — no full-scene download.
- Bulk processing on AWS infrastructure with zero egress.
- When you're already on AWS Lambda, ECS, EKS, or SageMaker.

## What it's not good for

- Searching the catalog itself — many datasets lack a STAC API; the [Registry](https://registry.opendata.aws/) is a directory, not a search engine. Pair with Element 84's STAC.
- Workflows that need NASA's Earthdata-Login-protected products.

## How to access

### COG read with rasterio (no download)
```python
import rasterio
url = "s3://sentinel-cogs/sentinel-s2-l2a-cogs/13/T/EE/2024/7/S2A_13TEE_20240715_0_L2A/B04.tif"
with rasterio.Env(AWS_NO_SIGN_REQUEST="YES"):
    with rasterio.open(url) as src:
        window = src.window(*src.bounds)  # or compute from your AOI
        arr = src.read(1, window=window)
```

### Element 84 Earth Search STAC (covers many AWS-hosted EO datasets)
```python
import pystac_client
catalog = pystac_client.Client.open("https://earth-search.aws.element84.com/v1")
search = catalog.search(collections=["sentinel-2-l2a"], bbox=[...], datetime="...")
```

## Notable datasets

| Dataset | Bucket | STAC? |
|---|---|---|
| Sentinel-2 L2A COGs | `sentinel-cogs` | Yes (Element 84) |
| Landsat Collection 2 | `usgs-landsat` (requester-pays for some) | Yes (USGS) |
| Sentinel-1 RTC (ASF) | `sentinel-1-global-coverage` | Yes |
| NAIP | `naip-source` (requester-pays) | Partial |
| NOAA GOES-16/17/18 | `noaa-goes16` etc. | No (use boto3 prefix listing) |
| ERA5 (reanalysis) | `era5-pds` | No (use Zarr / NetCDF directly) |
| ESA WorldCover | `esa-worldcover-s2` | Yes |
| Copernicus DEM 30m | `copernicus-dem-30m` | No (key by tile name) |
| OpenStreetMap planet | `osm-pds` | No |
| Daymet, PRISM climate | various | No |

Browse: [registry.opendata.aws](https://registry.opendata.aws/).

## Gotchas

- **Requester-pays** for some buckets (NAIP, parts of Landsat). You pay for read requests and egress. Set `AWS_REQUEST_PAYER=requester` in the environment.
- **No central STAC for AWS Open Data.** Each dataset has its own access pattern. Check the registry page.
- **Region matters.** Most EO data is in `us-west-2`. Run compute there to avoid egress.
- **`AWS_NO_SIGN_REQUEST=YES`** for public buckets — easy to forget and get permission errors.

## Related entries

- [`stac.md`](stac.md)
- [`microsoft-planetary-computer.md`](microsoft-planetary-computer.md) (Azure equivalent)
- `02-processing/io-and-formats/cogs-cloud-optimized.md`

## References

- [Registry of Open Data on AWS](https://registry.opendata.aws/)
- [Element 84 Earth Search](https://element84.com/earth-search/)
- [AWS Geospatial blog](https://aws.amazon.com/blogs/publicsector/category/industries/aerospace-satellite/)
