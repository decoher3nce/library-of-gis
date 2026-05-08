# Vector and basemaps

Vector layers for context, overlays, and fusion targets.

## Open road / building / POI graphs

| Source | What | License | Notes |
|---|---|---|---|
| [OpenStreetMap](openstreetmap.md) | Roads, buildings, POIs, land use, admin | ODbL | The default. Crowd-sourced, varying quality by region. |
| [Overture Maps](overture-maps.md) | OSM + Microsoft + Google + others, harmonized | CDLA-Permissive 2.0 | Younger but commercial-friendly license. |

## Administrative boundaries

| Source | Notes |
|---|---|
| [GADM](gadm.md) | Global, 4 admin levels, free for academic / non-commercial; paid commercial license |
| [Natural Earth](natural-earth.md) | Public domain, low-res, perfect for global maps |
| [GeoBoundaries](geoboundaries.md) | CC BY 4.0 alternative to GADM with full commercial use |

## Building footprints (vector)

| Source | Coverage | Notes |
|---|---|---|
| [Google Open Buildings](../derived-products/google-open-buildings.md) | Africa, S Asia, SE Asia, LATAM | ~1.8B detections |
| [Microsoft Building Footprints](microsoft-buildings.md) | US, Africa, LATAM, AU, NZ, several others | ~1B+ detections |
| [Overture Buildings](overture-maps.md) | Global aggregator | Combines above + OSM |

## Hydrography

| Source | Notes |
|---|---|
| [HydroSHEDS / HydroBASINS / HydroLAKES / HydroRIVERS](hydrosheds.md) | Watershed-based hydrographic network |
| [JRC Global Surface Water (raster)](../derived-products/jrc-global-surface-water.md) | The raster counterpart |

## Roads (specialized)

| Source | Notes |
|---|---|
| [Mapbox Vector Tiles](mapbox-streets.md) | Commercial; built on OSM with refinements |
| [HERE](here-maps.md) | Commercial; high-quality road data |
| [TomTom](tomtom-maps.md) | Commercial alternative |

## How to choose

- **Default vector source for everything you can:** OpenStreetMap.
- **If your product is commercial and you don't want ODbL share-alike:** Overture (similar layers, CDLA-Permissive license).
- **If you need clean global polygon admin boundaries for a free or commercial product:** GeoBoundaries (commercial-friendly) or GADM (verify license tier).
- **Buildings in Africa / Global South:** Google Open Buildings.
- **Buildings in US / Australia:** Microsoft Building Footprints.
- **Both at once, harmonized:** Overture Buildings.
