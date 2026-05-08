# Landsat 8 / 9 (OLI + TIRS)

> The other free optical workhorse: 30 m, 8-day combined revisit, **including thermal**, and continuous with the Landsat archive back to 1972. The default when you need either thermal or a long time series.

## At a glance

| Field | Value |
|---|---|
| **Operator** | NASA + USGS |
| **Cost** | Free |
| **License** | Public domain (U.S. government work) |
| **Required citation** | "Landsat data courtesy of the U.S. Geological Survey" |
| **Coverage** | Global land |
| **Spatial resolution** | 30 m (multispectral), 15 m (panchromatic), 100 m thermal (resampled to 30 m in products) |
| **Temporal resolution** | 16 days per satellite; **8 days combined** L8 + L9 |
| **Spectral resolution** | 11 bands incl. 2 thermal |
| **Latency** | ~12 h for Tier 1 |
| **Archive depth** | L8: 2013–present. L9: 2021–present. (Heritage Landsat 1–7 back to 1972 in same Collection 2 framework.) |
| **Scene size** | ~185 km × 180 km path/row, ~1 GB per L2 scene |

## What it's good for

- **Thermal sensing** — surface temperature, urban heat islands, fire detection, irrigation efficiency.
- Long time series (1972–present, harmonized in Collection 2).
- Larger AOIs where 30 m is enough — single Landsat scene covers more area than a S2 tile.
- Pansharpening: L8/L9 has a 15 m panchromatic band.

## What it's not good for

- Field-scale agriculture where 10 m matters — use [Sentinel-2](sentinel-2.md).
- Sub-weekly cadence over a single AOI — combine with S2 via [HLS](hls.md).
- Coastal / chlorophyll work where Sentinel-2's 60 m coastal band or Sentinel-3 OLCI is better.

## How to access

### Microsoft Planetary Computer
```python
import pystac_client, planetary_computer
catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(
    collections=["landsat-c2-l2"],
    bbox=[-100.5, 40.0, -100.4, 40.1],
    datetime="2024-07-01/2024-07-31",
    query={"eo:cloud_cover": {"lt": 20},
           "platform": {"in": ["landsat-8", "landsat-9"]}},
)
items = list(search.items())
print(items[0].assets.keys())  # red, green, blue, nir08, swir16, swir22, lwir11, lwir12, qa_pixel...
```

### USGS landsatlook STAC
`https://landsatlook.usgs.gov/stac-server` — authoritative, same Collection 2 products.

### Earth Engine
`LANDSAT/LC08/C02/T1_L2`, `LANDSAT/LC09/C02/T1_L2`, plus the ARD collections.

## Bands cheat sheet

| Band | Wavelength (µm) | Resolution | Asset name (MPC) |
|---|---|---|---|
| 1 | 0.43–0.45 (coastal/aerosol) | 30 m | `coastal` |
| 2 | 0.45–0.51 (blue) | 30 m | `blue` |
| 3 | 0.53–0.59 (green) | 30 m | `green` |
| 4 | 0.64–0.67 (red) | 30 m | `red` |
| 5 | 0.85–0.88 (NIR) | 30 m | `nir08` |
| 6 | 1.57–1.65 (SWIR-1) | 30 m | `swir16` |
| 7 | 2.11–2.29 (SWIR-2) | 30 m | `swir22` |
| 8 | 0.50–0.68 (panchromatic) | **15 m** | `pan` (L1 only) |
| 9 | 1.36–1.38 (cirrus) | 30 m | `cirrus` (L1 only) |
| 10 | 10.6–11.19 (TIRS-1) | 100 m → 30 m | `lwir11` |
| 11 | 11.5–12.51 (TIRS-2) | 100 m → 30 m | `lwir12` |

Plus QA bands: `qa_pixel`, `qa_radsat`, `qa_aerosol`.

## Collection / Tier / Level

- **Collection 2** is current. (Collection 1 retired.)
- **Tier 1** = best geometric/radiometric quality, suitable for time series. **Tier 2** = lower quality. Filter on `landsat:collection_category = "T1"`.
- **Level 1 (L1TP)** = top-of-atmosphere reflectance + thermal radiance.
- **Level 2 (L2SP)** = surface reflectance + surface temperature. **Default for analysis.**

## QA pixel mask (qa_pixel)

Each pixel is a 16-bit packed bitmask. Common bits:

| Bit | Meaning |
|---|---|
| 0 | Fill |
| 1 | Dilated cloud |
| 2 | Cirrus |
| 3 | Cloud |
| 4 | Cloud shadow |
| 5 | Snow |
| 6 | Clear |
| 7 | Water |

Use `(qa_pixel & 0b00111110) == 0` to keep only clear pixels (fill OK).

## Surface temperature (Level 2)

L2 products include `lwir11` resampled to 30 m and a **surface temperature (`lst`) band in Kelvin × 0.00341802 + 149.0** (apply scale + offset). For brightness temperature, use the L1 thermal radiance with sensor calibration.

## Gotchas

- **Path/row vs AOI overlap.** Landsat scenes overlap at higher latitudes — same AOI, two acquisitions in the same orbit cycle.
- **Apply scale and offset.** Surface reflectance: `SR * 2.75e-5 - 0.2`. LST: `LST * 0.00341802 + 149.0` (Kelvin).
- **Thermal at 100 m native** — the 30 m thermal product is upsampled. Don't claim 30 m thermal in your science.
- **Landsat 7 SLC-off.** Landsat-7 (in the same Collection 2) has missing scan-line strips after May 2003. Filter it out unless gap-fill is OK.

## Related entries

- [`sentinel-2.md`](sentinel-2.md) — pair for finer resolution
- [`hls.md`](hls.md) — harmonized L8/L9 + S2
- [`../satellite-thermal/landsat-thermal.md`](../satellite-thermal/landsat-thermal.md) — focused thermal entry
- [`../catalogs/usgs-earth-explorer.md`](../catalogs/usgs-earth-explorer.md)

## References

- [USGS Landsat Missions](https://www.usgs.gov/landsat-missions)
- [Landsat Collection 2 Product Guide](https://www.usgs.gov/landsat-missions/landsat-collection-2)
- [MPC Landsat Collection 2](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2)
- [Landsat thermal handbook](https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature)
