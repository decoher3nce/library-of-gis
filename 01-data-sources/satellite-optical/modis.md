# MODIS (Terra + Aqua)

> 250–1000 m, **daily**, 36 bands, 2000–present. The default when cadence and continental scale matter more than spatial resolution.

## At a glance

| Field | Value |
|---|---|
| **Operator** | NASA |
| **Cost** | Free |
| **License** | Public domain |
| **Coverage** | Global, daily |
| **Spatial resolution** | 250 m (B1–2), 500 m (B3–7), 1000 m (B8–36) |
| **Temporal resolution** | Daily (Terra ~10:30 local, Aqua ~13:30 local) |
| **Spectral resolution** | 36 bands, 0.4–14.4 µm including thermal |
| **Latency** | Near real-time (~3 h) for LANCE; ~6 days for science-quality |
| **Archive depth** | 2000 (Terra) / 2002 (Aqua) – present (planned end-of-life ~2026) |
| **Successor** | VIIRS on JPSS satellites |

## What it's good for

- Continental phenology (NDVI/EVI 16-day composites, MOD13 series).
- Land surface temperature time series (MOD11).
- Snow cover (MOD10), albedo (MCD43), evapotranspiration (MOD16).
- Active fire detection and burned area (MOD14, MCD64).
- Quick-look situational awareness with daily cadence.
- Fusion as a coarse-resolution prior for downscaling/disaggregation.

## What it's not good for

- Anything sub-kilometer requiring crisp boundaries — use Sentinel-2 / Landsat.
- Studies starting after ~2026 — switch to VIIRS for continuity.

## How to access

### NASA Earthdata via `earthaccess`
```python
import earthaccess
earthaccess.login()
results = earthaccess.search_data(
    short_name="MOD13Q1",          # NDVI/EVI 16-day 250 m
    version="061",
    bounding_box=(-100.5, 40.0, -100.4, 40.1),
    temporal=("2024-06-01", "2024-08-31"),
)
files = earthaccess.download(results, "./cache")
```

### AppEEARS (point/area extraction, no code)
[appeears.earthdatacloud.nasa.gov](https://appeears.earthdatacloud.nasa.gov/) — submit AOI + dates, receive CSV/NetCDF.

### Earth Engine
`MODIS/061/MOD13Q1`, `MODIS/061/MOD11A1`, `MODIS/006/MCD43A4`, etc.

### MPC
Some collections mirrored — `modis-09Q1-061`, `modis-13Q1-061`, etc.

## Useful product short names

| Short name | What it is |
|---|---|
| `MOD09GQ` / `MYD09GQ` | Surface reflectance daily 250 m (B1–2) |
| `MOD09GA` / `MYD09GA` | Surface reflectance daily 500 m (B1–7) |
| `MOD13Q1` | NDVI/EVI 16-day 250 m |
| `MOD11A1` | LST daily 1 km |
| `MOD11A2` | LST 8-day 1 km |
| `MCD43A4` | Nadir BRDF-Adjusted Reflectance daily 500 m |
| `MOD10A1` | Snow cover daily 500 m |
| `MOD14A1` | Active fires daily 1 km |
| `MCD64A1` | Burned area monthly 500 m |
| `MOD16A2` | Evapotranspiration 8-day 500 m |
| `MOD15A2H` | LAI/FPAR 8-day 500 m |

(`MOD*` = Terra, `MYD*` = Aqua, `MCD*` = combined.)

## Gotchas

- **Sinusoidal projection** for most products — reproject to your CRS.
- **HDF format**, not COG. Use `xarray` with `engine="rasterio"` (with the right driver) or `pyhdf`.
- **Tile naming `h<col>v<row>`** — global tile grid; AOI may need 1–4 tiles.
- **End-of-life looming.** Plan VIIRS migration for new pipelines.

## Related entries

- [`sentinel-2.md`](sentinel-2.md), [`landsat-8-9.md`](landsat-8-9.md)
- [`../satellite-other/viirs-nightlights.md`](../satellite-other/viirs-nightlights.md) — VIIRS in this library is anchored on nightlights, but VIIRS surface products are the MODIS successors.
- [`../catalogs/nasa-earthdata.md`](../catalogs/nasa-earthdata.md)

## References

- [MODIS at NASA](https://modis.gsfc.nasa.gov/)
- [LP DAAC MODIS overview](https://lpdaac.usgs.gov/data/get-started-data/collection-overview/missions/modis-overview/)
- [Product list with quick descriptions](https://lpdaac.usgs.gov/product_search/?collections=Combined+MODIS)
