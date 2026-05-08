# 01 — Data sources

Where the data comes from. Organized first by *modality* (kind of measurement), then by *mission/product*. Free and commercial sources live in the same modality folder; cost is declared in each entry header.

## Contents

- [`catalogs/`](catalogs/) — Discovery layer. Where you go *first* to find data.
- [`satellite-optical/`](satellite-optical/) — Visible/NIR/SWIR multispectral imagery.
- [`satellite-sar/`](satellite-sar/) — Synthetic Aperture Radar — works through clouds and at night.
- [`satellite-thermal/`](satellite-thermal/) — Long-wave infrared. Surface temperature, heat sources.
- [`satellite-hyperspectral/`](satellite-hyperspectral/) — Many narrow bands. Material identification, methane, etc.
- [`satellite-other/`](satellite-other/) — Nightlights, atmospheric chemistry, precipitation, niche missions.
- [`elevation-and-lidar/`](elevation-and-lidar/) — DEMs and lidar point clouds.
- [`derived-products/`](derived-products/) — Land cover, population, forest, water — already analysis-ready.
- [`vector-and-basemaps/`](vector-and-basemaps/) — OSM, Overture, admin boundaries, building footprints.
- [`ancillary/`](ancillary/) — Weather, census, citizen science, social signals.

## How to navigate

**If you know the application** — go to `03-insights/<domain>/` and read the "required data" section. It points back here.

**If you have an AOI and a date range and don't know what's available** — start with [`catalogs/microsoft-planetary-computer.md`](catalogs/microsoft-planetary-computer.md) or [`catalogs/google-earth-engine.md`](catalogs/google-earth-engine.md).

**If you have a budget question** — see [`commercial-overview.md`](commercial-overview.md).

## Free vs commercial — the small-customer rule

For ~80% of small-customer use cases, the answer is one or more of:
- **Sentinel-2** (10–60 m optical, 5-day revisit, 2015–present, free)
- **Sentinel-1** (10 m SAR, 6–12 day revisit, 2014–present, free)
- **Landsat 8/9** (30 m optical + 100 m thermal, 16-day revisit, 1972–present including legacy, free)
- **MODIS** (250–1000 m, daily, 2000–present, free) — when you need cadence over resolution
- **SRTM / Copernicus DEM** (30 m elevation, free)
- **OpenStreetMap** (vector, free, ODbL)
- **ESA WorldCover / Dynamic World** (10 m global land cover, free)

Reach for commercial only when the free tier genuinely cannot answer the question (sub-meter detail, daily-or-better revisit, very-high spectral fidelity, classified-region tasking).
