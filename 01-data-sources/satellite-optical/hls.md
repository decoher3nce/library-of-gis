# HLS — Harmonized Landsat Sentinel-2

> A NASA-produced harmonization of Landsat-8/9 OLI and Sentinel-2 MSI to a common 30 m grid with consistent radiometry. The "best of both" for time-series work.

## At a glance

| Field | Value |
|---|---|
| **Operator** | NASA Marshall + USGS |
| **Cost** | Free |
| **License** | Public domain |
| **Coverage** | Global land |
| **Spatial resolution** | 30 m (resampled — Sentinel-2 native bands resampled from 10/20 m) |
| **Temporal resolution** | ~2–3 days combined (S2A + S2B + L8 + L9) |
| **Spectral resolution** | Common bands: coastal, blue, green, red, NIR, SWIR1, SWIR2; Sentinel-2 red-edge bands kept; Landsat thermal not included |
| **Latency** | ~2–3 days |
| **Archive depth** | 2013 (L8) / 2015 (S2) – present |
| **Versions** | HLS v2.0 current — collections `HLSL30` (Landsat) and `HLSS30` (Sentinel-2) |

## What it's good for

- Dense vegetation/crop time series at 30 m without cherry-picking sensors.
- Cross-sensor change detection where you don't want artifacts from acquiring sensor switches.
- Cloud-busting — combining sensors increases the chance of a clear pixel in any week.
- Continental-scale workflows that want one consistent feed.

## What it's not good for

- 10 m-native applications — HLS is on a 30 m grid. Use Sentinel-2 directly.
- Thermal — HLS doesn't include Landsat thermal.
- Sub-day cadence (try Planet PlanetScope).

## How to access

### NASA Earthdata
```python
import earthaccess
earthaccess.login()
results = earthaccess.search_data(
    short_name="HLSS30",   # Sentinel-2 part; HLSL30 for Landsat
    version="2.0",
    bounding_box=(-100.5, 40.0, -100.4, 40.1),
    temporal=("2024-06-01", "2024-08-31"),
)
```

### MPC
Collections `hls2-l30` and `hls2-s30`.

### Earth Engine
`NASA/HLS/HLSL30/v002` and `NASA/HLS/HLSS30/v002`.

## Bands

Common harmonized bands across both products use Sentinel-2 names (`B01`–`B12`), all on the 30 m grid:

| Band | What |
|---|---|
| B01 | Coastal aerosol |
| B02 | Blue |
| B03 | Green |
| B04 | Red |
| B05–B07 | Red-edge (S30 only — L30 fills with NIR for compatibility) |
| B08, B8A | NIR |
| B11, B12 | SWIR-1, SWIR-2 |
| Fmask | Quality / cloud mask |

## Fmask values

HLS uses **Fmask** for QA (not Sentinel-2 SCL):

| Bit | Meaning |
|---|---|
| 0 | Cirrus |
| 1 | Cloud |
| 2 | Adjacent to cloud/shadow |
| 3 | Cloud shadow |
| 4 | Snow/ice |
| 5 | Water |
| 6–7 | Aerosol level |

Common keep mask: `Fmask == 0` (none of the above set).

## Gotchas

- **Two collections** — `HLSL30` (Landsat) and `HLSS30` (Sentinel-2). Query both, then concat by date.
- **Tile system** — HLS uses MGRS tiles (same as Sentinel-2).
- **Red-edge in HLSS30 only.** If your algorithm needs red-edge (NDRE), drop the Landsat half or substitute.

## Related entries

- [`sentinel-2.md`](sentinel-2.md), [`landsat-8-9.md`](landsat-8-9.md)
- `02-processing/time-series-and-composites/`
- `02-processing/cloud-and-shadow-masking/fmask.md`

## References

- [HLS at NASA](https://hls.gsfc.nasa.gov/)
- [HLS user guide](https://lpdaac.usgs.gov/documents/1326/HLS_User_Guide_V2.pdf)
- [MPC HLS Sentinel-2](https://planetarycomputer.microsoft.com/dataset/hls2-s30)
- [MPC HLS Landsat](https://planetarycomputer.microsoft.com/dataset/hls2-l30)
