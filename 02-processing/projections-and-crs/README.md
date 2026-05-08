# Projections and CRS

Coordinate Reference Systems — the *meaning* of the (x, y) numbers in your data.

## The two libraries you actually use

| Tool | What |
|---|---|
| [PROJ](proj.md) | The C/C++ library that defines and converts CRS. Underlies GDAL, geopandas, everything. |
| [pyproj](pyproj.md) | Python bindings + helpers for PROJ. Use directly for CRS questions; rasterio/geopandas use it internally. |

## CRS in 90 seconds

A CRS specifies:
1. **Datum** — model of the Earth (ellipsoid + reference frame). WGS84 is the default for global data.
2. **Coordinate system** — geographic (lon/lat in degrees) or projected (x/y in meters).
3. **Projection** (if projected) — math to flatten the ellipsoid.

The two CRSs that come up in 90% of work:
- **EPSG:4326 — WGS84 lat/lon.** Geographic; degrees. *Don't compute distances or areas in this CRS.*
- **EPSG:3857 — Web Mercator.** Projected; meters; what slippy-map basemaps use. Massive area distortion at high latitude — *don't compute true areas in this CRS either.*

For real measurements you usually want a **local projected CRS** in meters with low distortion in your AOI:
- **UTM zones (EPSG:326xx northern hemisphere, 327xx southern)** — most regions have a sensible UTM zone.
- **Equal-Area projections** (e.g., EPSG:3035 Europe, EPSG:5070 CONUS Albers, ESRI:54009 World Mollweide) — for area calculations across large extents.
- **National grids** — country-specific (BNG, RD, KKJ, NAD83 state plane, etc.).

## Quick CRS choice rules

| Question | CRS to use |
|---|---|
| "What's the area of this polygon globally?" | An equal-area projection (Mollweide / Eckert IV / regional Albers) |
| "Distance between two points within a country" | Local UTM zone or national grid |
| "Distance between two points on different continents" | Compute with `pyproj.Geod` (geodesic on WGS84) — *not* a projected CRS |
| "Display on a slippy basemap" | EPSG:3857 |
| "Store and exchange globally" | EPSG:4326 |

## See also

- [`proj.md`](proj.md) — the underlying library
- [`pyproj.md`](pyproj.md) — Python helpers
- [`crs-cheatsheet.md`](crs-cheatsheet.md) — common EPSG codes worth memorizing
