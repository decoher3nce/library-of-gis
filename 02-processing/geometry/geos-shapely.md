# GEOS + Shapely

> **GEOS** is the C/C++ computational-geometry engine that powers Shapely (Python), PostGIS, GDAL/OGR, QGIS, and dozens more. **Shapely** is the Python binding — the de facto Python geometry library.

## At a glance

| Field | GEOS | Shapely |
|---|---|---|
| **Language** | C/C++ | Python |
| **License** | LGPL | BSD |
| **Source** | Port of JTS to C++ | Bindings to GEOS |
| **Maintainer** | OSGeo | scientific-Python community |

## What GEOS provides

Per the [GEOS overview](https://libgeos.org/): "a C/C++ library for computational geometry with a focus on algorithms used in geographic information systems (GIS) software." Implements the OGC Simple Features model.

Key operations:
- **Predicates** — `intersects`, `contains`, `covers`, `touches`, `disjoint`, `crosses`, `within`, `overlaps`, `equals`.
- **Set operations** — `union`, `intersection`, `difference`, `symmetric_difference`.
- **Constructive ops** — `buffer`, `convex_hull`, `simplify`, `centroid`.
- **Spatial indexing** — STR-tree.
- **I/O** — WKT and WKB.

## Why this matters legally

GEOS is **LGPL**. Linking dynamically (the normal Python case via Shapely's compiled extension) does **not** make your code derivative under standard LGPL interpretation. *Bulk-copying GEOS source code into a permissive-licensed project does* — that's a license violation. This library follows the rule: **link, don't copy** for LGPL upstreams. See [`../../ATTRIBUTION.md`](../../ATTRIBUTION.md).

## Shapely 2.x quick reference

Shapely 2.x rewrote internals on top of GEOS C-API for vectorized performance.

```python
import shapely
from shapely.geometry import Point, Polygon, LineString
from shapely import wkt

# Construction
p = Point(0, 0)
poly = Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])
line = LineString([(0, 0), (1, 1), (2, 0)])

# From WKT
geom = wkt.loads("POLYGON ((0 0, 1 0, 1 1, 0 1, 0 0))")

# Predicates
poly.intersects(p)            # True
poly.contains(p.buffer(0.5))  # False (not strictly contained)
poly.covers(p)                # True (contains-or-touches semantics)

# Operations
poly.buffer(0.1)
poly.intersection(line)
poly.union(p.buffer(0.5))
poly.simplify(0.01)

# Vectorized (Shapely 2.x)
import numpy as np
points = shapely.points(np.random.rand(1000), np.random.rand(1000))
mask = shapely.contains(poly, points)   # vectorized predicate
```

## Spatial indexing (STR-tree)

```python
from shapely import STRtree

tree = STRtree(points)            # iterable of geometries
hits = tree.query(poly)           # indices of geometries possibly intersecting poly
true_hits = tree.query(poly, predicate="intersects")  # filter to actual intersects
```

## Common gotchas

- **Shapely 2.x removed `geometry.coords[0]` indexing for Multi geometries** — iterate with `geom.geoms`.
- **Float-precision artifacts** — `intersection` of two near-identical polygons can produce tiny slivers. Use `simplify` or `buffer(0)` to clean.
- **Self-intersecting polygons are invalid.** Run `geom.is_valid`; fix with `make_valid()` (Shapely 2.x) or `buffer(0)`.
- **CRS unaware.** Shapely doesn't know what CRS your coords are in. See [`README.md`](README.md) for the planar / geodesic distinction.
- **`buffer` on lon/lat** is wrong for distance. Reproject to meters first.

## When you need more than Shapely

- **3D, meshing, exact arithmetic:** [CGAL](cgal.md).
- **Database-side at scale:** PostGIS (uses GEOS).
- **JavaScript browser geometry:** turf.js.
- **Geodesic distances at scale:** pyproj.Geod.
- **JTS in Java/Scala stacks:** the original.

## References

- [GEOS docs](https://libgeos.org/)
- [Shapely docs](https://shapely.readthedocs.io/)
- [Shapely 2.0 release notes](https://shapely.readthedocs.io/en/stable/release/2.x.html)
- [JTS — the original Java](https://github.com/locationtech/jts)
