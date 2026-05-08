# Cloud and shadow masking

Per-pixel masks identifying cloud, shadow, cirrus, and (sometimes) snow. The first preprocessing step after loading optical imagery — *every downstream calculation depends on getting this right*.

## Quick guide by sensor

| Sensor | Built-in mask | Best free external | Notes |
|---|---|---|---|
| Sentinel-2 L2A | `SCL` (Scene Classification Layer) | [s2cloudless](s2cloudless.md), [OmniCloudMask](omnicloudmask.md) | SCL is fast but permissive on thin clouds. Union with s2cloudless for high-stakes work. |
| Sentinel-2 L1C | none in product | s2cloudless, Fmask 4.x | SCL only ships with L2A. |
| Landsat 8/9 L2 | `qa_pixel` (bitmask) | Fmask | qa_pixel is good but conservative. |
| Landsat 4–7 | similar QA in C2 | Fmask | |
| HLS | `Fmask` | (built in — already Fmask-based) | Use the Fmask band directly. |
| MODIS | per-product QA | OMCM (operational MODIS cloud mask, MOD35) | Use product-specific QA. |
| Planet | `usable_data_mask` (UDM2) | — | Reasonably reliable for non-tropical scenes. |

## The four families

### 1. Built-in QA bands (cheap, default)

Every sensor ships per-pixel quality flags. Use these unless you have a specific reason not to.

- Sentinel-2 L2A `SCL` — see [`../../01-data-sources/satellite-optical/sentinel-2.md`](../../01-data-sources/satellite-optical/sentinel-2.md)
- Landsat C2 `qa_pixel` — see [`../../01-data-sources/satellite-optical/landsat-8-9.md`](../../01-data-sources/satellite-optical/landsat-8-9.md)
- HLS `Fmask` — see [`../../01-data-sources/satellite-optical/hls.md`](../../01-data-sources/satellite-optical/hls.md)

### 2. Spectral / threshold methods

Operate on band reflectances directly. Examples:

- **Fmask** ([`fmask.md`](fmask.md)) — Zhu & Woodcock 2012, the long-time reference for Landsat. Updated through 4.x.
- **MAJA** — ESA / CNES atmospheric correction with built-in cloud detection for Sentinel-2 / VEN-µS. Used by THEIA.
- **CFMask** — Operational implementation of Fmask in Landsat C2.

### 3. Machine-learning models (better)

- **s2cloudless** ([`s2cloudless.md`](s2cloudless.md)) — single-scene Sentinel-2 LightGBM cloud probability model. The de facto S2 cloud-mask choice when SCL isn't enough.
- **ukis-csmask** ([`ukis-csmask.md`](ukis-csmask.md)) — DLR's segmentation model for Sentinel-2 and Landsat.
- **OmniCloudMask** ([`omnicloudmask.md`](omnicloudmask.md)) — Sensor-agnostic transformer-based mask, recent (2024+).
- **CloudSEN12** — Training dataset + benchmark; many models trained on it.

### 4. Compositing-based ("majority is clear")

If you can afford to wait, dense time series from S2 / Landsat / HLS let you do a percentile/median/BAP composite that washes out individual cloudy observations. See [`../time-series-and-composites/`](../time-series-and-composites/).

## Recommended default workflows

### Sentinel-2 L2A (single date)
1. Read `SCL` and keep classes `{4, 5, 6}` (vegetation / bare / water).
2. Run [s2cloudless](s2cloudless.md) and intersect (`SCL_clear AND s2cloudless_prob < 0.4`).
3. Optionally dilate the resulting cloud mask by 1–2 pixels to capture cloud edges.

### Landsat C2 L2 (single date)
1. Decode `qa_pixel` keeping bit 6 (Clear) = 1, **and** bit 4 (Cloud Shadow) = 0, **and** bit 3 (Cloud) = 0.
2. Optionally dilate.

### Long time series
1. Per-scene mask (above).
2. Composite as median (or BAP) over the window — see [`../time-series-and-composites/`](../time-series-and-composites/).

## Failure modes you should know

- **Bright surfaces** (snow, white roofs, salt flats) confuse cloud detectors → false positives.
- **Cloud shadows** are easy to miss when clouds are at scene edge or low-altitude. Always check shadow flags.
- **Thin cirrus** is often missed by SCL. Use the cirrus band (B10 in S2 L1C; not in L2A → use s2cloudless).
- **Smoke** from wildfires is treated as cloud by some classifiers but not others.
- **Mountain shadow** is sometimes flagged as cloud shadow incorrectly.

## See also

- [`fmask.md`](fmask.md), [`s2cloudless.md`](s2cloudless.md), [`ukis-csmask.md`](ukis-csmask.md), [`omnicloudmask.md`](omnicloudmask.md)
- [`../time-series-and-composites/`](../time-series-and-composites/)
