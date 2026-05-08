# Forestry insights

Decisions enabled by EO over forested land.

## Patterns covered

- `deforestation-monitoring.md` *(stub)* — Sub-weekly disturbance alerts (GLAD, RADD), sustained loss
- `forest-fire-monitoring.md` *(stub)* — Active fires (MOD14, VIIRS), burn severity (dNBR)
- `biomass-estimation.md` *(stub)* — Above-ground biomass from optical + SAR + GEDI/ICESat-2
- `forest-degradation.md` *(stub)* — Selective logging, fragmentation
- `tree-canopy-cover.md` *(stub)* — Canopy height, fractional cover

## Common data + processing

- **High-cadence alerts:** [Planet NICFI basemaps](../../01-data-sources/satellite-optical/planet.md) + Sentinel-2 NDVI
- **All-weather (clouds):** [Sentinel-1](../../01-data-sources/satellite-sar/sentinel-1.md), [ALOS PALSAR-2 L-band](../../01-data-sources/satellite-sar/alos-palsar.md)
- **Annual baselines:** [Hansen Global Forest Change](../../01-data-sources/derived-products/README.md#forest), [MapBiomas](../../01-data-sources/derived-products/README.md#forest), [ESA WorldCover](../../01-data-sources/derived-products/esa-worldcover.md)
- **Forest structure:** [GEDI](../../01-data-sources/satellite-other/README.md#altimetry), [ICESat-2](../../01-data-sources/elevation-and-lidar/README.md#lidar--altimeter), Lang et al. canopy height
- **Indices:** NDVI, NBR, NDFI (forest degradation)
- **Change:** LandTrendr / CCDC / BFAST

## Operational reference systems

- **GLAD alerts** (UMD) — Sentinel-2 sub-weekly disturbance probability
- **RADD alerts** (Wageningen) — Sentinel-1 SAR-based, tropics
- **DETER, PRODES** (INPE) — Brazil-specific
- **Global Forest Watch** — UI on top of all of the above
