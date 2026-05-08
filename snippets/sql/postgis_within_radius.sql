-- PostGIS within-radius query against a spatially indexed point table.
--
-- Why:
--   The "find all features within N meters of a point" query is one of the
--   most common spatial questions. The right way uses geography (or local
--   projected geometry) for distance accuracy, and a GiST index for speed.
--
-- Setup (once per database):
--   CREATE EXTENSION IF NOT EXISTS postgis;
--   CREATE INDEX features_geom_idx ON features USING GIST (geom);
--   -- For geography (lon/lat with accurate distances):
--   ALTER TABLE features ADD COLUMN geog geography(Point, 4326)
--       GENERATED ALWAYS AS (geom::geography) STORED;
--   CREATE INDEX features_geog_idx ON features USING GIST (geog);

-- Centered on the query point, radius in meters.
WITH q AS (
    SELECT ST_SetSRID(ST_MakePoint(:lon, :lat), 4326)::geography AS pt
)
SELECT
    f.id,
    f.name,
    ST_Distance(f.geog, q.pt) AS distance_m,
    ST_Y(f.geom::geometry) AS lat,
    ST_X(f.geom::geometry) AS lon
FROM features f, q
WHERE ST_DWithin(f.geog, q.pt, :radius_m)
ORDER BY distance_m
LIMIT :limit;

-- Notes:
--   * ST_DWithin uses the GiST index; ST_Distance does not. Always WHERE on
--     ST_DWithin first, then ORDER BY ST_Distance.
--   * For projected meter-CRS geometry (e.g., UTM), use the geometry column
--     directly without the ::geography cast — distances are already in meters.
--   * For lat/lon kilometers/miles, convert: km * 1000, miles * 1609.34.
