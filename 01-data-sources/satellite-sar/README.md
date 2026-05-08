# Satellite — SAR (Synthetic Aperture Radar)

Active microwave imaging. SAR works through clouds and at night, sees surface roughness and dielectric properties (water, biomass, soil moisture), and supports interferometry for cm-scale ground motion.

## When to use SAR

- **Cloud-persistent regions** (tropics, equatorial coast) — optical fails, SAR doesn't care.
- **Nighttime acquisitions** — for security, fire response, or any 24/7 monitoring.
- **Surface water and flood mapping** — water has very low backscatter (smooth surface) → easy threshold.
- **Ground deformation** — InSAR can measure mm-cm scale motion (volcanoes, subsidence, earthquakes).
- **Biomass / forest structure** — L-band penetrates canopy.
- **Soil moisture** — backscatter responds to dielectric constant.
- **Maritime — ships, oil spills, sea ice** — rough vs smooth surface contrast.

## Free missions

| Mission | Band | Resolution | Revisit | Notes |
|---|---|---|---|---|
| [Sentinel-1](sentinel-1.md) | C-band | 10 m (GRD) | 6–12 days | Free workhorse; A retired 2022, B failure; **C launched 2024** restoring 6-day cadence |
| [ALOS PALSAR-2](alos-palsar.md) | L-band | 10–100 m | 14 days | Restricted commercial use; archives free |

## Commercial constellations

| Operator | Band | Resolution | Notes |
|---|---|---|---|
| Capella Space | X-band | 50 cm | On-demand tasking |
| ICEYE | X-band | ~25 cm spotlight | High-revisit constellation |
| Umbra | X-band | up to 16 cm | **Open Data program** publishes select scenes free |
| Synspective | X-band | 1 m | Japanese operator |

## Critical concepts

- **Polarization** — pairs like VV (vertical transmit / vertical receive), VH, HH, HV. Different polarizations highlight different scatterers.
- **Backscatter (σ⁰, γ⁰, β⁰)** — measures the ratio of returned power. Reported in dB.
- **Coherent vs incoherent** — single-look complex (SLC) preserves phase for interferometry; ground-range detected (GRD) is amplitude-only.
- **Speckle** — multiplicative noise that's intrinsic to coherent imaging. Multi-looking and filtering reduce it.
- **InSAR** — Interferometric SAR. Two SLC acquisitions over the same area, same orbit → phase difference reveals topography or motion.
- **Coherence** — how stable the phase is between two acquisitions. High in stable surfaces, low in vegetation/water.

## How to choose

- **Free, default workflow:** Sentinel-1 GRD via [MPC](../catalogs/microsoft-planetary-computer.md) (`sentinel-1-rtc` collection).
- **Need L-band penetration:** ALOS PALSAR-2.
- **Need sub-meter detail or daily cadence:** commercial — Umbra (with potentially-free archive scenes), ICEYE, Capella.
- **Need ground-motion (InSAR):** SLC products from Sentinel-1 via [ASF](https://search.asf.alaska.edu/) or CDSE; processed time series via [LiCSAR](https://comet.nerc.ac.uk/comet-lics-portal/).
