# 03 — Insights

The decisions that processed data enables. Organized by *application domain* — the question being answered, not the algorithm being used.

This is where small-customer value lives. A well-formed insight entry tells:
1. The exact question (in the customer's words)
2. Who would ask it
3. What data + processing chain answer it
4. How to validate the answer
5. What artifact the customer sees

See [`../templates/insight-entry.md`](../templates/insight-entry.md) for the canonical structure.

## Domains

- [`agriculture/`](agriculture/) — Crop stress, yield estimation, irrigation
- [`forestry/`](forestry/) — Deforestation, fire, biomass
- [`water/`](water/) — Surface water, water quality, shoreline
- [`urban/`](urban/) — Building footprints, heat islands, growth, informal settlements
- [`disaster/`](disaster/) — Flood mapping, earthquake damage, wildfire severity
- [`climate-and-air/`](climate-and-air/) — Methane plumes, NO2, carbon monitoring
- [`energy/`](energy/) — Solar PV detection, powerline mapping

## Status

Most entries are placeholders waiting for the priority queue. Two are populated as worked examples in [`../examples/`](../examples/):

- [`../examples/01-ndvi-crop-stress/`](../examples/01-ndvi-crop-stress/) → fed by [`agriculture/crop-stress-monitoring.md`](agriculture/crop-stress-monitoring.md)
- [`../examples/02-flood-extent-sentinel1/`](../examples/02-flood-extent-sentinel1/) → fed by [`disaster/flood-mapping.md`](disaster/flood-mapping.md)
