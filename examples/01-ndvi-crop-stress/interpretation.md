# How to read the output

## What the outputs mean

### `out/ndvi_median.tif`
Per-pixel median NDVI over the date range, after cloud masking. Values are in [-1, 1].

| NDVI | What it usually means (mid-summer) |
|---|---|
| < 0 | Water, snow, very bright surfaces |
| 0 – 0.2 | Bare soil, urban, very sparse vegetation |
| 0.2 – 0.4 | Stressed / sparse vegetation, recently emerged crops |
| 0.4 – 0.6 | Moderate vegetation, mid-growth crops, grassland |
| 0.6 – 0.85 | Dense / healthy vegetation, peak-growth crops, forest |
| > 0.85 | Saturated — usually closed canopy |

### `out/stress_mask.tif`
Boolean (uint8) raster — 1 where the median NDVI is at least K standard deviations below the AOI median, 0 otherwise, 255 nodata.

### `out/summary.json`
Numeric summary with `aoi_median_ndvi`, `stress_threshold`, `stressed_pct`.

## What this output IS

- A within-AOI relative anomaly map. Useful for "where in *this AOI* is greenness depressed."
- A reference *pattern* you can adapt — replace per-pixel with field-zonal, or replace within-AOI baseline with prior-year baseline.

## What this output is NOT

- An absolute crop-stress diagnosis. NDVI depression has many causes; "stress" is one.
- A field-level alert. The output is per-pixel; production needs field polygons + zonal stats.
- Validated for any region or crop. The threshold (`STRESS_K * std`) is a seed value.
- A statement about cause. NDVI low can mean: stress, recent harvest, recent tillage, rotation gap, smoke contamination, or cloud-mask leakage.

## Common false positives

| Pattern in output | Likely cause |
|---|---|
| Stress mask follows roads / built-up | Real low NDVI of impervious surface — mask out built-up / roads upstream |
| Stress mask follows water bodies | Water has very low NDVI — mask out water (NDWI > 0 or use [JRC GSW](../../01-data-sources/derived-products/jrc-global-surface-water.md)) |
| Stress mask shows linear cloud-edge artifacts | Cloud mask leakage — increase `s2cloudless` threshold or dilate SCL mask |
| Stress mask shows entire fields freshly bare | Recent harvest / tillage, not stress — cross-check with crop calendar |
| Stress mask shows fields after senescence (late season) | Normal phenology — adjust the date window |

## Common false negatives

- **Saturation** in dense canopies — NDVI plateaus at ~0.85, real stress in those fields gets masked. Use **NDRE** or **kNDVI** instead.
- **Mixed pixels** at field boundaries — small-field analysis at 10 m sees lots of edge mixing.
- **Recovered stress within the window** — averaging hides transient events; switch to per-scene anomaly tracking for early-warning.

## What to add for production

1. **Field-zonal aggregation.** Replace `stress_mask = ndvi_med < threshold` with `mean_ndvi_per_field = zonal_stats(fields, ndvi_med, "mean")`.
2. **Crop-aware baseline.** Don't compare every pixel to the AOI median — compare each field to fields *of the same crop* in the same district.
3. **Phenological alignment.** Compare to the same phenological week, not the calendar week.
4. **Multi-date trajectory.** A single composite hides timing — track the per-scene NDVI decline rate.
5. **Confidence reporting.** Output a per-flag `confidence` based on cloud-cover history, neighbor consensus, and prior-year anomaly.

## See also

- [`../../03-insights/agriculture/crop-stress-monitoring.md`](../../03-insights/agriculture/crop-stress-monitoring.md)
- [`../../02-processing/spectral-indices/reference-table.md`](../../02-processing/spectral-indices/reference-table.md)
- [`../../04-fusion/socioeconomic-fusion/`](../../04-fusion/socioeconomic-fusion/)
