# Overture Maps

> A managed harmonization of OSM + Microsoft + Google + Meta + others into one consistent global vector dataset, distributed as cloud-native GeoParquet under a permissive license.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Overture Maps Foundation (Linux Foundation) — members include Microsoft, Meta, Amazon, TomTom, Esri |
| **Cost** | Free |
| **License** | CDLA-Permissive 2.0 (most layers); buildings layer is ODbL where derived from OSM |
| **Format** | Cloud-native GeoParquet, partitioned for fast queries |
| **Themes** | `transportation`, `places`, `buildings`, `divisions`, `addresses`, `base` |
| **Cadence** | ~Monthly releases (versioned) |

## What it's good for

- **Commercial-friendly alternative to OSM** for most layer types (places, addresses, divisions).
- One global file system you can query from DuckDB / Sedona / GeoPandas without database setup.
- Building footprints harmonized across Microsoft + OSM (and others) globally.
- Boundary divisions with cleaner cross-border handling than OSM admin tags.

## What it's not good for

- Real-time updates — releases are ~monthly.
- Layers Overture hasn't released yet (no full POI taxonomy parity with Google Places, no full road metadata parity with HERE).
- Replacing OSM as the data of record — Overture is downstream of OSM for many features.

## How to access

### DuckDB (fastest interactive queries)
```sql
INSTALL httpfs; LOAD httpfs;
INSTALL spatial; LOAD spatial;

SELECT
  id,
  names.primary AS name,
  ST_AsText(geometry) AS wkt
FROM read_parquet(
  's3://overturemaps-us-west-2/release/2025-04-23.0/theme=places/*/*'
)
WHERE bbox.xmin BETWEEN -100.5 AND -100.4
  AND bbox.ymin BETWEEN 40.0 AND 40.1
LIMIT 50;
```

### Python via `overturemaps`
```bash
pip install overturemaps
overturemaps download \
  --bbox=-100.5,40.0,-100.4,40.1 \
  -f geoparquet \
  --type=building \
  -o buildings.parquet
```

### Cloud-native S3 / Azure paths
- AWS: `s3://overturemaps-us-west-2/release/<release-version>/`
- Azure: `https://overturemapswestus2.blob.core.windows.net/release/<version>/`

## Themes (current)

| Theme | What |
|---|---|
| `transportation` | Roads, segments, connectors |
| `places` | POIs with categories, names |
| `buildings` | Footprints (with height where known) |
| `divisions` | Admin boundaries (countries, regions, localities) |
| `addresses` | Addresses where source data exists |
| `base` | Land cover / water / land use background |

## Gotchas

- **Buildings inherit ODbL** from OSM-sourced features. Verify per-feature provenance if license matters for your product.
- **Releases are versioned by date.** Pin the version in production pipelines.
- **Schema evolves** — track release notes for breaking changes.
- **Some layers are sparse** in regions outside the source datasets' coverage.

## Related entries

- [`openstreetmap.md`](openstreetmap.md) — upstream contributor
- [`../derived-products/google-open-buildings.md`](../derived-products/google-open-buildings.md), [`../derived-products/microsoft-buildings.md`](../derived-products/microsoft-buildings.md)

## References

- [overturemaps.org](https://overturemaps.org/)
- [Overture docs](https://docs.overturemaps.org/)
- [Releases / changelog](https://docs.overturemaps.org/release/latest/)
- [`overturemaps-py`](https://github.com/OvertureMaps/overturemaps-py)
