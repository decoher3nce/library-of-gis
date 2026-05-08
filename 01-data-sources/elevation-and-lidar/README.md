# Elevation and lidar

Digital Elevation Models (DEMs), Digital Surface Models (DSMs), and lidar point clouds.

## Free global / regional DEMs

| Source | Resolution | Coverage | Notes |
|---|---|---|---|
| [SRTM](srtm.md) | 30 m (1″) | ±60° lat | NASA workhorse, 2000 mission |
| [Copernicus DEM (GLO-30 / GLO-90)](copernicus-dem.md) | 30 m / 90 m | Global | Best free global DEM today (TanDEM-X based) |
| [NASADEM](nasadem.md) | 30 m | ±60° lat | SRTM reprocessed with newer algorithms |
| [ASTER GDEM v3](aster-gdem.md) | 30 m | ±83° lat | Older optical-stereo |
| [ArcticDEM / REMA](arcticdem-rema.md) | 2 m | Arctic / Antarctic | High-res polar DEMs from sub-meter optical |

## US-only

| Source | Resolution | Notes |
|---|---|---|
| [USGS 3DEP](usgs-3dep.md) | 1 m + lidar | Nationwide lidar program; varies by state |

## Lidar / altimeter

| Source | What | Notes |
|---|---|---|
| [ICESat-2 (ATL08, ATL13)](icesat-2.md) | Spaceborne photon-counting lidar | Sparse but global; canopy heights and elevation transects |
| [GEDI](../satellite-other/gedi.md) | Spaceborne waveform lidar from ISS | Tropical / temperate forest structure |
| [OpenTopography](opentopography.md) | Aggregator of lidar datasets | Search by AOI; mix of free and embargoed |

## How to choose

- **Default global DEM:** Copernicus DEM GLO-30. Best vertical accuracy for free coverage.
- **Inside ±60° lat with strict NASA / public-domain need:** NASADEM.
- **Polar regions:** ArcticDEM (north of 60°N) or REMA (Antarctica).
- **CONUS lidar-quality:** USGS 3DEP via OpenTopography.
- **Forest canopy heights, global sparse:** GEDI + ICESat-2 + Lang et al. canopy height map (derived).
