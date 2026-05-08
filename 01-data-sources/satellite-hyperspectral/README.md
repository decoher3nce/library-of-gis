# Satellite — hyperspectral

Many narrow contiguous spectral bands (typically 100+) — enables material identification, mineral mapping, water-quality discrimination, and trace-gas plume detection beyond what multispectral can do.

## Free missions

| Mission | Bands | Resolution | Notes |
|---|---|---|---|
| [PRISMA (ASI, Italy)](prisma.md) | 240 (VNIR + SWIR) | 30 m | Tasked acquisitions; growing global archive |
| [EnMAP (DLR, Germany)](enmap.md) | 224 (VNIR + SWIR) | 30 m | Launched 2022; tasked + open archive |
| [EMIT (NASA, ISS)](emit.md) | 285 (380–2500 nm) | 60 m | Mineral mapping primary mission; serendipitous methane plumes huge bonus |
| [DESIS (DLR + Teledyne, ISS)](desis.md) | 235 VNIR | 30 m | Limited public access |
| Hyperion (legacy, EO-1) | 220 | 30 m | Decommissioned 2017; archive on USGS |
| AVIRIS / AVIRIS-NG (airborne, NASA) | 224 / 425 | meters | Campaign-based, US-centric |

## Commercial

| Operator | Notes |
|---|---|
| Pixxel | Constellation rolling out 2024–25, ~5 m, ~250 bands |
| Wyvern | Hyperspectral on demand, 5 m |
| Carbon Mapper / Planet Tanager | Targeted GHG and oil-spill detection |
| Orbital Sidekick | Pipelines, methane, mineral |

## What hyperspectral unlocks

- **Mineral and lithology mapping** — distinguish specific clay, carbonate, oxide minerals.
- **Water quality** — chlorophyll, CDOM, suspended sediment with calibrated discrimination.
- **Crop nutrient stress** — nitrogen, water, specific stresses beyond NDVI's "is it green?"
- **Trace-gas plumes** — methane, CO2, N2O at the right SWIR features.
- **Material identification** — vegetation species, soil composition, building materials.

## What's hard

- **Atmospheric correction** is much harder than multispectral — every absorption feature matters.
- **Data volume** is 20–100× multispectral.
- **Coverage** is sparse — most missions are tasked, not nadir-scan.
- **Workflows are immature** — the open-source toolchain is thinner than for S2/L8.

## Common open-source tools

- [`spectral`](https://www.spectralpython.net/) (SPy) — Python hyperspectral library
- [`hsi`](https://github.com/HyperGuard/hyperGuard) (varies)
- [`prosail`](https://github.com/jgomezdans/prosail) — leaf+canopy radiative transfer for spectral inversion
- ENVI (commercial) — historical leader for hyperspectral analysis
- TETRACORDER (USGS) — material spectral matching
- ISOFIT (NASA) — joint atmospheric and surface retrieval used by EMIT
