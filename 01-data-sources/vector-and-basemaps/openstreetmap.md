# OpenStreetMap (OSM)

> The world's largest open vector map. Roads, buildings, water, POIs, admin boundaries, land use — crowd-sourced and free under the ODbL. Coverage is excellent in some regions, sparse in others.

## At a glance

| Field | Value |
|---|---|
| **Operator** | OpenStreetMap Foundation, with global volunteer mapping community |
| **Cost** | Free |
| **License** | ODbL (Open Database License) — share-alike for *databases derived from OSM*, attribution always required |
| **Required citation** | "© OpenStreetMap contributors" + link to [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright) |
| **Coverage** | Global, varying density |
| **Update cadence** | Continuous (real-time edits); standard exports daily/weekly |

## What it's good for

- Roads, paths, building footprints, land use, water bodies, admin boundaries, POIs.
- Reference layer for almost any analysis — cross-tabulate EO results against OSM features.
- Routing inputs (with [OSRM](https://project-osrm.org/), [Valhalla](https://valhalla.github.io/valhalla/), [GraphHopper](https://www.graphhopper.com/)).
- Building exposure assessment after disasters.

## What it's not good for

- Commercial products that need a permissive license without share-alike — consider [Overture](overture-maps.md) for similar layers.
- Authoritative legal boundaries — OSM admin is community-curated, not legally binding.
- Regions with very low contributor density (parts of rural Africa, much of polar areas, conflict zones).

## How to access

### Whole-planet or per-region extracts
- [Geofabrik downloads](https://download.geofabrik.de/) — per-country PBF extracts, daily updates
- [BBBike extracts](https://extract.bbbike.org/) — custom AOI extracts
- [planet.osm.org](https://planet.osm.org/) — full planet PBF (~70 GB)

### Overpass API (live query)
```
[out:json];
(
  node["amenity"="hospital"](40.0, -100.5, 40.1, -100.4);
  way["amenity"="hospital"](40.0, -100.5, 40.1, -100.4);
);
out body; >; out skel qt;
```

```python
import requests
r = requests.get(
    "https://overpass-api.de/api/interpreter",
    params={"data": '[out:json];node["amenity"="hospital"](40.0, -100.5, 40.1, -100.4);out;'},
)
```

### `osmnx` (Python — networks and points)
```python
import osmnx as ox
graph = ox.graph_from_bbox(north=40.1, south=40.0, east=-100.4, west=-100.5, network_type="drive")
buildings = ox.features_from_bbox(40.1, 40.0, -100.4, -100.5, tags={"building": True})
```

### PostGIS via osm2pgsql
For larger / repeated queries, load extracts into PostGIS — see [`../../02-processing/io-and-formats/`](../../02-processing/io-and-formats/).

### AWS Open Data
`s3://osm-pds/planet/` — full planet snapshots.

## Tagging cheat sheet

OSM uses a flat key/value tagging scheme. Common tags:

| Key | Common values | What |
|---|---|---|
| `highway` | motorway / primary / secondary / residential / footway | Roads and paths |
| `building` | yes / house / apartments / commercial / school | Building presence + type |
| `landuse` | residential / commercial / industrial / forest / farmland | Land use |
| `natural` | water / wood / coastline / wetland | Natural features |
| `amenity` | school / hospital / restaurant / fuel | POIs |
| `boundary` | administrative + `admin_level` 1–11 | Admin polygons |
| `place` | city / town / village / hamlet | Settlement labels |

Full reference: [wiki.openstreetmap.org/wiki/Map_features](https://wiki.openstreetmap.org/wiki/Map_features).

## Gotchas

- **ODbL share-alike** triggers on *databases derived from OSM*. Reading + producing original outputs is fine; redistributing a modified OSM database requires share-alike.
- **Tag inconsistency.** Same concept may use different tags across regions. Always check region-specific conventions.
- **Coverage bias.** Wealthy / well-connected regions are well-mapped. Don't infer absence from missing data.
- **Don't hammer Overpass.** It's a free public service. For bulk work, use Geofabrik extracts and a local PostGIS.

## Related entries

- [`overture-maps.md`](overture-maps.md) — license-friendly aggregation
- [`../derived-products/google-open-buildings.md`](../derived-products/google-open-buildings.md) — alternative building source
- `04-fusion/osm-and-vector-fusion/`

## References

- [openstreetmap.org](https://www.openstreetmap.org/)
- [OSM Wiki](https://wiki.openstreetmap.org/)
- [Geofabrik downloads](https://download.geofabrik.de/)
- [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API)
- [`osmnx`](https://osmnx.readthedocs.io/)
