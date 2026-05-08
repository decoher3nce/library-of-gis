# Ancillary data sources

Non-EO inputs that fuse with satellite data to produce decisions. The "second column" in most insight pipelines.

## Weather and climate

| Source | What | Resolution / cadence | Notes |
|---|---|---|---|
| ERA5 (ECMWF) | Reanalysis: temp, wind, precip, radiation, etc. | 0.25°, hourly, 1940–present | Free; AWS / GEE / CDS access |
| GPM IMERG | Precipitation | 0.1°, half-hourly | Near-real-time |
| CHIRPS | Daily precipitation, climate-quality | 0.05°, 1981+ | Better for long-term droughts |
| NOAA GFS / HRRR | Forecast (US-centric for HRRR) | Variable | Operational use |
| Open-Meteo, Visual Crossing | Aggregated weather APIs | Variable | Friendly APIs for app dev |

## Population and socioeconomic

| Source | What | Notes |
|---|---|---|
| [WorldPop](../derived-products/worldpop.md) | Population disaggregated to 100 m | |
| [GHS-POP (JRC)](../derived-products/ghs-pop.md) | Population from built-up + census | |
| GPW v4 (CIESIN) | Census in raster | |
| HDX (Humanitarian Data Exchange) | Per-country humanitarian datasets | OCHA-curated |
| Demographic and Health Surveys (DHS) | Health/wellbeing surveys | Sub-national pointsets |

## Mobility and movement

| Source | Notes |
|---|---|
| Cuebiq, Veraset, X-Mode (commercial) | Aggregated cell-phone movement |
| Meta Data for Good (Movement Range Maps) | Free, anonymized aggregates by admin region |
| Strava Metro | Activity heatmaps for cities |
| AIS (ship tracking) | Real-time, NOAA / commercial aggregators |
| ADS-B (aircraft) | Real-time from FlightRadar / OpenSky |

## Citizen science and crowdsourced

| Source | What |
|---|---|
| eBird | Bird observations |
| iNaturalist | Species observations |
| GLOBE Observer | Citizen Earth observation |
| OpenAerialMap | Crowdsourced aerial imagery |
| MapSwipe | Building / road mapping for HOT |

## Social / news / web

| Source | What | Notes |
|---|---|---|
| GDELT | Global news event database, near-real-time | Free; large |
| ACLED | Conflict events, sub-national | Free for researchers |
| Twitter / X firehose, Reddit, Mastodon | Social signal | Per-platform terms |
| OpenStreetMap changesets | Mapping activity itself as a signal | Free |
| Bluesky firehose | Increasingly useful for real-time event signal | Free |

## Energy and infrastructure

| Source | What |
|---|---|
| Global Power Plant Database (WRI) | ~30k power plants worldwide |
| OpenEEW | Earthquake early warning network |
| OpenStreetMap power lines | Where mapped |
| Climate TRACE | Annual emissions inventories |

## Why this matters

For most small-customer questions, the EO-only signal is *suggestive*. The decision-grade insight comes from fusing EO with one or more of the above. See [`../../04-fusion/`](../../04-fusion/) for the patterns.
