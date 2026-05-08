# Satellite — other modalities

Niche but high-value: nightlights, atmospheric chemistry, GHG plume detection, precipitation, altimetry.

## Nightlights

| Mission | Notes |
|---|---|
| [VIIRS Black Marble (NASA)](viirs-nightlights.md) | Daily nightlights at 500 m, 2012–present |
| DMSP-OLS (legacy) | 1992–2013 — long historical baseline |

Use cases: economic activity proxies, electrification, conflict / displacement detection, fishing fleet tracking.

## Atmospheric chemistry

| Mission | Bands / Gases | Resolution |
|---|---|---|
| [Sentinel-5P / TROPOMI](tropomi.md) | NO2, CH4, CO, O3, SO2, HCHO, aerosol | 5.5 × 3.5 km |
| OMI (Aura) | Predecessor to TROPOMI; longer record | 13 × 24 km |
| GOSAT, OCO-2/3 | CO2, CH4 | Sparse footprints |

## High-resolution GHG plume detection

| Mission | Notes |
|---|---|
| [MethaneSAT](methanesat-and-ghg.md) | Methane, ~500 m, area mode, EDF/MIT — launched 2024 |
| Carbon Mapper / Tanager | CH4, CO2 plumes from hyperspectral |
| GHGSat | Commercial, 25 m, ~weekly tasked acquisitions |
| EMIT (ISS) | CH4 plume detections from imaging spectrometer — published as L2B product |

## Precipitation

| Mission | Notes |
|---|---|
| GPM IMERG | 0.1° (~10 km), half-hourly, 2000+ |
| CHIRPS | 0.05°, daily, 1981+, climate-quality precipitation |

## Altimetry

| Mission | What | Notes |
|---|---|---|
| ICESat-2 | Photon-counting lidar — surface elevation transects | See [`../elevation-and-lidar/icesat-2.md`](../elevation-and-lidar/icesat-2.md) |
| GEDI | Waveform lidar from ISS — forest canopy structure | |
| Sentinel-3 SRAL, SARAL/AltiKa | Sea surface height, wave height | |
| SWOT | Surface water and ocean topography | Launched 2022 — water heights everywhere |

## Other

| Mission | What |
|---|---|
| SMAP | Soil moisture passive microwave |
| GRACE-FO | Gravity field anomalies → terrestrial water storage |
| MAGSAT, Swarm | Earth magnetic field |
