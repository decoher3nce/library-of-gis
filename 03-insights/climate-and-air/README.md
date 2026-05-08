# Climate and air insights

Decisions enabled by EO over the atmosphere — air quality, GHG emissions, climate adaptation.

## Patterns covered

- `methane-plume-detection.md` *(stub)* — Plume identification from EMIT, GHGSat, Carbon Mapper, MethaneSAT
- `no2-pollution.md` *(stub)* — TROPOMI NO2 spatial mapping, lockdown-style change detection
- `carbon-monitoring.md` *(stub)* — Above-ground biomass + soil carbon proxies
- `air-quality-pm25.md` *(stub)* — Aerosol-derived PM2.5 estimates
- `urban-heat-vulnerability.md` *(stub)* — Heat × population × vulnerability index

## Common data + processing

- **Atmospheric trace gases:** Sentinel-5P TROPOMI (NO2, CH4, CO, O3, SO2, HCHO, aerosol)
- **GHG point-source plumes:** EMIT (NASA, ISS), GHGSat (commercial), Carbon Mapper / Tanager (commercial), MethaneSAT
- **Surface temperature:** Landsat thermal, ECOSTRESS, MODIS LST
- **Biomass:** GEDI, ICESat-2, ALOS PALSAR-2, Lang et al. canopy heights
- **Reanalysis (climate normals + forecast):** ERA5, MERRA-2

## Tools worth knowing

- [ISOFIT](https://github.com/isofit/isofit) — joint atm+surface retrieval; used by EMIT
- [HARP](https://stcorp.github.io/harp/) / [CODA](https://stcorp.nl/coda/) — Sentinel-5P data manipulation
- [pyatmosphere](https://github.com/) and similar 6S/MODTRAN wrappers
- [Climate TRACE](https://climatetrace.org/) — operational annual emissions inventories
