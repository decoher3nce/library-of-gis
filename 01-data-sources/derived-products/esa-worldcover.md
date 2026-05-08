# ESA WorldCover

> 10 m global land cover, 11 classes, derived from Sentinel-1 + Sentinel-2. Free, two epochs (2020, 2021).

## At a glance

| Field | Value |
|---|---|
| **Operator** | ESA / VITO et al. |
| **Cost** | Free |
| **License** | CC BY 4.0 |
| **Resolution** | 10 m |
| **Coverage** | Global |
| **Epochs** | 2020 (v1.0.0), 2021 (v2.0.0) |
| **Classes** | 11 (see below) |
| **Format** | COG, tiled 3°×3° |

## Classes

| Code | Class |
|---|---|
| 10 | Tree cover |
| 20 | Shrubland |
| 30 | Grassland |
| 40 | Cropland |
| 50 | Built-up |
| 60 | Bare / sparse vegetation |
| 70 | Snow and ice |
| 80 | Permanent water bodies |
| 90 | Herbaceous wetland |
| 95 | Mangroves |
| 100 | Moss and lichen |

## What it's good for

- Default global land-cover layer for masking, stratification, sampling.
- Setting up cropland masks before crop-stress analysis.
- Building exclusion masks (water, built-up) for non-urban analyses.
- Statistical aggregation of EO indices by land cover class.

## What it's not good for

- Sub-annual change (only two epochs).
- Class transitions — use [Dynamic World](dynamic-world.md) for time-resolved transitions.
- Discriminating crop *type* — generic "cropland" only. Use country-specific crop maps (e.g., USDA CDL) for that.

## How to access

### MPC
```python
import pystac_client, planetary_computer
catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(collections=["esa-worldcover"], bbox=[-100.5, 40.0, -100.4, 40.1])
items = list(search.items())
```

### Earth Engine
`ESA/WorldCover/v100` (2020) and `ESA/WorldCover/v200` (2021).

### Direct download
[esa-worldcover.org](https://esa-worldcover.org/) — tile-based GeoTIFF downloads.

## Gotchas

- **Class 50 (built-up) is conservative** — captures dense urban; misses dispersed rural settlements.
- **Wetlands and mangroves are under-mapped** in some regions due to detection thresholds.
- **Two timestamps only** — for change you need to combine with another product.

## Related entries

- [`dynamic-world.md`](dynamic-world.md) — time-resolved alternative
- [`esri-land-cover.md`](esri-land-cover.md) — annual alternative
- `02-processing/classification-and-segmentation/`

## References

- [ESA WorldCover home](https://esa-worldcover.org/)
- [Product user manual](https://esa-worldcover.org/en/data-access)
- [v2 paper (Zenodo DOI)](https://doi.org/10.5281/zenodo.7254221)
