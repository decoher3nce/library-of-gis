# Data sources used

## Sentinel-2 L2A (surface reflectance)

- **Source:** ESA / Copernicus
- **Catalog used:** Microsoft Planetary Computer STAC, collection `sentinel-2-l2a`
- **Required citation:** "Contains modified Copernicus Sentinel data 2024"
- **Bands used:** `B04` (red, 10 m), `B08` (NIR, 10 m), `SCL` (Scene Classification Layer, 20 m)
- **Reference entry:** [`../../01-data-sources/satellite-optical/sentinel-2.md`](../../01-data-sources/satellite-optical/sentinel-2.md)

## Catalog: Microsoft Planetary Computer

- **STAC endpoint:** `https://planetarycomputer.microsoft.com/api/stac/v1`
- **Auth required:** No (asset URLs signed on the fly via `planetary_computer.sign_inplace`)
- **Reference entry:** [`../../01-data-sources/catalogs/microsoft-planetary-computer.md`](../../01-data-sources/catalogs/microsoft-planetary-computer.md)

## What's NOT used

This example uses only Sentinel-2. Production-grade crop stress monitoring should also incorporate:

- **Field boundaries** (USDA CDL fields layer / eMAPS / OSM `landuse=farmland` / customer-provided geojson) — for field-zonal aggregation instead of per-pixel
- **Crop type** (USDA CDL or country-specific crop maps) — for crop-aware baseline expectations
- **Weather** (ERA5 precipitation, soil moisture) — to distinguish water-stress from other causes
- **Phenological prior** (long-term NDVI curve for the same crop / region) — better baseline than within-AOI median
- **Ground reports** — for validation
