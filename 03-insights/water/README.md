# Water insights

Decisions enabled by EO over water bodies and coastal zones.

## Patterns covered

- `surface-water-extent.md` *(stub)* — Lake / reservoir extent over time
- `water-quality.md` *(stub)* — Chlorophyll, turbidity, suspended sediment proxies
- `coastal-shoreline.md` *(stub)* — Shoreline change, erosion / accretion
- `harmful-algal-blooms.md` *(stub)* — HAB detection from chlorophyll-a anomalies
- `irrigation-canals.md` *(stub)* — Active canal mapping

## Common data + processing

- **Optical for surface water:** Sentinel-2 (NDWI/MNDWI), Landsat
- **SAR for clouds / nighttime:** Sentinel-1 (low backscatter = water)
- **Water-quality optical:** Sentinel-2 + ACOLITE atmospheric correction (better than generic L2A for water)
- **Sentinel-3 OLCI:** ocean color, larger water bodies
- **Permanent baseline:** [JRC Global Surface Water](../../01-data-sources/derived-products/jrc-global-surface-water.md)
- **Hydrography vectors:** [HydroSHEDS / HydroLAKES / HydroRIVERS](../../01-data-sources/vector-and-basemaps/README.md#hydrography)
- **Altimetry for water levels:** SWOT, Sentinel-3 SRAL, ICESat-2

## Tools worth knowing

- [ACOLITE](https://github.com/acolite/acolite) — atmospheric correction for aquatic scenes
- [CoastSat](https://github.com/kvos/CoastSat) — shoreline extraction from S2 + Landsat
- [pyTRACMASS](https://github.com/JonathanLemos/pyTRACMASS) and similar — Lagrangian tracking
- ESA SNAP for Sentinel-3 OLCI water products
