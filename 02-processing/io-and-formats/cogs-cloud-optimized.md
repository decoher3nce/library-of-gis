# COG — Cloud Optimized GeoTIFF

> A GeoTIFF organized so HTTP-byte-range readers (rasterio, GDAL ≥ 2.3) can stream just the pixels they need without downloading the whole file. The de facto cloud-native raster format.

## At a glance

| Field | Value |
|---|---|
| **Spec** | Open community spec; OGC standardization in progress |
| **License (spec)** | Open |
| **Container** | Standard GeoTIFF — readers without COG-awareness still work |
| **What makes it COG** | Internal tiling + overview pyramid + IFD ordering at the file head |

## What it solves

Reading a 1 GB GeoTIFF over HTTP without COG = downloading 1 GB.
Reading a 1 GB COG over HTTP for a 256×256 window = downloading ~5 MB.

GDAL with `vsicurl` (or rasterio with an HTTPS URL) issues range-requests against the file. As long as the readers find the right IFD up front (because they're at the start), and the data they want is in tiled blocks (so range requests are coherent), one read = one download.

## Creating COGs

### gdal_translate (modern)
```bash
gdal_translate input.tif output_cog.tif \
  -of COG \
  -co COMPRESS=DEFLATE \
  -co BLOCKSIZE=512 \
  -co OVERVIEWS=AUTO \
  -co OVERVIEW_RESAMPLING=AVERAGE
```

### Manual (older GDAL or finer control)
```bash
gdal_translate input.tif tmp.tif -co TILED=YES -co COMPRESS=DEFLATE -co BLOCKXSIZE=512 -co BLOCKYSIZE=512
gdaladdo -r average tmp.tif 2 4 8 16 32
gdal_translate tmp.tif output_cog.tif -co COPY_SRC_OVERVIEWS=YES -co TILED=YES -co COMPRESS=DEFLATE
```

### rio-cogeo (Python, validation included)
```bash
pip install rio-cogeo
rio cogeo create input.tif output_cog.tif
rio cogeo validate output_cog.tif
```

## Validating

A file is a valid COG if it passes `rio cogeo validate` or the GDAL `cog-validator`. Common failures: overviews missing, blocks not tiled, IFDs out of order.

```bash
rio cogeo validate output_cog.tif
# or
gdal_translate output_cog.tif /vsimem/out -of COG  # round-trip; complains if input isn't COG
```

## Reading COGs over HTTP

```python
import rasterio
url = "https://sentinel-cogs.s3.us-west-2.amazonaws.com/.../B04.tif"
with rasterio.Env(AWS_NO_SIGN_REQUEST="YES"):
    with rasterio.open(url) as src:
        # Compute window for your AOI
        from rasterio.windows import from_bounds
        window = from_bounds(*src.bounds, src.transform)  # full extent example
        data = src.read(1, window=window)
```

Or with `rioxarray`:
```python
import rioxarray
ds = rioxarray.open_rasterio(url, chunks=True)  # lazy via dask
clip = ds.rio.clip_box(minx=-100.5, miny=40.0, maxx=-100.4, maxy=40.1)
```

## Compression choices

| Codec | Best for | Notes |
|---|---|---|
| `DEFLATE` | General, lossless | Default, balanced |
| `LZW` | General, lossless, slightly faster reads | Older choice |
| `ZSTD` | Lossless, faster + better ratio | GDAL ≥ 2.3 |
| `LERC` | Lossless or near-lossless float / int | Good for DEMs |
| `JPEG` | 8-bit RGB visualization, lossy | NEVER for analysis bands |
| `WEBP` | Lossy, small, browser-friendly | Visualization |

For analysis: stick with `DEFLATE` or `ZSTD`. For tiles served to a map client: `WEBP` or `JPEG`.

## Block size and overviews

- **Block size 512×512** is a good default. Larger blocks = fewer HTTP requests; smaller blocks = less wasted data per window.
- **Overview resampling**: `AVERAGE` for continuous data, `NEAREST` for categorical/labels.
- Generate enough overview levels that the smallest is ~256×256 — typical: 2, 4, 8, 16, 32.

## Gotchas

- **Internal vs external overviews.** COGs need *internal* overviews. `.ovr` sidecar files don't count.
- **`vsicurl` requires HTTPS server with `Range:` request support.** Most object stores do; some CDNs strip it.
- **Authenticated URLs** with short-lived signatures (Azure SAS, S3 presigned) work — sign late.
- **TIFF size limits.** Standard GeoTIFF is 4 GB. Use `BIGTIFF=YES` for larger.
- **`COG` driver in GDAL ≥ 3.1** writes valid COG by default. Older code using `GTiff` driver requires manual ordering.

## Related entries

- [`gdal-ogr.md`](gdal-ogr.md), [`rasterio.md`](rasterio.md), [`rioxarray.md`](rioxarray.md)
- [`zarr-and-xarray.md`](zarr-and-xarray.md) — alternative for big N-d arrays
- [`../../01-data-sources/catalogs/aws-open-data.md`](../../01-data-sources/catalogs/aws-open-data.md)

## References

- [COG spec](https://www.cogeo.org/)
- [GDAL COG driver](https://gdal.org/drivers/raster/cog.html)
- [`rio-cogeo`](https://cogeotiff.github.io/rio-cogeo/)
