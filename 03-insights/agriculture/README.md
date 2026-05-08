# Agriculture insights

Decisions enabled by EO over agricultural land.

## Patterns covered

- [`crop-stress-monitoring.md`](crop-stress-monitoring.md) — Identify stressed fields from NDVI / NDRE anomalies
- [`yield-estimation.md`](yield-estimation.md) *(stub)* — Predict end-of-season yield from in-season indices + weather
- [`irrigation-mapping.md`](irrigation-mapping.md) *(stub)* — Detect irrigation status, irrigated vs rainfed area
- [`crop-type-classification.md`](crop-type-classification.md) *(stub)* — What crop is in this field
- [`field-boundary-detection.md`](field-boundary-detection.md) *(stub)* — Vector field boundaries from imagery

## Common data + processing

- **Default optical:** Sentinel-2 L2A (10 m, 5-day) — see [`../../01-data-sources/satellite-optical/sentinel-2.md`](../../01-data-sources/satellite-optical/sentinel-2.md)
- **Cadence priority:** PlanetScope (3 m, daily — paid)
- **All-weather:** Sentinel-1 SAR — see [`../../01-data-sources/satellite-sar/sentinel-1.md`](../../01-data-sources/satellite-sar/sentinel-1.md)
- **Coarse-resolution baseline:** MODIS NDVI 16-day 250 m
- **Cloud masking:** SCL + s2cloudless
- **Indices:** NDVI, EVI, NDRE (with red-edge), SAVI in sparse vegetation
- **Compositing:** monthly median (rejects clouds, reduces speckle)
- **Phenology fits:** double logistic / harmonic for season tracking

## Common ancillary

- **Weather:** ERA5 (temp, rainfall), CHIRPS (precip), SMAP (soil moisture)
- **Crop calendars:** USDA NASS (US), FAO, country-specific extension
- **Field boundaries:** USDA CDL boundaries (US), eMAPS (EU), Cadasta, OpenStreetMap landuse=farmland
- **Soil:** SoilGrids 250 m global, SSURGO (US)
