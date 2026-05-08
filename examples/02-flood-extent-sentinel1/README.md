# Example 02 — Flood extent mapping with Sentinel-1 SAR

End-to-end demonstration: pull pre- and post-event Sentinel-1 RTC backscatter from Microsoft Planetary Computer, threshold for water in each, subtract permanent water from JRC Global Surface Water, and report the new-water polygon area.

This implements the [flood-mapping insight](../../03-insights/disaster/flood-mapping.md) at its core. Production work would add Otsu adaptive thresholding, HAND filtering, and exposure cross-tabulation against buildings + population — see the insight entry for that pattern.

## What you'll see

After ~1–3 minutes:

- `out/flood_mask.tif` — boolean mask of new-water pixels (post-event water, excluding permanent water)
- `out/water_pre.tif`, `out/water_post.tif` — pre/post water masks (intermediate)
- `out/summary.json` — areas in km²
- Console output:
  ```
  Pre-event scenes used: N
  Post-event scenes used: M
  Pre-event water (within AOI): X.XX km²
  Post-event water (within AOI): Y.YY km²
  Permanent water (JRC max-extent): Z.ZZ km²
  Estimated NEW water (post − permanent): A.AA km²
  ```

## Default AOI

A small ~25 km × 25 km area near the Buffalo Bayou / Houston (Texas) — known historical flood region. **The default dates may not have a recent flood** — edit the constants at the top of `script.py` for an event you care about.

## Run

```bash
pip install -r requirements.txt
python script.py
```

No auth required. MPC signs the COG URLs on the fly.

## What this is NOT

- A complete operational flood-mapping system — see [flood-mapping insight](../../03-insights/disaster/flood-mapping.md) for the full chain.
- Otsu-thresholded — uses a fixed dB threshold for clarity. Production should use Otsu within the AOI.
- HAND-filtered — production should drop pixels with elevation too high above the nearest stream.
- Exposure-quantified — to count buildings and people exposed, intersect `flood_mask.tif` with [Google Open Buildings](../../01-data-sources/derived-products/google-open-buildings.md) and [WorldPop](../../01-data-sources/derived-products/worldpop.md).

## What to adapt

| Constant | Default | What it does |
|---|---|---|
| `AOI_BBOX` | (-95.6, 29.6, -95.4, 29.8) | The bounding box you care about |
| `PRE_DATE_RANGE` | "2024-04-01/2024-05-15" | Pre-event window for baseline composite |
| `POST_DATE_RANGE` | "2024-07-01/2024-07-15" | Post-event window |
| `WATER_THRESHOLD_DB` | -17.0 | VV backscatter threshold for water |
| `RESOLUTION` | 20 | Output resolution in m (S1 RTC native is 10 m) |

## See also

- Insight: [`../../03-insights/disaster/flood-mapping.md`](../../03-insights/disaster/flood-mapping.md)
- Data: [`../../01-data-sources/satellite-sar/sentinel-1.md`](../../01-data-sources/satellite-sar/sentinel-1.md)
- Permanent water: [`../../01-data-sources/derived-products/jrc-global-surface-water.md`](../../01-data-sources/derived-products/jrc-global-surface-water.md)
- Catalog: [`../../01-data-sources/catalogs/microsoft-planetary-computer.md`](../../01-data-sources/catalogs/microsoft-planetary-computer.md)
