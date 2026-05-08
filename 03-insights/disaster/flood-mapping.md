# Flood mapping

> Map flood extent within hours of an event using Sentinel-1 SAR, with permanent-water exclusion and exposure-counting against population and buildings.

## Question answered

"Where is flooded right now, how big is the new water area, how many buildings and people are exposed?"

## Who would ask

- Municipal emergency operations centers
- NGOs running humanitarian response (IFRC, Red Cross national societies)
- Insurance loss adjusters
- Agriculture ministries (paddy / cropland flood losses)
- Reinsurance modelers (event reconstruction)

## Required data

- **Primary EO:** [Sentinel-1 RTC](../../01-data-sources/satellite-sar/sentinel-1.md) — pre-event and post-event acquisitions
- **Permanent water mask:** [JRC Global Surface Water](../../01-data-sources/derived-products/jrc-global-surface-water.md) (max-extent or seasonality layer)
- **DEM (for HAND-style refinement):** [Copernicus DEM 30 m](../../01-data-sources/elevation-and-lidar/copernicus-dem.md)
- **Buildings (exposure):** [Google Open Buildings](../../01-data-sources/derived-products/google-open-buildings.md) (Global South), [Microsoft Building Footprints](../../01-data-sources/derived-products/microsoft-buildings.md) (US/AU/etc.), [Overture](../../01-data-sources/vector-and-basemaps/overture-maps.md)
- **Population (exposure):** [WorldPop](../../01-data-sources/derived-products/worldpop.md) or GHS-POP
- **Roads (impact):** [OpenStreetMap](../../01-data-sources/vector-and-basemaps/openstreetmap.md)

## Processing chain

```
Sentinel-1 RTC pre-event composite
   ↓ convert to dB (10*log10)
   ↓ smooth with mean / Refined Lee filter
Sentinel-1 RTC post-event scene
   ↓ same preprocessing
   ↓ threshold low-backscatter pixels (Otsu within AOI, ~ -17 dB seed for VV)
        → all_water_post
all_water_post AND NOT permanent_water (JRC GSW max_extent)
   ↓ optional HAND filter — drop pixels with elevation > N m above nearest stream
        → flood_extent_polygon
flood_extent_polygon × buildings  → exposed_buildings_count
flood_extent_polygon × population  → exposed_population_estimate
```

1. **Pre-event composite** stabilizes the baseline against ephemeral water.
2. **Otsu thresholding within the AOI** beats a fixed threshold globally — backscatter base level varies.
3. **Subtract permanent water** so you report *new* water, not all water.
4. **HAND (Height Above Nearest Drainage)** refinement removes false positives in areas hydrologically too high to flood.
5. **Cross-tabulate with exposure layers** to translate flood polygon → human impact.

## Validation approach

- **Visual check** against high-resolution post-event optical (Sentinel-2 cloud-permitting, Maxar/Planet/Umbra Open Data on activation).
- **Reported flood inundation** from civil protection / news / social media.
- **Hydrological gauge data** at upstream gauges (rises trigger downstream extent).
- **Crowdsourced verification** (HOT mapping, Reddit / Twitter / Bluesky reports geocoded).

Common false positives:
- **Calm lakes / reservoirs** outside JRC GSW coverage
- **Wet paddy / flooded agriculture** that is intentional, not flood
- **Smooth wet surfaces** — wet runways, large parking lots
- **Radar shadow** in mountainous terrain
- **Wind-flattened crop** giving low backscatter

Common false negatives:
- **Flooded vegetation** — backscatter increases due to double-bounce, not decreases
- **Urban flooding** — corner reflectors keep backscatter high
- **Very shallow water** beneath emergent vegetation

## Output the customer sees

- **GeoJSON** of flood polygons with `event_date`, `area_km2`, `confidence`
- **Building exposure CSV/GeoJSON** — buildings within flood polygon
- **Population estimate** — sum of WorldPop within flood polygon
- **Map PNG** — flood polygon in red over basemap, exposure counts in legend
- **JSON summary** — `{event_id, area_km2, buildings_exposed, population_estimate}` for dashboard ingestion

## Example notebook

[`../../examples/02-flood-extent-sentinel1/`](../../examples/02-flood-extent-sentinel1/) — runnable end-to-end with public Sentinel-1 RTC data.

## References

- Bauer-Marschallinger et al. 2022 — Sentinel-1 global flood monitoring (GFM) algorithm
- Twele et al. 2016 — operational Sentinel-1 flood mapping
- Nobre et al. 2011 — HAND model
- [Copernicus Emergency Management Service archive](https://emergency.copernicus.eu/) — reference for what activated mapping looks like

## Related insights

- [`../water/surface-water-extent.md`](../water/surface-water-extent.md) *(stub)*
- [`earthquake-damage.md`](earthquake-damage.md) *(stub)*
- [`../../04-fusion/osm-and-vector-fusion/`](../../04-fusion/osm-and-vector-fusion/)
