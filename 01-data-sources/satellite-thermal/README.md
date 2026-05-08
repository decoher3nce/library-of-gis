# Satellite — thermal

Long-wave infrared sensing — measures emitted heat from the surface. Surface temperature, urban heat islands, fire detection, irrigation efficiency, geothermal anomalies.

## Free missions

| Mission | Native res | Revisit | Notes |
|---|---|---|---|
| [Landsat 8/9 TIRS](landsat-thermal.md) | 100 m → resampled 30 m | 8 days combined | Bands 10/11; daytime + nighttime acquisitions |
| [ECOSTRESS](ecostress.md) | 70 m | 3–5 days variable (ISS orbit) | Diurnal coverage; great for water-stressed crops |
| [MODIS LST](modis-lst.md) | 1 km | Daily (Terra+Aqua) | Long record from 2000 |
| Sentinel-3 SLSTR | 1 km | Daily | Dual-view, also fire detection |
| **Soon: TRISHNA, LSTM, SBG** | 30–50 m | Sub-weekly | Thermal-mission gap-fillers planned for late 2020s |

## Commercial

| Mission | Notes |
|---|---|
| Constellr | High-res thermal microsat constellation |
| Hydrosat | Daily 50 m thermal — early commercial operations |
| Albedo | Sub-meter optical + thermal — early-stage |

## Why thermal matters

- **Surface temperature ≠ air temperature.** Thermal sees the radiating surface.
- **ET (evapotranspiration)** can be estimated from thermal + meteorology — water-use signal at the field scale.
- **Urban heat islands** show up cleanly in thermal vs surrounding rural.
- **Fire / hotspot detection** uses high-temperature outliers in MIR/TIR.
- **Irrigation status** — wet, transpiring crops are cooler than dry, stressed crops.

## Common derived products

- **LST** (Land Surface Temperature) — typical end product, in Kelvin.
- **ET** (Evapotranspiration) — derived (e.g., METRIC, SEBAL, SSEBop algorithms).
- **PT-JPL, DisALEXI** — alternative ET algorithms specifically tied to ECOSTRESS.
