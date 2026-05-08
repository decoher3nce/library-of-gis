# Google Open Buildings

> Footprints for ~1.8 billion buildings — predominantly in the Global South — automatically detected from high-resolution imagery. Released in successive versions; latest also includes height estimates.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Google Research |
| **Cost** | Free |
| **License** | CC BY 4.0 + ODbL (per Google's terms — both apply, see release page) |
| **Coverage** | Africa, South Asia, Southeast Asia, LATAM, Caribbean (no US/EU/AU mainland) |
| **Format** | CSV (with WKT geometry) and GeoJSON, partitioned by S2 cells |
| **Latest version** | v3 (with heights), 2023 |

## What it's good for

- The single best free building footprint layer for Africa and many parts of the Global South.
- Inputs to population models, infrastructure planning, disaster exposure.
- Cross-checking informal-settlement inventory.
- Combined with [JRC Surface Water](jrc-global-surface-water.md) and Sentinel-1 floods → exposed-buildings counts.

## What it's not good for

- Regions where Microsoft / OSM dominate (US, EU, Australia, parts of LATAM).
- Authoritative building registers — these are detected, not surveyed; expect FN/FP.
- Sub-building features (entries, courtyards, roof type).

## How to access

### Direct (S2-cell-partitioned files)
```python
import pandas as pd
from shapely import wkt

# Each S2 cell at level 4 has a CSV
url = "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/0c9_buildings.csv.gz"
df = pd.read_csv(url)
df["geometry"] = df["geometry"].apply(wkt.loads)
```

### Earth Engine
```python
import ee
ee.Initialize()
buildings = ee.FeatureCollection("GOOGLE/Research/open-buildings/v3/polygons")
```

### Source Cooperative mirror (recommended for Parquet)
[source.coop/repositories/cholmes/google-open-buildings](https://source.coop/repositories/cholmes/google-open-buildings) — partitioned GeoParquet for fast cloud-native queries.

## Gotchas

- **Partitioning is by S2 cell, not by country / admin boundary** — fetch the right cells for your AOI.
- **Confidence column** — each detection has a confidence score. Filter `confidence > 0.7` for typical work.
- **Height estimates in v3** are rough — use as ordinal information, not for engineering work.
- **Detection bias** by image vintage and resolution — newer / denser settlements are better captured.

## Related entries

- [`microsoft-buildings.md`](microsoft-buildings.md) — complementary coverage
- [`../vector-and-basemaps/overture-maps.md`](../vector-and-basemaps/overture-maps.md) — aggregator
- `03-insights/urban/informal-settlements.md`

## References

- [Open Buildings home](https://sites.research.google/open-buildings/)
- [Source Cooperative GeoParquet mirror](https://source.coop/repositories/cholmes/google-open-buildings)
