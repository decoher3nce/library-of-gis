# Satellite — optical (visible / NIR / SWIR)

Multispectral imagery from satellite. The default modality for most "what does the surface look like" questions.

## Free, open, workhorse missions

| Mission | Resolution | Revisit | Bands | Best for |
|---|---|---|---|---|
| [Sentinel-2](sentinel-2.md) | 10 / 20 / 60 m | ~5 days (2 sats) | 13 VIS/NIR/SWIR | Field-scale agriculture, water, urban |
| [Landsat 8/9](landsat-8-9.md) | 30 m + 100 m thermal | 8 days (combined) | 11 (incl. thermal) | Long time series back to 1972, thermal |
| [MODIS](modis.md) | 250 / 500 / 1000 m | Daily | 36 | Cadence-over-resolution; continental phenology |
| [HLS](hls.md) | 30 m harmonized | ~2–3 days combined | Common bands across L8/L9/S2 | Time series that needs both Sentinel and Landsat fused |

## Free with caveats

| Mission | Notes |
|---|---|
| [Planet NICFI](planet.md) | Free monthly basemaps for tropical forest monitoring; non-commercial |

## Commercial

| Mission | Best resolution | Notes |
|---|---|---|
| [Planet PlanetScope](planet.md) | ~3 m | Daily global; subscription |
| [Planet SkySat](planet.md) | ~50 cm | On-demand tasking |
| [Maxar WorldView](maxar.md) | ~30 cm | Highest publicly-available res; per-scene or subscription |
| [Airbus Pleiades / SPOT](airbus.md) | 50 cm / 1.5 m | Per-scene or subscription |
| BlackSky, Satellogic | ~1 m | High revisit, mid-resolution |

## How to choose

| Question | Answer |
|---|---|
| Free, defaults: 10 m, 5-day revisit, global, 2015–present | **Sentinel-2** |
| Free, longest archive (1972), needs thermal | **Landsat 8/9** + legacy |
| Free, daily cadence, large AOI, coarse OK | **MODIS** |
| Free, dense time series fused S2 + L8/L9 | **HLS** |
| Sub-meter, paid, on-demand | **Planet SkySat** or **Maxar** |
| 3 m, daily, paid subscription, large AOI | **Planet PlanetScope** |
