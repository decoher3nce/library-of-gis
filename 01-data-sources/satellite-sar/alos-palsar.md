# ALOS PALSAR / PALSAR-2

> L-band SAR — penetrates vegetation canopy, sees biomass and soil moisture differently from C-band Sentinel-1.

## At a glance

| Field | Value |
|---|---|
| **Operator** | JAXA (Japan Aerospace Exploration Agency) |
| **Cost** | Archives free (PALSAR-1, ~2006–2011); PALSAR-2 (2014–present) commercial via JAXA, archive snapshots free for research |
| **License** | Per JAXA terms; ALOS-1 mosaics widely redistributed |
| **Coverage** | Global, biased to AOIs requested in tasking plans |
| **Spatial resolution** | 10–100 m depending on mode |
| **Temporal resolution** | 14 days (PALSAR-2) |
| **Bands** | L-band (1.27 GHz), HH/HV (default), full-pol on request |
| **Archive depth** | PALSAR-1 2006–2011 (sensor failed); PALSAR-2 2014–present; **ALOS-4 launched 2024** |

## What it's good for

- **Biomass and AGB** in tropical / temperate forests — L-band penetrates canopy, less saturation than C-band.
- **Soil moisture** under vegetation cover.
- **Long-baseline change detection** using the global ALOS-1 PALSAR mosaics (annual 25 m global coverage 2007–2010, 2015+).
- Fusion with Sentinel-1 to combine L-band biomass with C-band cropland sensitivity.

## What it's not good for

- High cadence (14 days; gaps in archive).
- Free near-real-time work — go to Sentinel-1.
- Open Python notebook workflows — most access still goes through JAXA's portal or partner platforms.

## How to access

- **JAXA Earth-graphy** — [jaxa.earth](https://jaxa.earth/) and [auig2.jaxa.jp](https://auig2.jaxa.jp/) (G-Portal).
- **Annual global mosaics** are free and on Earth Engine: `JAXA/ALOS/PALSAR/YEARLY/SAR_EPOCH` (PALSAR-2, 25 m, 2015+) and `JAXA/ALOS/PALSAR/YEARLY/SAR` (PALSAR-1, 2007–2010).
- **ASF Vertex** also archives some PALSAR-1 / PALSAR-2 products.

## Gotchas

- **Lower availability than Sentinel** — don't assume coverage exists for every AOI.
- **Polarization availability varies** by mode and acquisition campaign.
- **Tasking is paid.** Free access is mostly archive + global mosaics.

## Related entries

- [`sentinel-1.md`](sentinel-1.md)
- `03-insights/forestry/biomass-estimation.md`

## References

- [ALOS-2/PALSAR-2 home](https://www.eorc.jaxa.jp/ALOS-2/en/)
- [ALOS-4 (PALSAR-3) home](https://www.eorc.jaxa.jp/ALOS-4/en/)
- [Global PALSAR mosaics on EE](https://developers.google.com/earth-engine/datasets/catalog/JAXA_ALOS_PALSAR_YEARLY_SAR_EPOCH)
