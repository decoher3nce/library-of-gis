-- Pull Overture Maps building footprints for an AOI from public S3 with DuckDB.
--
-- Why:
--   Overture is distributed as cloud-native GeoParquet on AWS / Azure. DuckDB
--   reads remote Parquet directly with byte-range fetches, so this returns
--   only the buildings inside the AOI without downloading the whole release.
--
-- Setup (once per session):
--   INSTALL httpfs;  LOAD httpfs;
--   INSTALL spatial; LOAD spatial;
--
-- Edit RELEASE and AOI bounding box for your use.
-- See ../../01-data-sources/vector-and-basemaps/overture-maps.md

INSTALL httpfs;  LOAD httpfs;
INSTALL spatial; LOAD spatial;

-- Pin the release version in production. Browse https://docs.overturemaps.org/release/latest/
SET VARIABLE release = '2025-04-23.0';

-- AOI bounding box (minlon, minlat, maxlon, maxlat)
SET VARIABLE minx = -100.5;
SET VARIABLE miny =  40.0;
SET VARIABLE maxx = -100.4;
SET VARIABLE maxy =  40.1;

SELECT
    id,
    names.primary AS name,
    height,        -- meters where known (NULL otherwise)
    num_floors,
    class,
    sources,
    ST_AsText(geometry) AS wkt
FROM read_parquet(
    's3://overturemaps-us-west-2/release/' || getvariable('release') ||
    '/theme=buildings/type=building/*'
)
WHERE bbox.xmin BETWEEN getvariable('minx') AND getvariable('maxx')
  AND bbox.ymin BETWEEN getvariable('miny') AND getvariable('maxy')
LIMIT 10000;
