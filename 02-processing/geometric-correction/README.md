# Geometric correction

Putting pixels in the right place on the ground. Includes orthorectification, coregistration, mosaicking, and pansharpening.

## When you need this

- **Mountainous terrain** — apparent displacement caused by oblique sensor view × elevation. Orthorectification removes it using a DEM.
- **Time series at high spatial accuracy** — small misregistration between scenes biases per-pixel change detection. Coregister.
- **Adjacent scenes / strips** — mosaic with feathering / radiometric balancing.
- **High-resolution color** — if you have a panchromatic + multispectral pair (Landsat, WorldView, Pléiades), pansharpen to get color at the pan resolution.

## When you can skip this

- Most modern L2 products (Sentinel-2 L2A, Landsat C2 L2, MPC `sentinel-1-rtc`) ship terrain-corrected and well-coregistered. Just use them.

## Tools

### Orthorectification

| Tool | Notes |
|---|---|
| ESA SNAP | Sentinel orthorectification, plus DEM utilities |
| GDAL `gdalwarp -rpc` | RPC-based orthorectification with optional DEM (`-rpc_dem`) |
| OTB (Orfeo ToolBox) | Open-source toolbox with orthorectification chain |
| ASF MapReady | SAR-specific |

### Coregistration

| Tool | Notes |
|---|---|
| [AROSICS](https://github.com/GFZ/arosics) | Automated and Robust Open-Source Image Co-registration. Pixel-level offset correction. |
| OpenCV `findTransformECC` / `phaseCorrelate` | Generic image registration primitives |
| ImgReg in QGIS / GRASS | GUI options |
| SNAP coregistration node | Sentinel-1/2 |

### Mosaicking

| Tool | Notes |
|---|---|
| GDAL `gdalbuildvrt` + `gdal_translate` | Trivial mosaic |
| `gdalwarp -multi -overwrite -srcnodata 0 -dstnodata 0 in1.tif in2.tif out.tif` | With reprojection |
| Earth Engine `ee.ImageCollection.mosaic()` / `.mean()` / `.median()` | Server-side |
| `rio mosaic` (Mapbox rasterio CLI) | Python-friendly |

### Pansharpening

| Tool | Notes |
|---|---|
| GDAL `gdal_pansharpen.py` | Brovey, weighted Brovey |
| OTB `otbcli_Pansharpening` | More algorithms (Bayesian, RCS) |
| Custom IHS / PCA / wavelet implementations | scikit-image + numpy |

## Coregistration workflow with AROSICS

```python
from arosics import COREG

cr = COREG(
    im_ref="reference.tif",
    im_tgt="target.tif",
    path_out="target_coreg.tif",
    fmt_out="GTiff",
    ws=(256, 256),         # window size
    max_shift=10,          # pixels
)
cr.calculate_spatial_shifts()
cr.correct_shifts()
print(cr.coreg_info)
```

## See also

- [`../../01-data-sources/elevation-and-lidar/copernicus-dem.md`](../../01-data-sources/elevation-and-lidar/copernicus-dem.md) — DEM input for orthorectification
- [`../../01-data-sources/satellite-sar/sentinel-1.md`](../../01-data-sources/satellite-sar/sentinel-1.md)
