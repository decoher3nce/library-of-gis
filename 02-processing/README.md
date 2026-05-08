# 02 — Processing

The transformations between *raw data* and *analysis-ready data*. Roughly in workflow order:

```
[Raw data]
   ↓ io-and-formats         load and reproject the bytes
   ↓ projections-and-crs    decide and convert the CRS
   ↓ geometric-correction   ortho, coregister, mosaic, pansharpen
   ↓ radiometric-and-atm.   TOA → BOA, surface reflectance
   ↓ cloud-and-shadow       mask out non-surface pixels
   ↓ spectral-indices       NDVI, NDWI, NBR, etc.
   ↓ time-series-and-comp.  composites, gap-fill, annual stacks
   ↓ change-detection       LandTrendr, CCDC, BFAST, threshold
   ↓ classification-and-seg ML / RF / U-Net / SAM-based
[Analysis-ready data → 03-insights]
```

SAR has its own preprocessing chain in [`sar-processing/`](sar-processing/) (calibration, multilooking, terrain correction, speckle filtering).

Lidar and elevation processing live in [`lidar-and-point-clouds/`](lidar-and-point-clouds/) and [`elevation-and-terrain/`](elevation-and-terrain/).

## Subdirectories

- [`io-and-formats/`](io-and-formats/) — GDAL, rasterio, fiona, COG, Zarr, GeoParquet
- [`projections-and-crs/`](projections-and-crs/) — PROJ, pyproj, CRS choice
- [`geometry/`](geometry/) — GEOS, Shapely, JTS, CGAL
- [`geometric-correction/`](geometric-correction/) — Ortho, coregistration, pansharpening, mosaicking
- [`radiometric-and-atmospheric/`](radiometric-and-atmospheric/) — Sen2Cor, ACOLITE, Py6S, SIAC
- [`cloud-and-shadow-masking/`](cloud-and-shadow-masking/) — Fmask, s2cloudless, ukis-csmask, OmniCloudMask
- [`spectral-indices/`](spectral-indices/) — Reference table + library wrappers
- [`time-series-and-composites/`](time-series-and-composites/) — BAP, median composites, ODC, stems
- [`change-detection/`](change-detection/) — LandTrendr, CCDC, BFAST, PyCCD
- [`sar-processing/`](sar-processing/) — SNAP, pyroSAR, OpenSarToolkit, ISCE2
- [`classification-and-segmentation/`](classification-and-segmentation/) — RF, TorchGeo, segment-geospatial, Raster Vision
- [`lidar-and-point-clouds/`](lidar-and-point-clouds/) — PDAL, lidR, pyGEDI
- [`elevation-and-terrain/`](elevation-and-terrain/) — Slope, hydrology, viewshed

## Bias of this section

Heavily weighted to **Python** because that's where the small-customer-friendly tools live. C++ and Java tools (GEOS, JTS, CGAL) are referenced but used through their bindings in most workflows.

## When to push processing back to the platform

If you're doing continental-scale aggregation, run the processing inside [Google Earth Engine](../05-platforms/google-earth-engine.md) or [Microsoft Planetary Computer](../05-platforms/microsoft-planetary-computer.md) instead of pulling rasters down. The right answer is "push the function to the data," not "pull the data to the function."
