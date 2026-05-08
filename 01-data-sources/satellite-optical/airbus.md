# Airbus (Pléiades, Pléiades Neo, SPOT)

> European commercial high-resolution optical. Pléiades Neo at 30 cm; SPOT at 1.5 m for wider coverage.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Airbus Defence and Space (Intelligence) |
| **Cost** | Commercial — per scene or subscription |
| **License / terms** | Per Airbus EULA |

## Constellations

| Sensor | Resolution (PAN) | Resolution (MS) | Bands | Notes |
|---|---|---|---|---|
| Pléiades 1A/1B | 50 cm | 2 m | 4 (BGRN) | 2011/2012 |
| Pléiades Neo (4 sats) | 30 cm | 1.2 m | 6 (incl. red-edge, deep blue) | 2021+, daily revisit potential |
| SPOT-6/7 | 1.5 m | 6 m | 4 | Wide swath (60 km) |
| Vision-1 | 87 cm | — | PAN | Operated by Airbus, owned by Surrey |

## What it's good for

- Sub-meter detail with European licensing (alternative procurement to Maxar).
- SPOT-6/7 for wider-area mapping at 1.5 m — between Sentinel-2 and Pleiades.
- Daily revisit at 30 cm via Pléiades Neo where the constellation has built-up tasking capacity.

## What it's not good for

- Open-data workflows.
- Long historical archives below 1 m (Pléiades Neo only post-2021).

## How to access

- **OneAtlas** — Airbus's geospatial portal: [oneatlas.airbus.com](https://oneatlas.airbus.com/)
- **Living Library** — basemap subscription product.
- Resellers and partner platforms (UP42, EOS Data Analytics, etc.).

## Gotchas

- **Pansharpening required for 30 cm color** (MS native is 1.2 m).
- **European data sovereignty positioning** — sometimes a procurement advantage for EU customers.

## Related entries

- [`maxar.md`](maxar.md) — U.S. alternative
- [`planet.md`](planet.md) — daily-cadence alternative
- [`sentinel-2.md`](sentinel-2.md) — free fallback

## References

- [Airbus Intelligence home](https://intelligence.airbusds.com/)
- [OneAtlas](https://oneatlas.airbus.com/)
