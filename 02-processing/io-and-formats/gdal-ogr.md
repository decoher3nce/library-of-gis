# GDAL / OGR

> The C/C++ translation library that *every* serious geospatial tool sits on top of. Reads/writes 100+ raster formats (GDAL) and 80+ vector formats (OGR).

## At a glance

| Field | Value |
|---|---|
| **Project** | OSGeo |
| **License** | MIT-style (X/MIT GDAL license) |
| **Languages** | C/C++ core; Python, Java, R, Node, Go, Rust bindings |
| **Maturity** | Extremely stable; >25 years |

## Core CLI tools

| Tool | What |
|---|---|
| `gdalinfo` | Inspect a raster |
| `gdal_translate` | Convert / clip / recompress raster |
| `gdalwarp` | Reproject / mosaic / resample raster |
| `gdal_calc.py` | Per-pixel math across rasters |
| `gdal_rasterize` | Vector → raster |
| `gdal_polygonize.py` | Raster → vector |
| `gdaldem` | Slope, aspect, hillshade, color-relief, TRI/TPI |
| `gdaladdo` | Build/refresh overviews |
| `gdalbuildvrt` | Build a virtual mosaic over many files |
| `ogrinfo` | Inspect a vector |
| `ogr2ogr` | Convert / clip / reproject vector |

## Common patterns

```bash
# Inspect
gdalinfo -stats my.tif
ogrinfo -al -so my.gpkg

# Reproject raster
gdalwarp -t_srs EPSG:3857 -r bilinear in.tif out.tif

# Reproject vector
ogr2ogr -t_srs EPSG:3857 out.gpkg in.gpkg

# Clip raster to AOI
gdalwarp -cutline aoi.gpkg -crop_to_cutline in.tif out.tif

# Mosaic and convert to COG
gdalbuildvrt mosaic.vrt *.tif
gdal_translate mosaic.vrt mosaic_cog.tif -of COG -co COMPRESS=DEFLATE

# Stack bands
gdal_translate -b 1 -b 2 -b 3 in.tif out_rgb.tif

# Per-pixel math (NDVI from B04 + B08)
gdal_calc.py -A B08.tif -B B04.tif --outfile=ndvi.tif --calc="(A-B)/(A+B)"

# Rasterize vector
gdal_rasterize -a POP -tr 100 100 -ot Float32 in.gpkg out.tif

# Vectorize raster
gdal_polygonize.py in.tif out.gpkg

# Translate to GeoParquet
ogr2ogr -f Parquet out.parquet in.gpkg
```

## Python API (less common — usually use rasterio/fiona instead)

```python
from osgeo import gdal, ogr
ds = gdal.Open("my.tif")
print(ds.RasterXSize, ds.RasterYSize, ds.GetProjection())
band = ds.GetRasterBand(1)
arr = band.ReadAsArray()
```

For most Python work prefer:
- `rasterio` for reading/writing raster
- `fiona` or `pyogrio` for vector
- `rioxarray` for n-d aware raster
- `geopandas` for vector dataframes

## Gotchas

- **Driver behavior varies.** `-of COG` ≠ `-of GTiff` even when output looks the same. Specify the driver you want.
- **Resampling default.** `gdalwarp` defaults to `nearest` — wrong for continuous data. Use `bilinear` or `cubic`.
- **No-data handling.** `-srcnodata` and `-dstnodata` matter when warping.
- **Scaling and offsets.** Many products encode reflectance as scaled integers. GDAL respects the scale/offset metadata if set, but raw `read()` returns the integers — apply scale yourself.
- **Big-endian / little-endian** mostly just works, but watch out on legacy data.
- **Memory.** `gdalwarp` can OOM on huge mosaics; use `-multi`, `-wm`, or chunked processing.

## Related entries

- [`rasterio.md`](rasterio.md), [`fiona.md`](fiona.md), [`rioxarray.md`](rioxarray.md)
- [`cogs-cloud-optimized.md`](cogs-cloud-optimized.md)

## References

- [gdal.org](https://gdal.org/)
- [GDAL CLI reference](https://gdal.org/programs/index.html)
- [GDAL Python API](https://gdal.org/api/python.html)
