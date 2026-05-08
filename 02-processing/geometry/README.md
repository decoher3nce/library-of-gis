# Geometry

Computational geometry primitives — points, lines, polygons, predicates (intersects, contains), operations (union, buffer, intersection, simplify), spatial indexing.

## The dependency graph

```
              Shapely (Python)         GeoPandas (vector dataframes, uses Shapely)
              JTS (Java)               PostGIS (uses GEOS, server-side)
                   ↓                        ↓
                GEOS (C/C++)  ←  the engine for all the above
                   ↓
                Polyhedral primitives, JTS algorithms in C++
```

## Tools

| Tool | Language | Use |
|---|---|---|
| [GEOS](geos-shapely.md) | C/C++ | The engine. LGPL. Don't bundle into commercial code casually — link don't copy. |
| Shapely | Python (binds GEOS) | Default for Python geometry work. |
| GeoPandas | Python | DataFrame-shaped vector — geometry column is Shapely. |
| JTS | Java | The original of GEOS; still used in Java/Scala stacks. |
| [CGAL](cgal.md) | C++ | More algorithms than GEOS (3D, meshing, exact predicates). GPL/commercial. |
| Boost.Geometry | C++ | Header-only alternative when CGAL is too much. |
| `turf.js` | JavaScript | Browser/Node geometry; spec inspired by Shapely + JTS. |
| pyproj | Python | Geodesic distances, bearings, great-circle ops on the ellipsoid. |

## What each one is best at

- **Vector predicates and ops in Python:** Shapely + GeoPandas.
- **Web-app geometry in JS:** turf.js.
- **Database-side spatial queries:** PostGIS (GEOS-backed).
- **3D / meshing / Voronoi in C++:** CGAL.
- **Geodesic accuracy at planet scale:** pyproj.Geod (don't use Euclidean on lon/lat).

## Common operations cheat sheet (Shapely)

```python
from shapely.geometry import Point, LineString, Polygon
from shapely.ops import unary_union

p = Point(0, 0)
buf = p.buffer(100)               # 100-unit radius circle (planar)
poly = Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])
line = LineString([(0, 0), (10, 10)])

# Predicates (boolean)
poly.intersects(line)
poly.contains(p)
poly.touches(line)

# Operations (geometry → geometry)
poly.intersection(line)
poly.union(buf)
poly.difference(buf)
poly.simplify(0.1, preserve_topology=True)
poly.convex_hull
poly.envelope                      # bounding box

# Many polygons → one
combined = unary_union([poly, buf])
```

## CRS reminder

Shapely is **planar** — it has no idea what CRS you're in. Buffers and distances are in *whatever units the geometry is in*. If your geometry is in EPSG:4326 (degrees), `buffer(0.01)` is ~1 km at the equator and very wrong at high latitudes. Reproject to a meter-based CRS before computing geometric operations on Earth.

For CRS-aware planet-scale operations use **pyproj.Geod** (geodesic) or do Shapely operations *after* reprojecting to a meter-based CRS.

## Spatial indexing

| Library | Language | Notes |
|---|---|---|
| `shapely.STRtree` | Python | STR-tree, fast for one-shot queries |
| `geopandas.sindex` | Python | Wraps STRtree with R-tree semantics |
| [`libspatialindex`](http://libspatialindex.org/) | C++ | R-tree, MVR-tree, etc. |
| PostGIS GiST | SQL | Database-level R-tree |
| H3 (Uber) | Multiple | Hexagonal hierarchical indexing — different paradigm |
| S2 (Google) | Multiple | Spherical cell indexing — used by Google Open Buildings partitioning |

H3 and S2 are *cell index* systems, not strictly spatial indexes — but they often substitute for spatial indexing in big-data workloads.

## See also

- [`geos-shapely.md`](geos-shapely.md) — deeper on the GEOS+Shapely pair
- [`../../01-data-sources/vector-and-basemaps/`](../../01-data-sources/vector-and-basemaps/)
