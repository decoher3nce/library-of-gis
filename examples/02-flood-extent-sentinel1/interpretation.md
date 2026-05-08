# How to read the output

## What the outputs mean

### `out/water_pre.tif`
Boolean (uint8) raster — 1 where the pre-event median VV backscatter is below the water threshold, 0 elsewhere. This is your *baseline* water mask.

### `out/water_post.tif`
Same, but for the post-event window. This is *all* water in the post window — including normal seasonal water and the (potential) flood.

### `out/flood_mask.tif`
Boolean (uint8) raster — 1 where post-event water is present **and** the pixel is not part of the JRC permanent (max-extent) water layer. This is your "new water" estimate.

### `out/summary.json`
Areas in km² for each layer. **Web Mercator distorts area significantly away from the equator** — for accurate area accounting, change the output CRS to a local UTM zone (see [`../../02-processing/projections-and-crs/crs-cheatsheet.md`](../../02-processing/projections-and-crs/crs-cheatsheet.md)).

## What this output IS

- A first-pass new-water estimate suitable for triage and rapid mapping.
- A reference *pattern* you can adapt — replace the fixed threshold with Otsu, add HAND filtering, intersect with buildings/population for exposure.

## What this output is NOT

- A validated flood map. Production work requires HAND filtering, ground-reference checks, and ideally optical confirmation.
- A complete picture in vegetated terrain. Flooded vegetation often *increases* SAR backscatter (double-bounce), not decreases — so this approach misses many flooded forests / fields.
- Reliable in mountainous terrain. Radar shadow and layover create false low-backscatter regions that look like water.
- A statement about flood depth. SAR sees presence/absence of water, not how deep.

## Common false positives

| Pattern | Likely cause | Fix |
|---|---|---|
| New water aligns with mountain shadow | Radar shadow in steep terrain | Filter pixels in shadow geometry per orbit; use HAND |
| New water on long flat surfaces (parking lots, runways, calm lakes outside JRC) | Smooth-surface specular reflection | Mask out non-flood-prone land cover |
| New water = freshly tilled / wet field | Wet bare soil has low VV | Cross-check with crop / land-use mask |
| New water = high-incidence wind-flattened crop | Specular under wind events | Difficult — usually small, often acceptable |

## Common false negatives

- **Flooded vegetation** — VV can stay constant or *increase* (double-bounce). Use VH or VV/VH ratio change-detection.
- **Urban flooding** — corner reflectors keep backscatter high. Use multi-temporal coherence loss methods.
- **Sub-pixel flooding** — at 10 m, a flooded street between buildings is averaged with the building backscatter.
- **Very recent flood that drained before post-window** — composite hides transient floods. Use single post-event scene if event timing is known.

## Calibration to the literature

A "first-pass" Sentinel-1 flood algorithm with:
- median pre/post compositing
- fixed threshold around -17 dB for VV
- permanent-water exclusion
- no HAND or vegetation correction

…is roughly equivalent to the operational Copernicus EMS rapid-mapping baseline (refined by Otsu and HAND in their production chain). Expect ~70–85% accuracy against ground reference in the right conditions; lower in vegetated / mountainous / urban terrain.

References:
- Bauer-Marschallinger et al. 2022 — Global Flood Monitoring (GFM)
- Twele et al. 2016 — operational S1 flood mapping algorithm
- Nobre et al. 2011 — HAND model
- [Copernicus Emergency Management Service archive](https://emergency.copernicus.eu/) — for benchmarking against activated rapid maps

## Next steps for production

1. **Otsu threshold** — replace `WATER_THRESHOLD_DB` with `skimage.filters.threshold_otsu(vv_db)` computed per AOI.
2. **HAND filter** — derive HAND from [Copernicus DEM](../../01-data-sources/elevation-and-lidar/copernicus-dem.md) using `pysheds` / `whitebox`; drop flood pixels with HAND > N m (e.g., 15 m).
3. **Exposure** — read [Google Open Buildings](../../01-data-sources/derived-products/google-open-buildings.md) GeoParquet for the AOI, intersect with `flood_mask.tif`, count buildings.
4. **Population** — sum [WorldPop](../../01-data-sources/derived-products/worldpop.md) within the flood polygon.
5. **Ground-truth fusion** — see [`../../04-fusion/`](../../04-fusion/) for OSM, social, and news fusion patterns.
6. **Confidence** — output a per-pixel confidence based on number of post-event observations and backscatter stability.

## See also

- [`../../03-insights/disaster/flood-mapping.md`](../../03-insights/disaster/flood-mapping.md)
- [`../../02-processing/sar-processing/`](../../02-processing/sar-processing/)
- [`../../02-processing/projections-and-crs/crs-cheatsheet.md`](../../02-processing/projections-and-crs/crs-cheatsheet.md)
