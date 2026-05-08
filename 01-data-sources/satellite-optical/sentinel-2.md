# Sentinel-2 (MSI)

> The default free optical workhorse: 10 m, 5-day revisit, 13 bands, global, 2015–present. If you can answer your question with Sentinel-2, do.

## At a glance

| Field | Value |
|---|---|
| **Operator** | ESA / EU Copernicus |
| **Cost** | Free (open) |
| **License** | Copernicus open data — full and unrestricted |
| **Required citation** | "Contains modified Copernicus Sentinel data [year]" |
| **Coverage** | Global land + coastal, ±84° latitude |
| **Spatial resolution** | 10 m (B02–04, B08), 20 m (B05–07, B8A, B11, B12), 60 m (B01, B09, B10) |
| **Temporal resolution** | ~5 days (S2A + S2B combined); ~3 days at higher latitudes |
| **Spectral resolution** | 13 bands, 443–2202 nm (VNIR + SWIR) |
| **Latency** | ~24 h for L1C; ~48–72 h for L2A |
| **Archive depth** | 2015 (S2A) / 2017 (S2B) – present; S2C launched 2024 |
| **Scene size** | 100 km × 100 km MGRS tiles, ~700 MB per L2A tile |

## What it's good for

- Field-scale agriculture (NDVI, crop type, stress).
- Urban analytics (built-up extent, change).
- Inland water and shallow coastal (NDWI, chlorophyll proxies).
- Land cover change at 10 m.
- Default input for cloud-free composites and time series.

## What it's not good for

- Sub-10 m features (use commercial PlanetScope or Maxar).
- Cloud-persistent regions in single passes (composite over time, or pair with [Sentinel-1](../satellite-sar/sentinel-1.md)).
- Thermal sensing (no thermal bands — use [Landsat](landsat-8-9.md)).

## How to access

### Microsoft Planetary Computer (recommended for Python)
```python
import pystac_client, planetary_computer

catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=[-100.5, 40.0, -100.4, 40.1],
    datetime="2024-07-01/2024-07-31",
    query={"eo:cloud_cover": {"lt": 20}},
)
items = list(search.items())
print(items[0].assets["B04"].href)
```

### Earth Engine
Collection `COPERNICUS/S2_SR_HARMONIZED` (L2A) or `COPERNICUS/S2_HARMONIZED` (L1C).

### Copernicus Data Space
Authoritative source — see [`../catalogs/copernicus-data-space.md`](../catalogs/copernicus-data-space.md).

## Bands cheat sheet

| Band | Wavelength (nm) | Resolution | Common use |
|---|---|---|---|
| B01 | 443 | 60 m | Coastal aerosol |
| B02 | 490 | 10 m | Blue |
| B03 | 560 | 10 m | Green (NDWI) |
| B04 | 665 | 10 m | Red (NDVI) |
| B05 | 705 | 20 m | Red-edge 1 (NDRE) |
| B06 | 740 | 20 m | Red-edge 2 |
| B07 | 783 | 20 m | Red-edge 3 |
| B08 | 842 | 10 m | NIR (NDVI) |
| B8A | 865 | 20 m | Narrow NIR |
| B09 | 945 | 60 m | Water vapor |
| B10 | 1375 | 60 m | Cirrus (L1C only) |
| B11 | 1610 | 20 m | SWIR-1 (NBR, NDSI) |
| B12 | 2190 | 20 m | SWIR-2 (NBR) |

L2A products **drop B10** (cirrus) — use the `SCL` (Scene Classification Layer) for masking instead.

## Levels

- **L1C** — Top-of-atmosphere reflectance, geometrically corrected, projected to MGRS tile.
- **L2A** — Surface reflectance after Sen2Cor atmospheric correction, plus `SCL` and quality bands. **Default for analysis.**

## SCL (Scene Classification Layer) values

| Value | Class |
|---|---|
| 0 | No data |
| 1 | Saturated / defective |
| 2 | Dark area pixels |
| 3 | Cloud shadows |
| 4 | Vegetation |
| 5 | Bare soils |
| 6 | Water |
| 7 | Unclassified |
| 8 | Cloud medium probability |
| 9 | Cloud high probability |
| 10 | Thin cirrus |
| 11 | Snow / ice |

Common mask: keep `SCL ∈ {4, 5, 6}`; drop `{3, 8, 9, 10, 11}`.

## Gotchas

- **Tile boundaries.** S2 is tiled in MGRS — AOIs near a boundary often need 2+ tiles per acquisition. Stitch with `stackstac` or `odc-stac`.
- **Sen2Cor SCL is permissive on thin clouds.** For high-stakes masking, also run [s2cloudless](../../02-processing/cloud-and-shadow-masking/s2cloudless.md) and union the masks.
- **L2A surface reflectance is scaled.** Divide by 10000 to get reflectance in [0, 1].
- **Acquisition date in filename ≠ centroid date** if the tile straddles a swath boundary.
- **Harmonized vs raw collection** — L2A products before 2022-01-25 had a "baseline shift" issue. The "harmonized" collections (`*_HARMONIZED` on EE, default on MPC) correct for it.

## Related entries

- [`landsat-8-9.md`](landsat-8-9.md) — pair for fused time series via [HLS](hls.md)
- [`../satellite-sar/sentinel-1.md`](../satellite-sar/sentinel-1.md) — pair for cloud-free coverage
- [`../catalogs/microsoft-planetary-computer.md`](../catalogs/microsoft-planetary-computer.md)
- `02-processing/cloud-and-shadow-masking/s2cloudless.md`
- `02-processing/spectral-indices/`

## References

- [Sentinel-2 mission home (ESA)](https://sentinel.esa.int/web/sentinel/missions/sentinel-2)
- [Sentinel-2 User Handbook](https://sentinels.copernicus.eu/web/sentinel/user-guides/sentinel-2-msi)
- [MPC Sentinel-2 collection](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a)
- [Sen2Cor documentation](https://step.esa.int/main/snap-supported-plugins/sen2cor/)
