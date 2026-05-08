# JRC Global Surface Water

> 30 m global record of surface water 1984–present, derived from the entire Landsat archive. The authoritative free reference for "is this place ever water, sometimes water, or always water?"

## At a glance

| Field | Value |
|---|---|
| **Operator** | EU Joint Research Centre (JRC) |
| **Cost** | Free |
| **License** | Reuse with attribution; verify per-version terms |
| **Resolution** | 30 m (Landsat-derived) |
| **Coverage** | Global, 1984–present |
| **Layers** | Permanent water, seasonal water, transitions, occurrence, change, max-extent |
| **Updates** | Annual through latest GSW releases |

## What it's good for

- **Permanent water mask** for excluding water in land analyses.
- **Flood discrimination** — identify "this is *new* water" vs "this is normal seasonal water" by comparing flood detections to the seasonality layer.
- Reservoir / lake monitoring.
- Coastline change baseline.

## What it's not good for

- Sub-30 m features — small ponds and narrow rivers are missed.
- Sub-monthly cadence — derived from Landsat archive at 16-day cadence per sensor.
- Real-time operations — current release lags by ~1 year.

## Layers

| Layer | What |
|---|---|
| **Occurrence** | % of months with valid observation that water was detected (1984+) |
| **Change** | Difference between two epochs |
| **Seasonality** | Months/year of water in average year |
| **Recurrence** | Inter-annual variability |
| **Transitions** | Per-pixel category: permanent → not, seasonal → permanent, etc. |
| **Max extent** | Any-time water extent over period of record |

## How to access

### Earth Engine
```python
import ee
ee.Initialize()
gsw = ee.Image("JRC/GSW1_4/GlobalSurfaceWater")
permanent = gsw.select("max_extent").eq(1)
seasonality = gsw.select("seasonality")
```

### MPC
Collection `jrc-gsw`.

### Direct download
[global-surface-water.appspot.com](https://global-surface-water.appspot.com/)

## Gotchas

- **Includes oceans** — mask coastlines if your AOI is coastal.
- **Definition of "permanent"** is statistical, not legal. Reservoirs that fill seasonally appear as seasonal.
- **Versions matter.** v1.4 (current as of writing) extends through 2021/2022. Check current release.

## Related entries

- `03-insights/water/surface-water-extent.md`
- `03-insights/disaster/flood-mapping.md`
- [`../satellite-sar/sentinel-1.md`](../satellite-sar/sentinel-1.md)

## References

- [JRC Global Surface Water portal](https://global-surface-water.appspot.com/)
- [Pekel et al. 2016, Nature](https://doi.org/10.1038/nature20584) — methodology paper
