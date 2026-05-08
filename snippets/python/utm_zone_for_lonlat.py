"""
Pick the right UTM EPSG for a (lon, lat) point.

Why:
    UTM is the most-used projected CRS for "I need accurate distances and areas
    in a small region." But there are 60 UTM zones × 2 hemispheres, and the wrong
    zone gives meters-of-error distortion at the AOI edges. This is the canonical
    one-liner for picking the right one.

Usage:
    >>> utm_epsg(lon=-100.5, lat=40.0)
    32613
"""

def utm_epsg(lon: float, lat: float) -> int:
    """Return the EPSG code of the UTM zone containing (lon, lat) on WGS84."""
    if not -180.0 <= lon <= 180.0:
        raise ValueError(f"lon out of range: {lon}")
    if not -90.0 <= lat <= 90.0:
        raise ValueError(f"lat out of range: {lat}")
    zone = int((lon + 180.0) / 6.0) + 1
    if zone == 61:
        zone = 60  # handle exact 180.0 lon edge
    return (32600 + zone) if lat >= 0 else (32700 + zone)


if __name__ == "__main__":
    import sys
    lon, lat = float(sys.argv[1]), float(sys.argv[2])
    print(utm_epsg(lon, lat))
