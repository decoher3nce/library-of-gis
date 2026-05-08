# Catalogs — discovery layer

Before you download a single GeoTIFF, you ask a catalog: *what data exists for my AOI and date range?* These entries cover the catalogs worth knowing.

## The de facto standard: STAC

[STAC (SpatioTemporal Asset Catalog)](https://stacspec.org/) is an open spec that virtually every modern catalog implements. If you learn one access pattern, learn STAC. See [`stac.md`](stac.md).

## The big four for free data

| Catalog | Strengths | When to use |
|---|---|---|
| [Microsoft Planetary Computer](microsoft-planetary-computer.md) | STAC + free compute Hub + signed asset URLs | Default for Python notebooks against Sentinel/Landsat/MODIS/derived |
| [Google Earth Engine](google-earth-engine.md) | Massive catalog + server-side compute (no download) | When you need to reduce continents to a number |
| [Copernicus Data Space Ecosystem](copernicus-data-space.md) | Authoritative source for Sentinel + Copernicus DEM | When you need the canonical Sentinel product |
| [NASA Earthdata](nasa-earthdata.md) | NASA + USGS missions (MODIS, Landsat, ECOSTRESS, GEDI, ICESat-2, EMIT) | When you need NASA-specific products |

## Other catalogs worth knowing

| Catalog | Notes |
|---|---|
| [AWS Open Data](aws-open-data.md) | Sentinel-2 COG, Landsat, NOAA on S3 — fast for cloud-native processing |
| [USGS EarthExplorer](usgs-earth-explorer.md) | Authoritative Landsat archive, plus aerial imagery and historical scans |
| Sentinel Hub | Commercial layer over Copernicus with on-the-fly processing — see `05-platforms/` |
| Radiant MLHub | Geospatial ML training data catalog |
| Source Cooperative | Open geospatial data hosting (Radiant Earth) |

## How to choose

- **Want a Python notebook today, free** → Microsoft Planetary Computer.
- **Want continental-scale aggregation without downloading** → Google Earth Engine.
- **Need the canonical Sentinel-2 product with full QA flags** → Copernicus Data Space.
- **Need a NASA product not on the others** → NASA Earthdata.
- **Need raw COGs to wire into your own infra** → AWS Open Data.
