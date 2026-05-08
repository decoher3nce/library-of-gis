# Spectral indices — reference table

A working reference of indices with their formulas, range, and primary use. Not exhaustive — use [`spyndex`](https://github.com/awesome-spectral-indices/spyndex) and the [Awesome Spectral Indices catalog](https://github.com/awesome-spectral-indices/awesome-spectral-indices) for the full ~250 indices.

> Notation:
> - `R` = Red (~660 nm), `G` = Green (~560 nm), `B` = Blue (~490 nm)
> - `RE1`, `RE2`, `RE3` = red-edge bands (705 / 740 / 783 nm — Sentinel-2 only for satellite)
> - `NIR` = Near-infrared (~840 nm)
> - `SWIR1` (~1610 nm), `SWIR2` (~2200 nm)
> - All formulas assume surface reflectance in [0, 1]

## Vegetation

| Index | Formula | Notes |
|---|---|---|
| NDVI | `(NIR - R) / (NIR + R)` | Standard vegetation index. Saturates at high biomass. |
| EVI | `2.5 * (NIR - R) / (NIR + 6R - 7.5B + 1)` | More robust than NDVI; reduces atmospheric and canopy-saturation effects. |
| EVI2 | `2.5 * (NIR - R) / (NIR + 2.4R + 1)` | EVI without the blue band — works on sensors lacking blue. |
| SAVI | `1.5 * (NIR - R) / (NIR + R + 0.5)` | Soil-adjusted; better in sparse vegetation. |
| MSAVI | `(2*NIR + 1 - sqrt((2*NIR + 1)^2 - 8*(NIR - R))) / 2` | Modified SAVI — self-adjusting soil factor. |
| NDRE | `(NIR - RE1) / (NIR + RE1)` | Red-edge NDVI — sensitive to nitrogen / nutrient status. |
| GNDVI | `(NIR - G) / (NIR + G)` | Green NDVI — sensitive to chlorophyll variation. |
| LAI (proxy) | derived from NDVI/EVI via empirical or RT models | Use [`prosail`](https://github.com/jgomezdans/prosail) for inversion. |
| kNDVI | `tanh(NDVI^2)` | Kernel NDVI — improved dynamic range, no saturation. |

## Water

| Index | Formula | Notes |
|---|---|---|
| NDWI (McFeeters 1996) | `(G - NIR) / (G + NIR)` | Surface water; water > 0. |
| NDWI (Gao 1996) | `(NIR - SWIR1) / (NIR + SWIR1)` | Vegetation *liquid water content* (different concept). |
| MNDWI (Xu 2006) | `(G - SWIR1) / (G + SWIR1)` | Modified NDWI — better in built-up areas. |
| AWEI_sh | `B + 2.5G - 1.5(NIR + SWIR1) - 0.25 SWIR2` | Automated water extraction with shadow rejection. |
| WI2015 | `1.7204 + 171G + 3R - 70 NIR - 45 SWIR1 - 71 SWIR2` | Multi-band combination, Worden 2015. |

## Burn / fire

| Index | Formula | Notes |
|---|---|---|
| NBR | `(NIR - SWIR2) / (NIR + SWIR2)` | High pre-fire, low post-fire. |
| NBR2 | `(SWIR1 - SWIR2) / (SWIR1 + SWIR2)` | Alternative, sensitive to char. |
| dNBR | `NBR_pre - NBR_post` | Burn severity. >0.66 = high severity (per USGS scaling). |
| RdNBR | `dNBR / sqrt(abs(NBR_pre))` | Relativized; reduces vegetation-density bias. |
| BAI | `1 / ((0.1 - R)^2 + (0.06 - NIR)^2)` | Burn Area Index — high over burned areas. |

## Built-up / urban

| Index | Formula | Notes |
|---|---|---|
| NDBI | `(SWIR1 - NIR) / (SWIR1 + NIR)` | Normalized Difference Built-up Index. |
| BU (Built-up index) | `NDBI - NDVI` | Subtract vegetation to isolate built-up. |
| IBI | `2*SWIR1/(SWIR1+NIR) - (NIR/(NIR+R) + G/(G+SWIR1))` / `2*SWIR1/(SWIR1+NIR) + (NIR/(NIR+R) + G/(G+SWIR1))` | Index-Based Built-up Index. |

## Soil

| Index | Formula | Notes |
|---|---|---|
| BSI (Bare Soil Index) | `((SWIR1 + R) - (NIR + B)) / ((SWIR1 + R) + (NIR + B))` | Bare soil exposure. |
| SI (Salinity Index) | `sqrt(B * R)` or many variants | Salinity in arid regions. |

## Snow / ice

| Index | Formula | Notes |
|---|---|---|
| NDSI | `(G - SWIR1) / (G + SWIR1)` | Snow > ~0.4 in MODIS/Landsat conventions. |
| NDII | `(NIR - SWIR1) / (NIR + SWIR1)` | Sometimes used for ice / liquid water. |

## Atmosphere / aerosol

| Index | Formula | Notes |
|---|---|---|
| ARVI | `(NIR - 2*R + B) / (NIR + 2*R - B)` | Atmospherically Resistant Vegetation Index. |

## Forest degradation / structure

| Index | Notes |
|---|---|
| NDFI (Normalized Difference Fraction Index) | Combination of soil/GV/NPV fractions from spectral mixture analysis — highlights selective logging in tropics. |
| EVI temporal anomaly | Year-over-year EVI change against phenology baseline. |

## How to use indices in code

### Earth Engine
```python
img.expression(
    "(NIR - RED) / (NIR + RED)",
    {"NIR": img.select("B8"), "RED": img.select("B4")},
).rename("NDVI")
```

### NumPy / xarray
```python
ndvi = (nir - red) / (nir + red)
```

### `spyndex` (computes any catalog index from a band dict)
```python
import spyndex
ndvi = spyndex.computeIndex("NDVI", params={"N": nir, "R": red})
```

## Caveats and pitfalls

- **Index saturation.** NDVI saturates above ~0.8 in dense vegetation; EVI / kNDVI handle this better.
- **Bare-soil background.** SAVI / MSAVI mitigate when vegetation is sparse.
- **Atmospheric residuals.** Use atmospherically corrected (L2A / L2SP) inputs whenever possible.
- **Sensor differences.** "NDVI from L8" ≠ "NDVI from S2" — band positions differ. Use [HLS](../../01-data-sources/satellite-optical/hls.md) for harmonized cross-sensor work.
- **Water near vegetation.** Mixed pixels can confuse NDWI. Combine with land-cover masks.

## Catalog

The community-maintained [Awesome Spectral Indices](https://github.com/awesome-spectral-indices/awesome-spectral-indices) catalog covers ~250 indices with formulas, source papers, and a JSON registry that drives `spyndex` programmatically. **For anything beyond the table above, go there first.**
