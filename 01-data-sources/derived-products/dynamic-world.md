# Dynamic World

> Near-real-time 10 m global land cover, **probabilistic per pixel**, derived from Sentinel-2 by Google + WRI. Updated whenever a new S2 scene lands.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Google + World Resources Institute (WRI) |
| **Cost** | Free |
| **License** | CC BY 4.0 |
| **Resolution** | 10 m |
| **Coverage** | Global wherever Sentinel-2 acquires (cloud-free) |
| **Cadence** | Per S2 acquisition (~5 days) |
| **Classes** | 9 (see below) |
| **Output** | Per-class probability + most-likely class label |

## Classes

| Code | Class |
|---|---|
| 0 | Water |
| 1 | Trees |
| 2 | Grass |
| 3 | Flooded vegetation |
| 4 | Crops |
| 5 | Shrub and scrub |
| 6 | Built |
| 7 | Bare |
| 8 | Snow and ice |

## What it's good for

- **Time-resolved land cover change** at sub-annual cadence.
- Probabilistic outputs let you reason about ambiguity instead of forcing a hard label.
- Disaster response — built/bare/water transitions after events.
- Crop monitoring composites that respect class probability.

## What it's not good for

- Static authoritative land cover ledger — use [ESA WorldCover](esa-worldcover.md).
- Deep historical time series — DW only goes back to mid-2015 (Sentinel-2 launch).
- Class semantics that require WorldCover's 11-class taxonomy.

## How to access

### Earth Engine
```python
import ee
ee.Initialize(project="your-project")

dw = (ee.ImageCollection("GOOGLE/DYNAMICWORLD/V1")
      .filterBounds(ee.Geometry.Rectangle([-100.5, 40.0, -100.4, 40.1]))
      .filterDate("2024-06-01", "2024-08-31"))

# Per-pixel mode label across the period
mode = dw.select("label").mode()
```

### MPC mirror
Some Dynamic World epochs are mirrored to MPC; check the catalog.

## Gotchas

- **Probabilities are not calibrated.** Treat as ordinal confidence, not strict probabilities.
- **Cloudy pixels are not in DW.** A scene without S2 cloud-free coverage means a gap in your time series.
- **Class boundaries are fuzzy at edges** — at 10 m, mixed-pixel ambiguity is real.
- **Built ≠ permanent built.** Construction sites, dense temporary tents (refugee camps, festivals) may classify as built.

## Related entries

- [`esa-worldcover.md`](esa-worldcover.md) — static counterpart
- [`esri-land-cover.md`](esri-land-cover.md) — annual epochs
- `03-insights/disaster/flood-mapping.md`

## References

- [Dynamic World portal](https://dynamicworld.app/)
- [Paper: Brown et al. 2022, Scientific Data](https://doi.org/10.1038/s41597-022-01307-4)
- [Earth Engine collection](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_DYNAMICWORLD_V1)
