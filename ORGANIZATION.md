# Organization Scheme

The library follows the **data → processing → insight** workflow, with two horizontal layers (fusion and platforms) that cut across the workflow.

## The five top-level domains

### `01-data-sources/` — Where the data comes from

Organized first by *modality* (what kind of measurement), then by *mission/product* (which specific source). Free and commercial sources live in the same modality folder; the entry header declares cost.

```
01-data-sources/
├── catalogs/                # Discovery layer — STAC, MPC, Earth Engine, Earthdata
├── satellite-optical/       # Sentinel-2, Landsat, MODIS, HLS, Planet, Maxar...
├── satellite-sar/           # Sentinel-1, ALOS, Capella, ICEYE, Umbra...
├── satellite-thermal/       # Landsat thermal, ECOSTRESS, MODIS LST
├── satellite-hyperspectral/ # PRISMA, EnMAP, EMIT, DESIS
├── satellite-other/         # VIIRS nightlights, TROPOMI, GHG missions, GPM
├── elevation-and-lidar/     # SRTM, Copernicus DEM, ArcticDEM, USGS 3DEP, ICESat-2
├── derived-products/        # WorldCover, Dynamic World, GHS-POP, GFW, JRC water
├── vector-and-basemaps/     # OSM, Overture, Natural Earth, GADM, building footprints
└── ancillary/               # Weather, census, citizen science, social
```

### `02-processing/` — Turning raw data into analysis-ready data

Organized by the *transformation type*. The workflow inside this layer is roughly:
io → projections/CRS → cloud masking → atmospheric correction → indices → composites → change detection.

```
02-processing/
├── io-and-formats/                 # GDAL, rasterio, COGs, Zarr, GeoParquet
├── projections-and-crs/            # PROJ, pyproj, CRS choice
├── geometry/                       # GEOS, Shapely, JTS, CGAL
├── geometric-correction/           # Ortho, coregistration, pansharpening, mosaic
├── radiometric-and-atmospheric/    # Sen2Cor, ACOLITE, Py6S, SIAC
├── cloud-and-shadow-masking/       # Fmask, s2cloudless, ukis-csmask, OmniCloudMask
├── spectral-indices/               # NDVI, EVI, NDWI, NBR... (full table)
├── time-series-and-composites/     # BAP, median composites, ODC, stems
├── change-detection/               # LandTrendr, CCDC, BFAST
├── sar-processing/                 # SNAP, pyroSAR, OpenSarToolkit, ISCE2
├── classification-and-segmentation/ # RF, TorchGeo, segment-geospatial, Raster Vision
├── lidar-and-point-clouds/         # PDAL, lidR, pyGEDI
└── elevation-and-terrain/          # Slope, hydrology, viewshed
```

### `03-insights/` — Decisions you can actually make

Organized by the *application domain* — the question being answered, not the algorithm being used.

```
03-insights/
├── agriculture/        # Crop stress, yield, irrigation
├── forestry/           # Deforestation, fire, biomass
├── water/              # Surface water, quality, shoreline
├── urban/              # Buildings, heat islands, growth, informal settlements
├── disaster/           # Flood, earthquake, wildfire severity
├── climate-and-air/    # Methane, NO2, carbon
└── energy/             # Solar PV detection, powerline mapping
```

### `04-fusion/` — Multi-source integration

The horizontal layer that connects EO with everything else. This is where small-customer value is unlocked.

```
04-fusion/
├── ground-truth-and-calibration/
├── multi-sensor-fusion/        # Optical + SAR, optical + thermal
├── socioeconomic-fusion/       # EO + census + WorldPop
├── osm-and-vector-fusion/      # EO + OSM (e.g., flood × buildings)
├── social-media-and-news/      # Twitter/X, Reddit, news scraping for ground signal
└── llm-extraction-from-text/   # Pulling structured signal from unstructured text
```

### `05-platforms/` — End-to-end environments

Where the workflow runs as a service. Lower-priority because they are externally documented; we capture the *opinionated when-to-use*.

```
05-platforms/
├── google-earth-engine.md
├── microsoft-planetary-computer.md
├── opendatacube.md
├── sentinel-hub.md
└── descartes-labs.md
```

## Three working zones

```
examples/    # Runnable end-to-end test cases (data → process → insight)
snippets/    # Bite-sized reusable code (Python, SQL, bash)
templates/   # Standard entry templates for adding new content
docs/        # Glossary, learning paths, the small-customer thesis, contribution rules
```

## Entry conventions

Every entry is a Markdown file. Entries follow the standard templates in [`templates/`](templates/):

- **Data source entries** — license, cost, coverage, resolution (spatial/temporal/spectral), latency, access method, strengths, limitations
- **Processing entries** — language, license, inputs/outputs, when to use vs not, performance notes
- **Insight entries** — question answered, customer types, required data, processing chain, validation, references, example notebooks

Each subdirectory has a `README.md` that lists the entries in it, with a one-line description of each.

## Numbering rationale

The `01-`, `02-`, `03-` prefixes order the top-level directories by workflow stage so the reader sees the pipeline at a glance. They are *not* a strict dependency graph — `04-fusion` and `05-platforms` cut across all stages.
