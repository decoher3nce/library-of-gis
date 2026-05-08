# Lidar and point clouds

Discrete-return / waveform / photon-counting lidar produces **point clouds** — irregular 3D points with intensity (and sometimes RGB). Different processing tradition than raster.

## Tools

| Tool | What | License |
|---|---|---|
| [PDAL](pdal.md) | "GDAL for point clouds" — read/write/transform LAS/LAZ/COPC/EPT | BSD |
| [LAStools / LASlib](lastools.md) | Reference toolset for LAS handling and DTM derivation | Mixed (LAStools is partially proprietary) |
| [lidR](lidR.md) | R package — airborne lidar manipulation, especially forestry | GPL-3 |
| `laspy` | Pure-Python LAS reader | BSD |
| Open3D | General-purpose 3D point cloud + mesh in Python | MIT |
| CloudCompare | Desktop GUI viewer/processor | GPL |
| PCL (Point Cloud Library) | C++ general-purpose 3D | BSD |
| [pyGEDI](pygedi.md) | NASA GEDI L1/L2 processing | |
| IcePyx | NASA ICESat-2 Python tools | |
| Potree, plasio | Web visualization | |

## Cloud-native point cloud formats

| Format | What |
|---|---|
| **LAS / LAZ** | ASPRS standard; LAZ is compressed |
| **COPC** | Cloud Optimized Point Cloud — LAZ with re-organized header for byte-range reads |
| **EPT (Entwine Point Tile)** | Octree-tiled point cloud format for streaming |
| **3D Tiles** | OGC standard for streaming massive 3D scenes (web/Cesium) |

## Common operations

| Operation | Tool |
|---|---|
| Read LAS/LAZ → numpy | `laspy.read("file.laz").xyz` |
| Reproject point cloud | PDAL `filters.reprojection` |
| Filter by class | PDAL `filters.range`, `Classification[2:2]` for ground |
| DTM (bare-earth raster) | PDAL `writers.gdal` with `output_type=mean`/`min`/`idw`; or `lidR::grid_terrain` |
| DSM (top surface) | Same with `Classification` not filtered + `max` |
| CHM (canopy height) | DSM − DTM |
| Tree segmentation | `lidR::tree_detection`, ForestTools (R) |
| Building extraction | LASTools `lasclassify`, or RANSAC plane fits |

## When to use what

- **Anything in Python with airborne / mobile / TLS lidar:** PDAL.
- **Anything in R, especially forestry:** lidR.
- **Spaceborne lidar (GEDI, ICESat-2):** pyGEDI / IcePyx — these have unique file formats and footprint geometries.
- **Visualization in browser:** Potree (chunked) or 3D Tiles via Cesium.
- **DTM/DSM/CHM derivation:** PDAL pipeline → COG raster.

## Data sources

- [USGS 3DEP](../../01-data-sources/elevation-and-lidar/usgs-3dep.md) — CONUS lidar, 1 m
- [OpenTopography](../../01-data-sources/elevation-and-lidar/opentopography.md) — global aggregator
- [GEDI (NASA)](../../01-data-sources/satellite-other/README.md#altimetry) — spaceborne waveform
- [ICESat-2 (NASA)](../../01-data-sources/elevation-and-lidar/icesat-2.md) — spaceborne photon-counting

## See also

- [`../elevation-and-terrain/`](../elevation-and-terrain/) — DEM-derived products
- [`../../03-insights/forestry/biomass-estimation.md`](../../03-insights/forestry/biomass-estimation.md)
