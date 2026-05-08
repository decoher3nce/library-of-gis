# s2cloudless

> Sentinel-2 cloud probability per pixel, produced by a LightGBM model on the 10 native S2 bands. The de facto choice when Sentinel-2 SCL isn't enough.

## At a glance

| Field | Value |
|---|---|
| **Author** | Sentinel Hub (Sinergise) |
| **License** | CC BY-SA 4.0 |
| **Language** | Python |
| **Inputs** | Sentinel-2 L1C or L2A (10 bands at 10/20 m) |
| **Output** | Cloud probability per pixel (0–1) |
| **Model** | LightGBM trained on a multi-scene labeled set |
| **Speed** | Fast — single scene in seconds on CPU |

## What it solves

Sen2Cor's SCL is fast but biased: it under-detects thin clouds and cloud edges. s2cloudless gives you a *probability map*, lets you threshold to your needs, and dilates / erodes for tighter masks.

## Use it

### Standalone Python
```python
from s2cloudless import S2PixelCloudDetector
import numpy as np

# bands shape: (1, H, W, 10)  — one scene, 10 bands at 10 m
# bands order matches the model: B01, B02, B04, B05, B08, B8A, B09, B10, B11, B12

detector = S2PixelCloudDetector(threshold=0.4, average_over=4, dilation_size=2)
prob = detector.get_cloud_probability_maps(bands)
mask = detector.get_cloud_masks(bands)
```

### In Earth Engine (community port)
```python
import ee
ee.Initialize()
s2 = ee.Image("COPERNICUS/S2_HARMONIZED/...")
s2_clouds = ee.Image("COPERNICUS/S2_CLOUD_PROBABILITY/...")  # mirrored s2cloudless
mask = s2_clouds.select("probability").lt(40)
masked = s2.updateMask(mask)
```

### In MPC
The `sentinel-2-l2a` collection on MPC includes a `cloud-prob` asset based on s2cloudless. Use it directly:
```python
import pystac_client, planetary_computer
catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(collections=["sentinel-2-l2a"], bbox=[...], datetime="...")
items = list(search.items())
items[0].assets["cloud-prob"].href   # available as a GeoTIFF asset
```

## Parameters that matter

- **`threshold`** — probability above which a pixel is "cloud." Default 0.4 (lower = more conservative mask). Tune to your tolerance for false positives vs missed clouds.
- **`average_over`** — kernel size to smooth the probability map. 4 is a sensible default.
- **`dilation_size`** — how many pixels to grow the final mask. 2–4 catches edges and shadows-adjacent cloud halos.

## Combining with SCL

A pragmatic high-stakes mask:
```python
# sentinel-2 L2A
clear_scl = scl.isin([4, 5, 6, 7])
clear_s2cl = cloud_prob < 40
clear = clear_scl & clear_s2cl
```

This is conservative — both must agree. For higher recall (more pixels kept), use OR; for higher precision, use AND.

## Failure modes

- **Bright surfaces** — snow, salt, very white roofs trigger false cloud. Combine with SCL or a snow/water mask.
- **Smoke / haze** — sometimes scored as cloud; sometimes not. Visually inspect for fire-affected scenes.
- **No shadow detection** — s2cloudless detects clouds, not shadows. Pair with SCL's shadow class or dilate the cloud mask sun-azimuth-direction-aware to approximate shadows.

## Related entries

- [`README.md`](README.md) — overall guidance
- [`fmask.md`](fmask.md), [`omnicloudmask.md`](omnicloudmask.md) — alternatives
- [`../../01-data-sources/satellite-optical/sentinel-2.md`](../../01-data-sources/satellite-optical/sentinel-2.md)

## References

- [`sentinel2-cloud-detector` repository](https://github.com/sentinel-hub/sentinel2-cloud-detector)
- [Method blog post (Sentinel Hub)](https://medium.com/sentinel-hub/cloud-masks-at-your-service-6e5b2cb2ce8a)
- [MPC `cloud-prob` asset doc](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a)
