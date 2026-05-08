# Elevation and terrain

Derived products from DEMs: slope, aspect, curvature, hillshade, hydrology, viewshed.

## Slope, aspect, curvature, hillshade

GDAL covers the basics:
```bash
gdaldem slope dem.tif slope.tif -compute_edges
gdaldem aspect dem.tif aspect.tif -compute_edges
gdaldem hillshade dem.tif hillshade.tif -z 1 -az 315 -alt 45
gdaldem TRI dem.tif tri.tif        # Terrain Ruggedness Index
gdaldem TPI dem.tif tpi.tif        # Topographic Position Index
gdaldem roughness dem.tif rough.tif
gdaldem color-relief dem.tif palette.txt color.tif
```

Python equivalents in `richdem` or `xrspatial` (rapids).

## Hydrology

Watershed analysis, flow accumulation, flow direction, stream network extraction.

| Tool | Notes |
|---|---|
| GRASS GIS r.watershed | Reference Multiple-Flow-Direction implementation |
| Whitebox Tools | Cross-platform CLI + Python; many hydrology functions |
| richdem | Fast Python implementation of D8/D∞ flow + depression filling |
| TauDEM | Multi-flow-direction toolset |
| pysheds | Pure-Python hydrology with grid-cell semantics |
| HydroSHEDS / HydroBASINS / HydroRIVERS | Pre-derived global hydrography vectors |

Standard chain:
```
DEM → fill depressions → flow direction → flow accumulation → stream network → watersheds
```

## Viewshed and line-of-sight

GRASS `r.viewshed`, GDAL `gdal_viewshed`, or specialized libraries. Useful for tower siting, observation post analysis, and signal coverage.

## Common patterns

```python
import rioxarray as rxr
import numpy as np
import xrspatial as xrs

dem = rxr.open_rasterio("cop_dem.tif", masked=True).squeeze()
slope = xrs.slope(dem)
aspect = xrs.aspect(dem)
hill = xrs.hillshade(dem, azimuth=315, angle_altitude=45)
tri = xrs.terrain.terrain_ruggedness_index(dem)
```

## DSM vs DTM (again)

Most free DEMs (SRTM, Copernicus DEM) are closer to **DSM** in vegetated and built areas — they include canopy and buildings. For bare-earth analysis (slope of the actual ground, hydrology), subtract a canopy-height map (Lang et al. 2023, GEDI L4A) or use lidar-derived DTMs where available.

## See also

- [`../../01-data-sources/elevation-and-lidar/`](../../01-data-sources/elevation-and-lidar/)
- [`../lidar-and-point-clouds/`](../lidar-and-point-clouds/)
- [`../../03-insights/water/`](../../03-insights/water/)
