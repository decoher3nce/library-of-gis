# CRS cheatsheet

Common EPSG codes worth committing to memory.

## Geographic (lat/lon, degrees)

| EPSG | Name | Notes |
|---|---|---|
| **4326** | WGS84 | The global default. Lat/lon, degrees. |
| 4269 | NAD83 | North American Datum 1983 — common in US data |
| 4267 | NAD27 | Older US datum — legacy |
| 4258 | ETRS89 | European datum, locked to Eurasian plate |

## Web map projections

| EPSG | Name | Notes |
|---|---|---|
| **3857** | Web Mercator | OSM, Google, Mapbox basemaps |
| 3395 | World Mercator (true) | The "real" Mercator |

## Equal-area, global / continental

| EPSG / code | Name | Notes |
|---|---|---|
| ESRI:54009 | World Mollweide | Simple equal-area for global stats |
| 6933 | NSIDC EASE-Grid 2.0 Global | NASA / SMAP / passive microwave |
| 4087 | Equirectangular | Simplest plate carrée |
| 3035 | ETRS89 LAEA Europe | EU statistics (CORINE, Eurostat) |
| 5070 | NAD83 Albers Conical Equal Area | CONUS analysis |
| 3978 | NAD83 Canada Atlas LCC | Canada |
| 3577 | GDA94 Australian Albers | Australia |

## UTM (Universal Transverse Mercator)

UTM divides Earth into 60 zones, 6° wide. North vs south hemisphere matters.

- **Northern hemisphere zones**: EPSG:326xx (xx = zone number)
- **Southern hemisphere zones**: EPSG:327xx

| Region | Zone | EPSG |
|---|---|---|
| UK | 30 N | 32630 |
| France | 31 N | 32631 |
| Germany / NL / Belgium | 32 N | 32632 |
| Italy | 32–33 N | 32632 / 32633 |
| US East Coast (NY) | 18 N | 32618 |
| US Midwest (Chicago) | 16 N | 32616 |
| US West (LA) | 11 N | 32611 |
| US West (San Francisco) | 10 N | 32610 |
| Brazil (São Paulo) | 23 S | 32723 |
| South Africa | 34/35 S | 32734 / 32735 |
| Australia (Sydney) | 56 S | 32756 |
| Japan (Tokyo) | 54 N | 32654 |
| India (Delhi) | 43 N | 32643 |

**Computing the right UTM zone from lon/lat (Northern Hemisphere):**
```python
def utm_epsg(lon: float, lat: float) -> int:
    zone = int((lon + 180) / 6) + 1
    return 32600 + zone if lat >= 0 else 32700 + zone
```

## Polar

| EPSG | Name | Notes |
|---|---|---|
| 3413 | NSIDC Sea Ice Polar Stereographic North | Arctic |
| 3031 | Antarctic Polar Stereographic | Antarctic |
| 3995 | WGS 84 / Arctic Polar Stereographic | Alternative Arctic |

## National / local grids (selection)

| EPSG | Name | Region |
|---|---|---|
| 27700 | OSGB 1936 / British National Grid | UK |
| 28992 | Amersfoort / RD New | Netherlands |
| 2154 | RGF93 / Lambert-93 | France |
| 25832 / 25833 | ETRS89 / UTM 32N / 33N | Germany |
| 32636 | WGS 84 / UTM 36N | Israel + nearby |
| 6691 | JGD2011 / Japan Plane Rectangular | Japan |
| 4549 | CGCS2000 / 3-degree Gauss-Kruger | China |

## Picking a CRS in Python

```python
from pyproj import CRS, Transformer

src = CRS.from_epsg(4326)
dst = CRS.from_epsg(32613)  # UTM 13N — covers western Nebraska
t = Transformer.from_crs(src, dst, always_xy=True)
x, y = t.transform(-100.5, 40.0)
```

## Geodesic distances (CRS-independent, accurate)

```python
from pyproj import Geod
g = Geod(ellps="WGS84")
# Forward: from A → B
fwd_az, back_az, distance_m = g.inv(-100.5, 40.0, -100.4, 40.1)
```

This is preferred over reprojecting and using Euclidean distance for two reasons: it's accurate at any scale, and it doesn't require choosing a CRS.

## Rules of thumb

- **Default storage:** EPSG:4326 (interoperability).
- **Default analysis:** local UTM zone OR a regional equal-area.
- **Display only:** EPSG:3857.
- **Cross-CRS arithmetic** is a top source of geospatial bugs. Reproject everything to one CRS *before* combining layers.
- **`always_xy=True`** in `Transformer.from_crs` saves grief — forces (lon, lat) input order.
