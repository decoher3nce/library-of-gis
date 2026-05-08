# Data sources used

## Sentinel-1 RTC (radiometrically terrain corrected)

- **Source:** ESA / Copernicus, with terrain correction applied by Microsoft
- **Catalog used:** Microsoft Planetary Computer STAC, collection `sentinel-1-rtc`
- **Required citation:** "Contains modified Copernicus Sentinel data 2024"
- **Bands used:** `vv` (linear power γ⁰)
- **Reference entry:** [`../../01-data-sources/satellite-sar/sentinel-1.md`](../../01-data-sources/satellite-sar/sentinel-1.md)

## JRC Global Surface Water

- **Source:** European Commission Joint Research Centre
- **Catalog used:** Microsoft Planetary Computer STAC, collection `jrc-gsw`
- **Layer used:** `max_extent` (binary — pixel was water at any time during the record 1984–present)
- **Reference entry:** [`../../01-data-sources/derived-products/jrc-global-surface-water.md`](../../01-data-sources/derived-products/jrc-global-surface-water.md)

## Catalog: Microsoft Planetary Computer

- **STAC endpoint:** `https://planetarycomputer.microsoft.com/api/stac/v1`
- **Auth required:** No (asset URLs signed on the fly)
- **Reference entry:** [`../../01-data-sources/catalogs/microsoft-planetary-computer.md`](../../01-data-sources/catalogs/microsoft-planetary-computer.md)

## What's NOT used (and what to add for production)

- **Otsu thresholding** of the AOI backscatter histogram instead of fixed `-17 dB`
- **HAND (Height Above Nearest Drainage)** filter from a DEM (e.g., [Copernicus DEM 30 m](../../01-data-sources/elevation-and-lidar/copernicus-dem.md)) to remove false positives in elevations too high to flood
- **Building footprints** ([Google Open Buildings](../../01-data-sources/derived-products/google-open-buildings.md), [Microsoft](../../01-data-sources/derived-products/microsoft-buildings.md), or [Overture](../../01-data-sources/vector-and-basemaps/overture-maps.md)) — to count buildings exposed
- **Population** ([WorldPop](../../01-data-sources/derived-products/worldpop.md) or GHS-POP) — to estimate population exposed
- **OpenStreetMap roads** ([OSM](../../01-data-sources/vector-and-basemaps/openstreetmap.md)) — to identify cut roads
- **Sentinel-2 L2A** for visual confirmation under cloud-permitting conditions
