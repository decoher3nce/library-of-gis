# Awesome Spectral Indices + spyndex

> Community-maintained catalog of ~250 spectral indices with formulas, references, and a programmatic JSON registry. The `spyndex` Python wrapper computes any catalog index from a dict of bands.

## At a glance

| Field | Value |
|---|---|
| **Project** | Awesome Spectral Indices (community) |
| **License** | MIT (catalog) + MIT (`spyndex`) |
| **Index count** | ~250 (and growing) |
| **Sensors covered** | Sentinel-1/2, Landsat 4–9, MODIS, Planet, generic |
| **Languages** | Python (`spyndex`), R (`spectralindices`), JS (`@awesome-spectral-indices/spyndex`) |

## What it solves

Stop reimplementing index formulas with subtle errors. The catalog is the single source of truth, with the formula, the original paper, and the band roles. `spyndex` looks up the formula and applies it.

## Use it

```python
import spyndex
import numpy as np

# Read your bands as numpy arrays
nir = ...  # shape (H, W)
red = ...

ndvi = spyndex.computeIndex("NDVI", params={"N": nir, "R": red})
```

The standard band names in the catalog are short codes (`A` aerosol, `B` blue, `G` green, `R` red, `RE1`–`RE3` red-edge, `N` NIR, `S1` SWIR1, `S2` SWIR2, `T1` thermal-1, etc).

## Compute multiple indices at once

```python
indices = spyndex.computeIndex(
    ["NDVI", "EVI", "NBR", "MNDWI"],
    params={"N": nir, "R": red, "B": blue, "G": green, "S1": swir1, "S2": swir2},
)
```

## Search the catalog

```python
import spyndex

# All indices applicable to a sensor
print(spyndex.indices.NDVI.formula)        # "(N - R)/(N + R)"
print(spyndex.indices.NDVI.contributor)    # original paper / contributor
print(spyndex.indices.NDVI.application_domain)
```

## Use with xarray

```python
import xarray as xr
import spyndex

ds = xr.open_dataset("...")  # bands as separate variables
ndvi = spyndex.computeIndex("NDVI", params={"N": ds.B08, "R": ds.B04})
```

## Use with Earth Engine

```python
import ee
import eemont  # extends EE with spectral-indices integration
ee.Initialize()

s2 = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED").first()
indexed = s2.spectralIndices(["NDVI", "EVI", "NBR"])
```

(`eemont` is the EE-side wrapper for the same catalog.)

## Why this beats hand-rolling

- **No more typos** in `(NIR - RED) / (NIR + RED)` written 50 times.
- **Citation built in** — every index ships with the source reference.
- **Sensor-portable** — change the input bands; the formula stays correct.
- **Catalog evolves** — new indices and corrections land via PRs.

## Related entries

- [`reference-table.md`](reference-table.md) — quick-reference for the most common ones
- `02-processing/io-and-formats/rioxarray.md`

## References

- [Awesome Spectral Indices catalog](https://github.com/awesome-spectral-indices/awesome-spectral-indices)
- [`spyndex` (Python)](https://github.com/awesome-spectral-indices/spyndex)
- [`eemont` (Earth Engine extensions)](https://github.com/davemlz/eemont)
- [Browser explorer](https://awesome-ee-spectral-indices.readthedocs.io/)
