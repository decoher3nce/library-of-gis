# Example 01 — NDVI crop stress monitoring

End-to-end demonstration: pull Sentinel-2 L2A from Microsoft Planetary Computer, mask clouds, compute NDVI, build a median composite over a window, and flag pixels that are meaningfully below the AOI median.

This implements the [crop-stress-monitoring insight](../../03-insights/agriculture/crop-stress-monitoring.md) at its simplest — pixel-level rather than field-zonal. Adapt by passing field polygons to the zonal step.

## What you'll see

After ~1–3 minutes:

- `out/ndvi_median.tif` — median NDVI for the AOI / date range as a COG
- `out/stress_mask.tif` — boolean mask of pixels meaningfully below the AOI median
- `out/summary.json` — counts and statistics
- Console output:
  ```
  Searched scenes: N
  Used scenes (cloud_cover<30%): M
  AOI median NDVI: 0.5xx
  Stress threshold: 0.4xx
  Pixels flagged as stressed: x.x %
  ```

## Default AOI

A small ~10 km × 10 km area in western Nebraska cropland (Sandhills/Platte transition). Mid-summer 2024. **Edit the constants at the top of `script.py` for your AOI.**

## Run

```bash
pip install -r requirements.txt
python script.py
```

No auth required. MPC signs the COG URLs on the fly.

## Files

- `script.py` — the pipeline
- `requirements.txt` — pinned dependencies
- `data-source.md` — pointer to the Sentinel-2 entry
- `interpretation.md` — how to read the output, common failure modes

## What this is NOT

- Field-zonal analysis (it's pixel-level — replace `aoi_bbox` step with a field-polygon zonal stat for production use)
- Validated for any specific region / crop / year
- Robust against extreme cloud cover (it just discards heavy-cloud scenes)
- Alerting / dashboarding / scheduling

## What to adapt

| Constant | Default | What it does |
|---|---|---|
| `AOI_BBOX` | (-100.5, 40.0, -100.4, 40.1) | The bounding box you care about |
| `DATE_RANGE` | "2024-06-01/2024-08-31" | The composite window |
| `MAX_CLOUD_COVER` | 30 | Per-scene cloud cover filter |
| `STRESS_K` | 1.0 | Stdevs below median to flag as stressed |
| `RESOLUTION` | 20 | Output resolution in m (S2 native is 10/20/60) |

## See also

- Insight: [`../../03-insights/agriculture/crop-stress-monitoring.md`](../../03-insights/agriculture/crop-stress-monitoring.md)
- Data: [`../../01-data-sources/satellite-optical/sentinel-2.md`](../../01-data-sources/satellite-optical/sentinel-2.md)
- Catalog: [`../../01-data-sources/catalogs/microsoft-planetary-computer.md`](../../01-data-sources/catalogs/microsoft-planetary-computer.md)
- Indices: [`../../02-processing/spectral-indices/reference-table.md`](../../02-processing/spectral-indices/reference-table.md)
- Cloud masking: [`../../02-processing/cloud-and-shadow-masking/README.md`](../../02-processing/cloud-and-shadow-masking/README.md)
