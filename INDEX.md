# Index

Topic-keyed pointers across the library. Use this when you know what you want but not where it lives.

## Catalogs

- [STAC](01-data-sources/catalogs/stac.md) · [Microsoft Planetary Computer](01-data-sources/catalogs/microsoft-planetary-computer.md) · [Earth Engine](01-data-sources/catalogs/google-earth-engine.md) · [Copernicus Data Space](01-data-sources/catalogs/copernicus-data-space.md) · [NASA Earthdata](01-data-sources/catalogs/nasa-earthdata.md) · [AWS Open Data](01-data-sources/catalogs/aws-open-data.md) · [USGS EarthExplorer](01-data-sources/catalogs/usgs-earth-explorer.md)

## Optical satellite

- [Sentinel-2](01-data-sources/satellite-optical/sentinel-2.md) · [Landsat 8/9](01-data-sources/satellite-optical/landsat-8-9.md) · [MODIS](01-data-sources/satellite-optical/modis.md) · [HLS](01-data-sources/satellite-optical/hls.md) · [Planet](01-data-sources/satellite-optical/planet.md) · [Maxar](01-data-sources/satellite-optical/maxar.md) · [Airbus](01-data-sources/satellite-optical/airbus.md)

## SAR satellite

- [Sentinel-1](01-data-sources/satellite-sar/sentinel-1.md) · [ALOS PALSAR](01-data-sources/satellite-sar/alos-palsar.md) · [Umbra Open Data](01-data-sources/satellite-sar/umbra-open-data.md)

## Other satellite modalities

- [Thermal overview](01-data-sources/satellite-thermal/README.md) · [Hyperspectral overview](01-data-sources/satellite-hyperspectral/README.md) · [Other (nightlights, atmospheric chemistry, GHG, precip, altimetry)](01-data-sources/satellite-other/README.md)

## Elevation, DEMs, lidar

- [Copernicus DEM (GLO-30/90)](01-data-sources/elevation-and-lidar/copernicus-dem.md) · [SRTM](01-data-sources/elevation-and-lidar/srtm.md) · [Elevation overview](01-data-sources/elevation-and-lidar/README.md)

## Derived (analysis-ready) products

- [ESA WorldCover](01-data-sources/derived-products/esa-worldcover.md) · [Dynamic World](01-data-sources/derived-products/dynamic-world.md) · [JRC Global Surface Water](01-data-sources/derived-products/jrc-global-surface-water.md) · [WorldPop](01-data-sources/derived-products/worldpop.md) · [Google Open Buildings](01-data-sources/derived-products/google-open-buildings.md) · [Derived overview](01-data-sources/derived-products/README.md)

## Vector / OSM / basemaps

- [OpenStreetMap](01-data-sources/vector-and-basemaps/openstreetmap.md) · [Overture Maps](01-data-sources/vector-and-basemaps/overture-maps.md)

## Ancillary (weather, socio, social/news)

- [Ancillary overview](01-data-sources/ancillary/README.md)

## Commercial market

- [Commercial overview](01-data-sources/commercial-overview.md)

## Processing — I/O and formats

- [I/O overview](02-processing/io-and-formats/README.md) · [GDAL/OGR](02-processing/io-and-formats/gdal-ogr.md) · [COG (Cloud Optimized GeoTIFF)](02-processing/io-and-formats/cogs-cloud-optimized.md)

## Processing — projections

- [CRS overview](02-processing/projections-and-crs/README.md) · [CRS cheatsheet](02-processing/projections-and-crs/crs-cheatsheet.md)

## Processing — geometry

- [Geometry overview](02-processing/geometry/README.md) · [GEOS + Shapely](02-processing/geometry/geos-shapely.md)

## Processing — corrections

- [Geometric correction overview](02-processing/geometric-correction/README.md) · [Atmospheric correction overview](02-processing/radiometric-and-atmospheric/README.md) · [Cloud + shadow masking overview](02-processing/cloud-and-shadow-masking/README.md) · [s2cloudless](02-processing/cloud-and-shadow-masking/s2cloudless.md)

## Processing — analysis

- [Spectral indices overview](02-processing/spectral-indices/README.md) · [Index reference table](02-processing/spectral-indices/reference-table.md) · [Awesome Spectral Indices + spyndex](02-processing/spectral-indices/awesome-spectral-indices.md) · [Time series and composites](02-processing/time-series-and-composites/README.md) · [Change detection](02-processing/change-detection/README.md) · [Classification + segmentation](02-processing/classification-and-segmentation/README.md)

## Processing — modality-specific

- [SAR processing](02-processing/sar-processing/README.md) · [Lidar / point clouds](02-processing/lidar-and-point-clouds/README.md) · [Elevation / terrain](02-processing/elevation-and-terrain/README.md)

## Insights

- [Insights overview](03-insights/README.md)
- Agriculture: [crop stress monitoring](03-insights/agriculture/crop-stress-monitoring.md)
- Disaster: [flood mapping](03-insights/disaster/flood-mapping.md)
- Stubs: [forestry](03-insights/forestry/README.md) · [water](03-insights/water/README.md) · [urban](03-insights/urban/README.md) · [climate-and-air](03-insights/climate-and-air/README.md) · [energy](03-insights/energy/README.md)

## Fusion

- [Fusion overview](04-fusion/README.md)

## Platforms

- [Platforms overview](05-platforms/README.md) · [Microsoft Planetary Computer (as platform)](05-platforms/microsoft-planetary-computer.md)

## Examples (runnable)

- [`examples/01-ndvi-crop-stress/`](examples/01-ndvi-crop-stress/) — NDVI crop stress monitoring
- [`examples/02-flood-extent-sentinel1/`](examples/02-flood-extent-sentinel1/) — Sentinel-1 flood extent mapping

## Snippets

- Python: [UTM zone](snippets/python/utm_zone_for_lonlat.py) · [AOI to UTM](snippets/python/aoi_to_local_utm.py) · [SCL mask](snippets/python/sentinel2_scl_mask.py) · [Spectral index](snippets/python/spectral_index.py)
- SQL: [DuckDB Overture buildings](snippets/sql/duckdb_overture_buildings_aoi.sql) · [PostGIS within radius](snippets/sql/postgis_within_radius.sql)
- Bash: [COG convert](snippets/bash/cog_convert.sh) · [AOI clip + warp](snippets/bash/aoi_clip_warp.sh)

## Templates

- [Data source entry](templates/data-source-entry.md) · [Processing entry](templates/processing-entry.md) · [Insight entry](templates/insight-entry.md)

## Docs

- [Small-customer thesis](docs/small-customer-thesis.md) · [Glossary](docs/glossary.md) · [Contributing to self](docs/contributing-to-self.md)
