# Derived products

Pre-processed, analysis-ready products. Often the right starting point for small-customer work — someone has already done the heavy processing.

## Land cover

| Product | Resolution | Cadence | Notes |
|---|---|---|---|
| [ESA WorldCover](esa-worldcover.md) | 10 m | 2020, 2021 | 11-class global, derived from S2+S1 |
| [Dynamic World](dynamic-world.md) | 10 m | Near-real-time | 9-class probabilistic, S2-derived, on Earth Engine |
| [Esri / Impact Observatory Land Cover](esri-land-cover.md) | 10 m | Annual | 9-class global, transparent methods |
| [Copernicus Global Land Cover](copernicus-clc.md) | 100 m | Annual 2015–2019 | Older but stable |
| NLCD (US) | 30 m | ~5 yr | Authoritative for CONUS |
| CORINE Land Cover | 100 m vector | ~6 yr | Europe |

## Population

| Product | Resolution | Notes |
|---|---|---|
| [WorldPop](worldpop.md) | 100 m | Top-down disaggregated census |
| [GHS-POP (JRC)](ghs-pop.md) | 100 m | Built-up + census fusion |
| GPW v4 (CIESIN) | 1 km | Census in raster form |
| Meta High Resolution | 30 m | US-style enumeration; published intermittently |

## Built-up / buildings

| Product | Notes |
|---|---|
| [GHS-BUILT (JRC)](ghs-built.md) | Built-up surface from Landsat/Sentinel time series, 10/100 m |
| [Google Open Buildings](google-open-buildings.md) | 1.8B+ building footprints, mostly Global South |
| [Microsoft Building Footprints](microsoft-buildings.md) | ~1B+ footprints across Africa, Americas, Australia, etc. |
| [Overture Buildings](../vector-and-basemaps/overture-maps.md) | Aggregator of Microsoft, Google, OSM |

## Water

| Product | Notes |
|---|---|
| [JRC Global Surface Water](jrc-global-surface-water.md) | Permanence + seasonality, Landsat 1984–present, 30 m |
| [HydroSHEDS / HydroLAKES](hydrosheds.md) | Hydrographic vector layers |
| [Global Forest Watch — Water](https://www.globalforestwatch.org/) | Forest+water dashboard |

## Forest

| Product | Notes |
|---|---|
| [Global Forest Change (Hansen)](hansen-gfc.md) | Tree cover loss/gain 2000+, 30 m, annual updates |
| Lang et al. canopy heights | 10 m global canopy heights from S2 + GEDI |
| GEDI L4B AGB | Tropical/temperate above-ground biomass |
| MapBiomas | Land-use trajectory in Brazil + LATAM |

## Climate / air

| Product | Notes |
|---|---|
| ERA5 (reanalysis) | Hourly atmospheric variables, 0.25° back to 1940 |
| TROPOMI gas products | NO2, CH4, CO, O3, SO2, HCHO via Sentinel-5P |
| MODIS LST | 1 km daily land surface temperature |

## How to choose

For most small-customer questions, the right entry point is:
- **"What's covering this land?"** → ESA WorldCover or Dynamic World
- **"How many people live here?"** → WorldPop or GHS-POP
- **"Where are the buildings?"** → Google Open Buildings (Global South) or Overture (rest)
- **"Is this land flooded historically?"** → JRC Global Surface Water
- **"Has this forest been cleared?"** → Hansen GFC + MapBiomas (LATAM)
- **"What's the air quality / methane plume?"** → TROPOMI
