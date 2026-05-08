# Glossary

Working definitions for terms used across the library. Not a textbook — pointers and disambiguation.

## Data and missions

- **AOI** — Area of Interest. The geographic bounding box or polygon you care about.
- **Backscatter** — Power returned to a SAR sensor from the ground. Usually expressed in dB. Smooth surfaces (water) → low; rough surfaces (vegetation, urban) → high.
- **Constellation** — A set of satellites operated as a fleet (e.g., Planet Dove constellation, Sentinel-1 A/B/C).
- **DEM / DSM / DTM** — Digital Elevation Model (generic) / Digital Surface Model (top of canopy/buildings) / Digital Terrain Model (bare earth).
- **EO** — Earth Observation. Umbrella term for satellite/airborne remote sensing of Earth.
- **GRD** — Ground Range Detected. Sentinel-1 product type — detected, multi-looked, projected to ground range.
- **Hyperspectral** — Many narrow contiguous spectral bands (often 100+). Examples: PRISMA, EnMAP, EMIT.
- **L1 / L2 / L3 / L4** — Processing levels. Roughly: L1 = sensor-corrected radiance; L2 = surface reflectance / geophysical variable; L3 = gridded composites; L4 = model output.
- **LiDAR** — Light Detection and Ranging. Active laser ranging — produces point clouds.
- **MSI** — MultiSpectral Instrument (Sentinel-2's sensor).
- **Multispectral** — Several discrete spectral bands (typically 4–13). Examples: Sentinel-2, Landsat OLI.
- **Pansharpening** — Combine a high-resolution panchromatic band with lower-resolution multispectral bands to synthesize high-resolution color.
- **Repeat cycle / revisit** — Time between successive acquisitions over the same point.
- **RTC** — Radiometrically Terrain Corrected (SAR). The product accounts for terrain effects on backscatter.
- **SAR** — Synthetic Aperture Radar. Active microwave imaging — works through clouds and at night.
- **STAC** — SpatioTemporal Asset Catalog. The de facto open standard for cataloging geospatial assets.
- **Swath** — Width of the strip a sensor images in one pass.
- **Thermal** — Long-wave infrared sensing of emitted heat. Examples: Landsat TIRS, ECOSTRESS, MODIS LST.

## Coordinate systems

- **CRS** — Coordinate Reference System. Defines how (x, y) maps to a place on Earth.
- **EPSG code** — Numeric identifier for a CRS (e.g., 4326 = WGS84 lat/lon, 3857 = Web Mercator, 32633 = UTM zone 33N).
- **Geographic CRS** — Lat/lon on a sphere/ellipsoid. Units = degrees. Distortion at scale.
- **Projected CRS** — Flat map. Units = meters (usually). Distortion increases away from the projection's design region.

## Processing

- **Atmospheric correction** — Removing atmospheric scattering/absorption to recover surface reflectance from top-of-atmosphere radiance.
- **BAP** — Best Available Pixel composite. For each pixel, choose the "best" observation in a window using a quality score.
- **Cloud mask** — Per-pixel binary indicating cloud presence. Often paired with shadow mask and cirrus mask.
- **Coregistration** — Aligning two images so the same ground point falls on the same pixel.
- **Composite** — A single image synthesized from multiple acquisitions (e.g., monthly median).
- **Mosaic** — Stitching adjacent scenes into one larger image.
- **Orthorectification** — Removing terrain-induced geometric distortion using a DEM, producing a map-accurate image.
- **Pixel** — Grid cell. *Spatial resolution* = the ground footprint of one pixel (e.g., 10 m).
- **Reprojection** — Converting an image from one CRS to another. Involves resampling.
- **Resampling** — Computing values on a new grid. Methods: nearest, bilinear, cubic, average, mode.
- **TOA** — Top-of-Atmosphere. Radiance/reflectance as measured at the sensor, before atmospheric correction.

## Vegetation and indices

- **NDVI** — Normalized Difference Vegetation Index. `(NIR - Red) / (NIR + Red)`. Dimensionless ~ [-1, 1]. Healthy vegetation > 0.5.
- **EVI** — Enhanced Vegetation Index. NDVI variant that handles dense canopies and atmospheric effects better.
- **NDWI** — Normalized Difference Water Index. Different formulations exist (McFeeters: Green/NIR; Gao: NIR/SWIR).
- **NBR** — Normalized Burn Ratio. `(NIR - SWIR2) / (NIR + SWIR2)`. dNBR (pre minus post) maps burn severity.
- **NDBI** — Normalized Difference Built-up Index.
- **NDSI** — Normalized Difference Snow Index.
- **SAVI** — Soil-Adjusted Vegetation Index.
- **kNDVI** — Kernel NDVI. A nonlinear NDVI variant with better dynamic range.
- See [`02-processing/spectral-indices/`](../02-processing/spectral-indices/) for the full reference.

## Insight

- **Change detection** — Identifying pixels/regions where the signal has changed between two times beyond noise.
- **Phenology** — Seasonal cycle of vegetation (green-up, peak, senescence). Derived from time series.
- **Validation** — Confirming a remote-sensing product matches reality, usually with ground truth.

## Programs and orgs

- **Copernicus** — EU program operating the Sentinel satellites and providing free, open data. Run by ESA and EUMETSAT, with the Copernicus Data Space Ecosystem as the access portal.
- **OSGeo** — Open Source Geospatial Foundation. Stewards GDAL, GEOS, PROJ, QGIS, GRASS, and many more.
- **STAC community** — Open governance behind the STAC spec.
- **NICFI** — Norway's International Climate and Forest Initiative. Funds Planet basemaps for the tropics, free for non-commercial monitoring.
