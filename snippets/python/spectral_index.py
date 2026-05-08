"""
Generic NDVI-style normalized-difference index helper.

Why:
    Hand-rolling `(a - b) / (a + b)` repeatedly produces typos and div-by-zero
    bugs at dark pixels. This is the safe one-liner with explicit nodata
    handling.

Usage:
    >>> ndvi = nd_index(nir, red)              # NDVI
    >>> ndwi = nd_index(green, nir)            # NDWI (McFeeters)
    >>> nbr  = nd_index(nir, swir2)            # NBR

For the full catalog (250+ indices) use spyndex:
    https://github.com/awesome-spectral-indices/spyndex

See ../../02-processing/spectral-indices/reference-table.md
"""
from __future__ import annotations
import numpy as np


def nd_index(a, b, eps: float = 1e-9):
    """Normalized difference (a - b) / (a + b), safe at dark pixels.

    Works on numpy arrays, xarray DataArrays (lazy via dask if so), and
    Earth Engine images via duck typing (the ufunc semantics will dispatch).

    Returns nan where the denominator is near zero.
    """
    denom = a + b
    # Build a safe denominator that never underflows; nan-out when too small
    safe = np.where(np.abs(denom) < eps, np.nan, denom)
    return (a - b) / safe
