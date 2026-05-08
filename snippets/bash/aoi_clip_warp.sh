#!/usr/bin/env bash
# Clip a raster to an AOI bounding box and reproject in a single pass.
#
# Why:
#   `gdalwarp` can do `-te` (target extent), `-t_srs` (reproject), `-tr` (target
#   resolution), `-r` (resampling), and AOI clip in one call. Doing them
#   separately wastes I/O and intermediate files.
#
# Usage:
#   aoi_clip_warp.sh INPUT.tif OUTPUT.tif MINX MINY MAXX MAXY [TARGET_SRS] [RES_M]
#
# Default target CRS = EPSG:3857 (Web Mercator).
# Default target resolution = 20 m.
# Bounding box is in target-CRS units (so for EPSG:3857 that's meters; for
# 4326 it's degrees). Default targets a meter-CRS so MINX/MAXX are in meters.
# For lon/lat input bounds, pre-convert with a snippet from python/.

set -euo pipefail

INPUT="${1:?input.tif required}"
OUTPUT="${2:?output.tif required}"
MINX="${3:?minx required}"
MINY="${4:?miny required}"
MAXX="${5:?maxx required}"
MAXY="${6:?maxy required}"
SRS="${7:-EPSG:3857}"
RES="${8:-20}"

gdalwarp \
  -t_srs "$SRS" \
  -te "$MINX" "$MINY" "$MAXX" "$MAXY" \
  -tr "$RES" "$RES" \
  -r bilinear \
  -of COG \
  -co COMPRESS=DEFLATE \
  -co BLOCKSIZE=512 \
  -co OVERVIEWS=AUTO \
  -multi \
  -overwrite \
  "$INPUT" "$OUTPUT"
