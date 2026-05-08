# Radiometric and atmospheric

Going from sensor radiance / top-of-atmosphere reflectance to **surface reflectance**. Removes atmospheric scattering, water vapor absorption, and aerosol effects.

## When you need this

- **Time series across days/months** — atmospheric variation between scenes confounds direct radiance comparison.
- **Cross-scene mosaics** — adjacent scenes acquired under different atmospheric conditions.
- **Quantitative work** (water quality, biomass, methane) where surface reflectance is the physical input to your model.

## When you can skip this

- You only have ONE scene and you're computing band ratios (NDVI etc.) — band ratios cancel a lot of atmospheric effects.
- You're working with **L2A / L2SP products** that already include atmospheric correction (Sentinel-2 L2A, Landsat C2 L2). *Most of the time, just use these.*

## Tools by use case

| Tool | What | Notes |
|---|---|---|
| **Sen2Cor** | ESA's Sentinel-2 atmospheric correction | Generates L2A from L1C. Ships with SCL cloud mask. |
| **MAJA** | ESA / CNES correction for S2 / Landsat / VEN-µS | Used by THEIA, includes multi-temporal correction. |
| **CFMask + LaSRC** | Operational Landsat C2 chain | Pre-baked into USGS Collection 2 L2 products. |
| **ACOLITE** | Atmospheric correction for **aquatic** scenes (S2, L8/9, S3 OLCI) | The reference for water quality, lakes, coastal. |
| **Py6S** | Python wrapper around 6S radiative transfer model | Custom corrections, simulating sensor effects. |
| **SIAC** | Sensor-invariant atmospheric correction (Yin et al.) | Cross-sensor harmonization. |
| **ARCSI** | Wrapper that orchestrates 6S corrections for many sensors | Older but still used. |
| **ISOFIT** (NASA) | Joint atmospheric + surface retrieval | Used by EMIT for hyperspectral. |
| **POLYMER** | Ocean color atmospheric correction | Specialized for water. |

## Pragmatic guidance

- **Sentinel-2:** download L2A, done.
- **Landsat 8/9:** download Collection 2 L2, done.
- **Water (chlorophyll, turbidity):** even if you have L2A, run **ACOLITE** — generic correction misses subtleties for aquatic scenes.
- **Hyperspectral (EMIT, PRISMA):** use the project-provided L2 products — they're processed with ISOFIT or comparable.
- **Cross-sensor harmonization:** use **HLS** (where it exists) or run **SIAC** on the raw data.
- **You really need to do it from L1C yourself:** Sen2Cor (S2), LaSRC or LEDAPS (Landsat), ACOLITE (water), Py6S (custom).

## See also

- [`../../01-data-sources/satellite-optical/sentinel-2.md`](../../01-data-sources/satellite-optical/sentinel-2.md)
- [`../../01-data-sources/satellite-optical/landsat-8-9.md`](../../01-data-sources/satellite-optical/landsat-8-9.md)
- [`../../01-data-sources/satellite-optical/hls.md`](../../01-data-sources/satellite-optical/hls.md)
