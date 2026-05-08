# Disaster insights

Decisions enabled by EO during and after natural disasters. Time-critical, fusion-heavy.

## Patterns covered

- [`flood-mapping.md`](flood-mapping.md) — Flood extent from Sentinel-1 SAR with permanent-water exclusion
- [`wildfire-burn-severity.md`](wildfire-burn-severity.md) *(stub)* — dNBR-based burn severity
- [`earthquake-damage.md`](earthquake-damage.md) *(stub)* — Damage proxy mapping (DPM) from SAR coherence loss
- [`landslide-detection.md`](landslide-detection.md) *(stub)* — Pre/post change in vegetation + slope analysis

## Common data + processing

- **All-weather (clouds + nighttime):** Sentinel-1 SAR
- **High-res post-event:** [Maxar Open Data](../../01-data-sources/satellite-optical/maxar.md), [Umbra Open Data](../../01-data-sources/satellite-sar/umbra-open-data.md), [Planet (NICFI / commercial)](../../01-data-sources/satellite-optical/planet.md)
- **Burn area:** Sentinel-2 NBR, Landsat NBR
- **Permanent water mask:** [JRC Global Surface Water](../../01-data-sources/derived-products/jrc-global-surface-water.md)
- **Building footprints (exposure):** [Google Open Buildings](../../01-data-sources/derived-products/google-open-buildings.md), [Microsoft Building Footprints](../../01-data-sources/derived-products/microsoft-buildings.md), [OSM](../../01-data-sources/vector-and-basemaps/openstreetmap.md), [Overture](../../01-data-sources/vector-and-basemaps/overture-maps.md)
- **Population (exposure):** [WorldPop](../../01-data-sources/derived-products/worldpop.md), GHS-POP

## Operational reference systems worth knowing

- [Copernicus Emergency Management Service](https://emergency.copernicus.eu/) — produces rapid mapping for activated events.
- [UNOSAT](https://unosat.org/) — UN-affiliated activations with maps and data.
- [Sentinel Asia](https://sentinel-asia.org/) — Asia-Pacific disaster support.
- **International Charter on Space and Major Disasters** — coordinated commercial+gov tasking on activation.
- [Maxar Open Data](https://www.maxar.com/open-data) and [Umbra Open Data](https://umbra.space/open-data/) for post-event imagery.

## Why disaster is a high-value small-customer area

Most NGOs and municipal authorities cannot wait for Copernicus EMS / UNOSAT to map their event. A simple, repeatable EO pipeline that produces a flood-extent or burn-severity map within hours of a Sentinel-1/Sentinel-2 acquisition is uniquely valuable here.
