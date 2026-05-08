# Google Earth Engine (GEE)

> Continental-scale geospatial analysis without downloading a byte. The "reduce continents to a number" platform.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Google |
| **Cost** | Free for non-commercial / research; paid for commercial use |
| **Terms** | Per-collection terms surfaced in EE; commercial use needs Earth Engine commercial license |
| **Auth** | Google account + EE access (instant approval for non-commercial) |
| **Compute model** | Server-side — your code describes the computation; Google runs it on their cluster |
| **Catalog** | Most of the planet — Sentinel, Landsat, MODIS, climate, derived products, basemaps |
| **APIs** | JavaScript (Code Editor) and Python (`earthengine-api`, `geemap`) |

## What it's good for

- Aggregations over very large AOIs and long time series — *don't pull the data, push the function*.
- One-off composites, indices, masks across continents.
- Visual exploration in the Code Editor before committing to a pipeline.
- Teaching and prototyping.

## What it's not good for

- Workloads that need raw pixels back (egress is throttled and discouraged).
- Iterative low-latency pipelines (the EE expression evaluator has a few-second startup tax).
- Production with strict data-residency requirements.
- Algorithms that need libraries beyond EE's built-in set (you can use `ee.Algorithms` and reducers, but not arbitrary Python).

## How to access

```python
import ee
ee.Initialize(project="your-gee-project")

# Sentinel-2 surface reflectance
s2 = (ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
      .filterBounds(ee.Geometry.Rectangle([-100.5, 40.0, -100.4, 40.1]))
      .filterDate("2024-06-01", "2024-08-31")
      .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 30)))

# NDVI median composite
def ndvi(img):
    return img.normalizedDifference(["B8", "B4"]).rename("ndvi")

ndvi_median = s2.map(ndvi).median()

# Reduce to a scalar over the AOI
mean_ndvi = ndvi_median.reduceRegion(
    reducer=ee.Reducer.mean(),
    geometry=ee.Geometry.Rectangle([-100.5, 40.0, -100.4, 40.1]),
    scale=10,
).get("ndvi").getInfo()

print(f"Mean NDVI: {mean_ndvi:.3f}")
```

For interactive notebooks: [`geemap`](https://geemap.org) wraps EE with leaflet and many helpers.

## Useful collections (selection)

| Collection ID | What it is |
|---|---|
| `COPERNICUS/S2_SR_HARMONIZED` | Sentinel-2 surface reflectance harmonized |
| `COPERNICUS/S1_GRD` | Sentinel-1 GRD |
| `LANDSAT/LC09/C02/T1_L2` | Landsat-9 Coll 2 L2 |
| `MODIS/061/MOD13Q1` | MODIS NDVI 16-day 250 m |
| `USGS/SRTMGL1_003` | SRTM 30 m |
| `COPERNICUS/DEM/GLO30` | Copernicus DEM 30 m global |
| `ESA/WorldCover/v200` | ESA WorldCover 10 m |
| `GOOGLE/DYNAMICWORLD/V1` | Dynamic World near-real-time land cover |
| `JRC/GSW1_4/GlobalSurfaceWater` | JRC global surface water |
| `MODIS/006/MOD11A1` | MODIS land surface temperature daily |

Full catalog: [developers.google.com/earth-engine/datasets](https://developers.google.com/earth-engine/datasets).

## Gotchas

- **Commercial use requires a paid license.** Free tier is for non-commercial. Don't ship a product on a non-commercial account.
- **Server-side ≠ Python-side.** `ee.Number(5).getInfo()` is a roundtrip. Avoid `getInfo()` in loops.
- **Memory limits per `getInfo` / `Export`.** Big results need `Export.image.toDrive` or `toAsset` not `getInfo`.
- **Each `Export` is a job that may take minutes.** Use sparingly.
- **EE has its own coordinate handling.** `crs` and `scale` arguments matter on every `reduceRegion`.

## Related entries

- [`microsoft-planetary-computer.md`](microsoft-planetary-computer.md) — alternative for client-side processing
- [`stac.md`](stac.md)
- `05-platforms/google-earth-engine.md` (deeper — when GEE is the *platform*, not just the catalog)

## References

- [Earth Engine home](https://earthengine.google.com/)
- [Data catalog](https://developers.google.com/earth-engine/datasets)
- [Python API](https://developers.google.com/earth-engine/guides/python_install)
- [`geemap`](https://geemap.org)
- [Commercial pricing](https://earthengine.google.com/commercial/)
