# I/O and formats

The bytes layer. Read, write, reproject, subset.

## The Python stack (default)

```
        rioxarray
            |
        rasterio  ←  GDAL bindings
            |
          GDAL    ←  the polyglot translation library underneath everything
```

| Tool | Purpose |
|---|---|
| [GDAL / OGR](gdal-ogr.md) | Reads/writes 100+ raster + 80+ vector formats. The C/C++ workhorse. |
| [rasterio](rasterio.md) | Pythonic raster I/O on top of GDAL. |
| [fiona](fiona.md) | Pythonic vector I/O on top of OGR. |
| [rioxarray](rioxarray.md) | xarray + rasterio — geo-aware multi-dim arrays. |
| [geopandas](geopandas.md) | DataFrame-shaped vector handling. |
| [pyogrio](pyogrio.md) | Faster modern alternative to fiona for vector I/O. |

## Cloud-native formats

| Format | What | When to use |
|---|---|---|
| [COG (Cloud Optimized GeoTIFF)](cogs-cloud-optimized.md) | GeoTIFF with internal tiles + overviews + ordered IFDs for byte-range HTTP reads | Default for raster on the cloud |
| [Zarr](zarr-and-xarray.md) | Chunked N-d array format on object storage | Big multi-dim datasets (climate, S5P) |
| [NetCDF](netcdf.md) | Self-describing N-d file format | Climate, atmospheric, NASA legacy |
| [GeoParquet](parquet-geoparquet.md) | Columnar vector with geometry; cloud-native | Default for cloud-native vector |
| [FlatGeobuf (FGB)](flatgeobuf.md) | Streamable, indexed binary vector | Single-file sharable vector with random access |
| [PMTiles](pmtiles.md) | Single-file tile pyramid | Vector / raster basemap delivery on the cheap |

## Legacy / specialized formats

- **Shapefile** — venerable, limited (255-char attrs, no UTF-8, multiple files, 2 GB max). Avoid for new work; read for compatibility.
- **GeoPackage (.gpkg)** — SQLite-based, modern shapefile replacement. Good for a portable single-file vector + raster store.
- **HDF / HDF5** — NASA legacy raster carrier (MODIS, NASA L1/L2 products). Read with rasterio + the right driver, or h5py.
- **JPEG2000 (.jp2)** — Sentinel-2 L1C native; lossy variant.
- **GRIB / GRIB2** — Meteorological standard (ERA5, GFS).
- **LAS / LAZ** — Lidar point clouds; see [`../lidar-and-point-clouds/`](../lidar-and-point-clouds/).

## Conversion patterns

```bash
# Convert anything to COG with overviews
gdal_translate input.tif output_cog.tif \
  -of COG -co COMPRESS=DEFLATE -co BLOCKSIZE=512 -co OVERVIEWS=AUTO

# Mosaic a directory of tiles
gdalbuildvrt mosaic.vrt *.tif
gdal_translate mosaic.vrt mosaic.tif -of COG

# Reproject vector
ogr2ogr -t_srs EPSG:3857 out.gpkg in.gpkg

# Convert vector to GeoParquet
ogr2ogr -f Parquet out.parquet in.gpkg -lco COMPRESSION=ZSTD
```
