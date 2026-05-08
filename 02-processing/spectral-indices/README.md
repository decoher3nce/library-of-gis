# Spectral indices

Per-pixel arithmetic combinations of bands that highlight a specific surface property. The cheapest, most-used family of EO algorithms.

## Files

- [`reference-table.md`](reference-table.md) — comprehensive table of common indices
- [`awesome-spectral-indices.md`](awesome-spectral-indices.md) — pointer to the canonical community catalog and the `spyndex` Python wrapper

## The five indices that cover most cases

| Index | Formula | Range | Reads as |
|---|---|---|---|
| **NDVI** | `(NIR - Red) / (NIR + Red)` | [-1, 1] | Vegetation greenness |
| **EVI** | `2.5 * (NIR - Red) / (NIR + 6*Red - 7.5*Blue + 1)` | [-1, 1] | Vegetation, robust against atmospheric and saturation effects |
| **NDWI (McFeeters)** | `(Green - NIR) / (Green + NIR)` | [-1, 1] | Surface water (water > 0) |
| **NBR** | `(NIR - SWIR2) / (NIR + SWIR2)` | [-1, 1] | Burn severity (high pre-fire, low post-fire) |
| **NDBI** | `(SWIR1 - NIR) / (SWIR1 + NIR)` | [-1, 1] | Built-up extent |

## Sentinel-2 band mapping

| Index | Sentinel-2 expression |
|---|---|
| NDVI | `(B08 - B04) / (B08 + B04)` |
| EVI | `2.5 * (B08 - B04) / (B08 + 6*B04 - 7.5*B02 + 1)` |
| NDWI (McFeeters) | `(B03 - B08) / (B03 + B08)` |
| MNDWI (Xu) | `(B03 - B11) / (B03 + B11)` |
| NBR | `(B08 - B12) / (B08 + B12)` |
| NDBI | `(B11 - B08) / (B11 + B08)` |
| NDRE | `(B08 - B05) / (B08 + B05)` |
| SAVI | `1.5 * (B08 - B04) / (B08 + B04 + 0.5)` |
| NDSI | `(B03 - B11) / (B03 + B11)` |

## Landsat 8/9 band mapping

| Index | L8/L9 expression |
|---|---|
| NDVI | `(B5 - B4) / (B5 + B4)` |
| EVI | `2.5 * (B5 - B4) / (B5 + 6*B4 - 7.5*B2 + 1)` |
| NBR | `(B5 - B7) / (B5 + B7)` |
| NDWI (McFeeters) | `(B3 - B5) / (B3 + B5)` |
| MNDWI | `(B3 - B6) / (B3 + B6)` |
| NDBI | `(B6 - B5) / (B6 + B5)` |

## Practical notes

- **Always mask clouds first.** An NDVI computed over a cloud is nonsense.
- **Use surface reflectance (L2A / L2SP), not TOA**, unless you specifically want a TOA index.
- **Check the divide-by-zero case.** `NIR + Red = 0` over very dark pixels. Set those to nodata.
- **Many indices have multiple competing definitions** — NDWI alone has at least three. Specify which.
- **Don't mix sensor formulations.** A "Landsat NDVI" composite blended with a "Sentinel-2 NDVI" composite can have systematic offsets.

## When to use the next-gen indices

- **kNDVI** — better dynamic range than NDVI; less saturation.
- **NDRE** — uses red-edge; better for nutrient stress and dense canopies (Sentinel-2 only).
- **CAB** (Chlorophyll Absorption Band) — for chlorophyll content estimation.
- **CMI** (Crop Moisture Index) variants — agricultural drought.
- **NDFI** (Normalized Difference Fraction Index) — degradation in tropical forests.

See [`reference-table.md`](reference-table.md) for the full list.
