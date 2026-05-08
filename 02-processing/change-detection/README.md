# Change detection

Identifying pixels or regions where the signal has shifted between two times *beyond noise*. Distinct from compositing: composites collapse time, change detection preserves it.

## Three paradigms

### 1. Bi-temporal differencing — pre/post compare

Simple: subtract pre from post (NDVI, NBR, water index). Threshold the result.

- **Burn severity** — `dNBR = NBR_pre - NBR_post`. Standard since the early 2000s.
- **Flood extent** — pre-flood SAR backscatter vs post-flood. Drop in dB → new water.
- **Deforestation pulse** — single year NDVI / NBR change.

Pros: simple, fast, intuitive. Cons: noisy without good cloud masking; no time-context.

### 2. Trajectory algorithms — fit a model to a per-pixel time series

Each pixel is a time series; fit segments and detect breakpoints.

| Algorithm | What | Notes |
|---|---|---|
| [LandTrendr](landtrendr.md) | Piecewise-linear segments fit to annual NDVI/NBR | Industry standard for forest disturbance |
| [CCDC (Continuous Change Detection)](ccdc.md) | Harmonic + linear model fit incrementally | Detects sub-annual change; needs dense Landsat |
| [BFAST](bfast.md) | Seasonal + trend + remainder decomposition | Bayesian-style break detection |
| [PyCCD](pyccd.md) | Python port of CCDC | |
| [BFASTmonitor](bfast.md) | Operational online variant of BFAST | Real-time monitoring |

### 3. Anomaly / probabilistic methods

Compare current observation against a learned baseline. Useful for fast operational alerts.

- **Z-score against historical median** — observation > k * stdev → flag.
- **Reference-distribution probabilistic models** — e.g., GLAD alerts use a Bayesian disturbance probability.
- **Variational / autoencoder anomaly** — for high-dimensional inputs.

## Operational reference systems

| System | What | Notes |
|---|---|---|
| **GLAD alerts** (UMD) | Sub-weekly forest disturbance alerts, Sentinel-2 | Used by Global Forest Watch |
| **RADD alerts** (WUR) | Sentinel-1 SAR-based forest disturbance alerts | Tropics |
| **DETER** (INPE) | MODIS-based deforestation alerts for Brazil | |
| **PRODES** (INPE) | Annual deforestation map for Amazon | |
| **EFFIS** (EU JRC) | European fire information / alerts | |

## How to choose

- **Have two dates of imagery, one event:** bi-temporal differencing.
- **Have a long time series, looking for past breakpoints:** LandTrendr / CCDC / BFAST.
- **Want to monitor in near-real-time:** BFASTmonitor or a probabilistic alert pipeline; or use GLAD/RADD if forest-domain.
- **Want to detect class transitions (e.g., crop → built-up):** classify each epoch ([`../classification-and-segmentation/`](../classification-and-segmentation/)) and tabulate transitions.

## See also

- [`../time-series-and-composites/`](../time-series-and-composites/)
- [`../../03-insights/forestry/deforestation-monitoring.md`](../../03-insights/forestry/deforestation-monitoring.md)
- [`../../03-insights/disaster/wildfire-burn-severity.md`](../../03-insights/disaster/wildfire-burn-severity.md)
