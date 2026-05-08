# SAR processing

SAR has its own preprocessing chain: calibration, multilook, terrain correction, speckle filtering, then analysis.

## The standard SAR preprocessing chain (Sentinel-1 GRD example)

```
Raw GRD
   ↓ orbit file (precise/restituted)
   ↓ thermal noise removal
   ↓ border noise removal
   ↓ radiometric calibration → σ⁰ or β⁰
   ↓ speckle filter (Refined Lee, Lee Sigma, Boxcar)
   ↓ terrain correction (Range-Doppler, with DEM)
   ↓ projection to map CRS
[Analysis-ready RTC product]
```

Or just **start from MPC's `sentinel-1-rtc`** which delivers terrain-corrected products and skips the chain entirely. *That's usually the right answer for small-customer work.*

## Tools

| Tool | License | Best for |
|---|---|---|
| [SNAP (ESA)](snap.md) | GPL | Reference desktop GUI + CLI; the canonical chain for Sentinel-1/2/3/5P |
| [pyroSAR](pyrosar.md) | MIT | Python wrapper around SNAP for batch processing |
| [OpenSarToolkit](opensartoolkit.md) | MIT | Higher-level Python pipeline for S1 inventory and ARD |
| [GAMMA](gamma.md) | Commercial | Reference InSAR / SAR commercial package |
| [ISCE2](isce2.md) | Apache 2 | NASA's InSAR Scientific Computing Environment |
| [LiCSBAS](licsbas-insar.md) | GPL | Time-series InSAR using LiCSAR products |
| [PyRAT](pyrat.md) | MPL 2 | Postprocessing toolkit |

## When to skip processing entirely

Use **MPC `sentinel-1-rtc`** (radiometrically terrain corrected) for amplitude work — it's already done. For InSAR, you need SLC products from CDSE / ASF and a real toolchain.

## InSAR vs amplitude

- **Amplitude (intensity)** workflows — flood mapping, water extent, ship detection. Use GRD/RTC.
- **Coherent (InSAR)** workflows — ground deformation (volcanoes, earthquakes, subsidence). Use SLC + InSAR toolchain.

## Useful pre-processed services (no toolchain needed)

| Service | What |
|---|---|
| **MPC `sentinel-1-rtc`** | Free RTC GRD on STAC |
| **ASF Hyp3** | Free on-demand Sentinel-1 RTC and InSAR processing |
| **LiCSAR portal** | Pre-processed Sentinel-1 InSAR products |
| **COMET LiCSAR / LiCSBAS** | Time-series InSAR with web tools |

## See also

- [`../../01-data-sources/satellite-sar/README.md`](../../01-data-sources/satellite-sar/README.md)
- [`../../03-insights/disaster/flood-mapping.md`](../../03-insights/disaster/flood-mapping.md)
