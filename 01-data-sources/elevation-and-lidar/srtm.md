# SRTM (Shuttle Radar Topography Mission)

> The original free global DEM, 30 m, 2000 mission. Workhorse for two decades. Largely superseded by Copernicus DEM and NASADEM but still ubiquitous in tools and tutorials.

## At a glance

| Field | Value |
|---|---|
| **Operator** | NASA / NGA |
| **Cost** | Free |
| **License** | Public domain |
| **Source data** | C-band SAR interferometry from Space Shuttle Endeavour, Feb 2000 |
| **Coverage** | ±60° latitude (no high Arctic / Antarctic) |
| **Spatial resolution** | 30 m (1″) since 2014 release |
| **Vertical accuracy** | ~6 m absolute, ~10 m relative |
| **Reference** | EGM96 geoid |

## What it's good for

- Backwards-compatible workflows where SRTM is the historical input.
- Quick visualization where Copernicus DEM would be overkill.
- Regions where Copernicus DEM has known issues (rare).

## What it's not good for

- New work — prefer Copernicus DEM (better accuracy) or NASADEM (SRTM reprocessed).
- Polar regions.
- Anywhere with significant 2000–present topographic change.

## How to access

- Earth Engine: `USGS/SRTMGL1_003`
- USGS EarthExplorer: search "SRTM 1 Arc-Second Global"
- OpenTopography: hosts SRTM downloads with AOI clipping

## Related entries

- [`copernicus-dem.md`](copernicus-dem.md) — modern replacement
- [`nasadem.md`](nasadem.md) — SRTM reprocessed

## References

- [USGS SRTM page](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-shuttle-radar-topography-mission-srtm-1)
- [OpenTopography SRTM](https://opentopography.org/learn/SRTM)
