#!/usr/bin/env bash
# Convert any GeoTIFF to a valid Cloud Optimized GeoTIFF (COG).
#
# Why:
#   COGs let HTTP byte-range readers stream just the pixels they need.
#   Default to DEFLATE compression and AUTO overviews.
#
# Usage:
#   cog_convert.sh INPUT.tif OUTPUT.tif [COMPRESS]
#
# Requires:
#   GDAL >= 3.1 (for the COG driver)
#
# See ../../02-processing/io-and-formats/cogs-cloud-optimized.md

set -euo pipefail

INPUT="${1:?input.tif required}"
OUTPUT="${2:?output.tif required}"
COMPRESS="${3:-DEFLATE}"

gdal_translate \
  "$INPUT" "$OUTPUT" \
  -of COG \
  -co "COMPRESS=$COMPRESS" \
  -co BLOCKSIZE=512 \
  -co OVERVIEWS=AUTO \
  -co OVERVIEW_RESAMPLING=AVERAGE \
  -co BIGTIFF=IF_SAFER

# Validate
if command -v rio >/dev/null 2>&1; then
  rio cogeo validate "$OUTPUT"
else
  echo "rio (rio-cogeo) not installed; skipping validation."
  echo "Install with: pip install rio-cogeo"
fi
