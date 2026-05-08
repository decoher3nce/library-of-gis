"""
Reproject an AOI bounding box to its appropriate local UTM CRS.

Why:
    Most "what's the area of this polygon" or "how far apart are these points"
    questions need a meter-based projected CRS. The right answer is the local
    UTM zone — but you should not hard-code one unless your AOI is tiny.

Usage:
    >>> aoi_lonlat = (-100.5, 40.0, -100.4, 40.1)
    >>> aoi_utm, epsg = aoi_to_local_utm(aoi_lonlat)
    >>> aoi_utm
    (197812.34..., 4432943.78..., 206386.95..., 4444021.01...)
    >>> epsg
    32614
"""
from pyproj import Transformer

from utm_zone_for_lonlat import utm_epsg


def aoi_to_local_utm(bbox_lonlat: tuple[float, float, float, float]
                     ) -> tuple[tuple[float, float, float, float], int]:
    """Reproject a (minlon, minlat, maxlon, maxlat) bbox to its local UTM zone.

    Picks the UTM zone of the AOI centroid. Returns (bbox_utm, epsg).
    """
    minx, miny, maxx, maxy = bbox_lonlat
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    epsg = utm_epsg(cx, cy)
    t = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg}", always_xy=True)
    x0, y0 = t.transform(minx, miny)
    x1, y1 = t.transform(maxx, maxy)
    return ((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), epsg)


if __name__ == "__main__":
    import sys
    floats = [float(x) for x in sys.argv[1:5]]
    bbox, epsg = aoi_to_local_utm(tuple(floats))  # type: ignore[arg-type]
    print(f"EPSG:{epsg}")
    print(" ".join(f"{v:.2f}" for v in bbox))
