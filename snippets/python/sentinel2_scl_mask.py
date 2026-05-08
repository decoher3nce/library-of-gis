"""
Sentinel-2 SCL → boolean clear-pixel mask.

Why:
    Sentinel-2 L2A ships with the Scene Classification Layer (SCL). Almost
    every workflow starts with "drop the cloud, shadow, and bad pixels."
    These are the canonical SCL keep / drop sets.

SCL codes:
    0  no data            (drop)
    1  saturated/defective (drop)
    2  dark area pixels    (keep)
    3  cloud shadow        (drop)
    4  vegetation          (keep)
    5  bare soil           (keep)
    6  water               (keep)
    7  unclassified        (keep — borderline; toggle if you're conservative)
    8  cloud medium prob   (drop)
    9  cloud high prob     (drop)
    10 thin cirrus         (drop)
    11 snow/ice            (keep — drop if you want only ice-free land)

Reference: ../../01-data-sources/satellite-optical/sentinel-2.md
"""
from __future__ import annotations
import numpy as np

KEEP_CLEAR = (4, 5, 6, 7)              # vegetation / bare / water / unclassified
KEEP_CLEAR_INCL_DARK = (2, 4, 5, 6, 7)  # also include dark-pixel class
KEEP_CLEAR_LAND_ONLY = (4, 5)           # vegetation + bare only
KEEP_CLEAR_NO_SNOW = (4, 5, 6, 7)       # exclude snow/ice (default already does)


def scl_clear_mask(scl: np.ndarray, keep: tuple[int, ...] = KEEP_CLEAR) -> np.ndarray:
    """Return a boolean array — True where SCL ∈ keep."""
    return np.isin(scl, keep)


# xarray version (avoids materializing if scl is dask-backed)
def scl_clear_mask_xr(scl, keep: tuple[int, ...] = KEEP_CLEAR):
    """xarray version — works for dask-backed DataArray.

    Usage:
        clear = scl_clear_mask_xr(stack.sel(band="SCL"))
        masked = stack.where(clear)
    """
    return scl.isin(list(keep))
