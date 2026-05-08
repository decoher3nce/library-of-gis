# Urban insights

Decisions enabled by EO over built environments. The most actively-grown small-customer area: many municipal authorities, NGOs, and academic departments work here.

## Patterns covered

- `building-footprints.md` *(stub)* — Extracting / curating building footprints from imagery
- `urban-heat-islands.md` *(stub)* — Surface temperature anomalies in cities
- `urban-growth.md` *(stub)* — Sub-annual built-up expansion tracking
- `informal-settlements.md` *(stub)* — Detecting and monitoring informal urban areas
- `green-cover.md` *(stub)* — Urban tree canopy and green-space mapping
- `air-quality-spatial.md` *(stub)* — TROPOMI NO2 against admin boundaries

## Common data + processing

- **Default:** Sentinel-2 NDBI / NDVI; Landsat thermal for heat
- **High-res:** Planet, Maxar Open Data for visual confirmation
- **Built-up baselines:** GHS-BUILT, ESA WorldCover Built class, Dynamic World Built class
- **Buildings:** Google Open Buildings, Microsoft Building Footprints, Overture Buildings
- **Air quality:** TROPOMI (Sentinel-5P) NO2, CO, HCHO
- **Population / socioeconomic:** WorldPop, GHS-POP, census layers, DHS

## Why urban is high-leverage for small customers

Municipal governments often don't have GIS staff but have urgent operational questions: where is heat killing people, where is informal growth outpacing infrastructure, where is air pollution worst, which neighborhoods lost tree canopy. Sentinel-2 + Landsat thermal + OSM + Overture cover most of these for free.
