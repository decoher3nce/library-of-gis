# Snippets

Bite-sized, self-contained code for the small operations you reach for repeatedly.

Distinct from [`../examples/`](../examples/) — examples are full pipelines; snippets are 5-to-50-line utilities.

## Layout

- [`python/`](python/) — Python utilities
- [`sql/`](sql/) — PostGIS / DuckDB / BigQuery snippets
- [`bash/`](bash/) — CLI / GDAL / OGR one-liners

## Conventions

- Each snippet is a single file with a docstring at the top explaining: what, why, when to use.
- Snippets must be self-contained — no shared modules, no setup.
- Constants go at the top.
- License header only on snippets adapted from upstream — original snippets are MIT under the repo LICENSE.

## Inventory (seed)

### Python
- [`python/utm_zone_for_lonlat.py`](python/utm_zone_for_lonlat.py) — pick the right UTM EPSG for a lon/lat
- [`python/aoi_to_local_utm.py`](python/aoi_to_local_utm.py) — reproject an AOI to its appropriate local UTM
- [`python/sentinel2_scl_mask.py`](python/sentinel2_scl_mask.py) — Sentinel-2 SCL → boolean clear-pixel mask
- [`python/spectral_index.py`](python/spectral_index.py) — generic NDVI-style index helper

### SQL
- [`sql/postgis_within_radius.sql`](sql/postgis_within_radius.sql) — PostGIS within-radius query against an indexed point table
- [`sql/duckdb_overture_buildings_aoi.sql`](sql/duckdb_overture_buildings_aoi.sql) — pull Overture buildings for an AOI from DuckDB

### Bash / CLI
- [`bash/cog_convert.sh`](bash/cog_convert.sh) — convert any GeoTIFF to a valid COG
- [`bash/aoi_clip_warp.sh`](bash/aoi_clip_warp.sh) — clip + reproject in one call
