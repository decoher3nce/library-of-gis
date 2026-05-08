# Time series and composites

Turning a stack of acquisitions over time into one synthesized product, or analyzing the temporal signal directly.

## The two big patterns

### Composites — collapse time into one image
- **Median composite** — per-pixel median over a window. Robust against clouds.
- **Mean composite** — sensitive to outliers; usually worse than median.
- **Greenest pixel** — `argmax(NDVI)` per pixel. For peak-vegetation snapshots.
- **BAP (Best Available Pixel)** — score each observation by quality (cloud distance, sensor angle, day-of-year proximity), pick the best.

### Stacks — preserve time, model the signal
- **Annual / monthly stacks** — `T × H × W` arrays for change detection, classification with temporal features.
- **Phenology fits** — fit a curve (logistic, harmonic, double-logistic) to NDVI through the year; extract greenup, peak, brown-down dates.
- **Time series classification** — TempCNN, LSTM, transformer-based models on per-pixel sequences.

## Tools

| Tool | What |
|---|---|
| [`stackstac`](https://stackstac.readthedocs.io/) | STAC items → lazy `xarray.DataArray` |
| [`odc-stac`](https://odc-stac.readthedocs.io/) | Same, integrates with [Open Data Cube](../../05-platforms/opendatacube.md) |
| [Open Data Cube](../../05-platforms/opendatacube.md) | Full datacube system for time series at scale |
| [`stems`](https://github.com/ceholden/stems) | Spatio-temporal tools, BAP composites |
| [`sits`](https://e-sensing.github.io/sitsbook/) | R package for satellite time series classification |
| Earth Engine reducers | `ee.Reducer.median()`, `ee.Reducer.percentile()`, server-side compositing |
| [`xrft`](https://xrft.readthedocs.io/) | Spectral / temporal decomposition |

## Typical median composite (Python)

```python
import stackstac
import pystac_client, planetary_computer

catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=[-100.5, 40.0, -100.4, 40.1],
    datetime="2024-06-01/2024-08-31",
    query={"eo:cloud_cover": {"lt": 30}},
)
items = list(search.items())

stack = stackstac.stack(items, assets=["B04", "B08", "SCL"], resolution=10)

# Cloud mask via SCL
clear = stack.sel(band="SCL").isin([4, 5, 6])
masked = stack.where(clear)

# NDVI
red, nir = masked.sel(band="B04"), masked.sel(band="B08")
ndvi = ((nir - red) / (nir + red)).rename("ndvi")

# Median over time
ndvi_med = ndvi.median(dim="time")
```

## Earth Engine median composite

```python
import ee
ee.Initialize()
s2 = (ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
      .filterBounds(ee.Geometry.Rectangle([-100.5, 40.0, -100.4, 40.1]))
      .filterDate("2024-06-01", "2024-08-31")
      .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 30)))

ndvi = s2.map(lambda img: img.normalizedDifference(["B8", "B4"])).median()
```

## Pitfalls

- **Cloud masking is upstream of compositing.** Median over cloudy pixels is junk.
- **Median rejects outliers, including legitimate change.** For *change* detection, use full stacks, not composites.
- **Sensor mixing** in composites (S2 + L8/L9) needs harmonized inputs. Use [HLS](../../01-data-sources/satellite-optical/hls.md).
- **Memory.** Lazy backends (dask via stackstac/rioxarray) make this tractable; eager loads OOM fast.

## See also

- [`../change-detection/README.md`](../change-detection/README.md) — when you want to *find* the change
- [`../../05-platforms/opendatacube.md`](../../05-platforms/opendatacube.md)
- [`../../01-data-sources/satellite-optical/hls.md`](../../01-data-sources/satellite-optical/hls.md)
