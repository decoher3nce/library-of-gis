# Crop stress monitoring

> Identify fields whose vegetation index is meaningfully below the local norm — flag them for irrigation, scouting, or insurance review.

## Question answered

"Which fields in my district are showing crop stress this week?"

## Who would ask

- County agricultural extension agents
- Insurance adjusters during drought
- Farm cooperative managers
- Precision-ag service providers
- Municipal water authorities (irrigation efficiency)

## Required data

- **Primary EO:** [Sentinel-2 L2A](../../01-data-sources/satellite-optical/sentinel-2.md) for NDVI / NDRE; or [HLS](../../01-data-sources/satellite-optical/hls.md) for fused S2 + Landsat
- **Field boundaries:** USDA CDL / eMAPS / OSM `landuse=farmland` / customer-provided geojson
- **Crop type (optional):** USDA CDL, country crop maps
- **Weather context:** [ERA5](../../01-data-sources/ancillary/README.md#weather-and-climate) precipitation accumulation
- **Ground truth:** field reports, soil moisture sensors

## Processing chain

```
Sentinel-2 L2A (last 30 days)
   ↓ cloud mask (SCL + s2cloudless)
   ↓ NDVI per scene
   ↓ median composite for the window
   ↓ field-boundary zonal stats (mean NDVI per field)
   ↓ compare each field to district baseline:
        - same field, prior year same window
        - district median for the same crop type
        - long-term phenological expectation (greenup curve)
   ↓ flag fields > 1 stdev below baseline
[Output: GeoJSON of stressed fields with severity score]
```

1. **Cloud masking first.** NDVI over a cloud is noise that biases compositing.
2. **Compositing window 14–30 days** balances cadence vs cloud cover.
3. **Compare to expectation, not absolute NDVI.** Same NDVI is healthy in pasture, stressed in irrigated corn.
4. **Use NDRE if you have S2 red-edge** — earlier-stage stress signal than NDVI.

## Validation approach

- **Ground reports** from extension agents on the flagged fields.
- **Soil moisture sensors** (where deployed) at the field level.
- **Yield outcome** at end of season — does flagged-stress correlate with reduced yield?
- **Visual check** of high-resolution imagery (PlanetScope, NAIP) on a sample.

Common false positives:
- Recent harvest / cutting (NDVI drops sharply, not stress)
- Cover crop transition periods
- Tilling between rotations
- Cloud-mask leakage (a missed cloud edge depresses NDVI)
- Field that was newly bare-soiled this year (real-but-not-stress)

## Output the customer sees

- **GeoJSON** of stressed-field polygons with `field_id`, `ndvi_current`, `ndvi_baseline`, `severity` (1–5), `area_ha`
- **Map PNG** showing fields colored by severity
- **Email / SMS alert** with top N stressed fields and a 1-line action ("scout / irrigate / await rain in N days")
- **Time-series chart** of NDVI per flagged field over the last 60 days

## Example notebook

[`../../examples/01-ndvi-crop-stress/`](../../examples/01-ndvi-crop-stress/) — runnable end-to-end with public Sentinel-2 data.

## References

- Bolton & Friedl 2013, Agricultural and Forest Meteorology — empirical NDVI / EVI / EVI2 yield models for US Corn Belt.
- Sakamoto et al. 2014 — MODIS-based phenology metrics for crops.
- USDA NASS Crop-CASMA — operational crop status from satellite.
- Cropland Data Layer (USDA NASS) — for crop type masks in CONUS.

## Related insights

- [`yield-estimation.md`](yield-estimation.md) *(stub)*
- [`irrigation-mapping.md`](irrigation-mapping.md) *(stub)*
- [`../water/water-quality.md`](../water/water-quality.md) — for irrigation source quality
- [`../../04-fusion/ground-truth-and-calibration/`](../../04-fusion/ground-truth-and-calibration/)
