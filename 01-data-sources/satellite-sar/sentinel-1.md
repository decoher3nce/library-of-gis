# Sentinel-1

> The free SAR workhorse. C-band, 10 m, 6–12 day revisit, 2014–present. The default cloud-busting and water-mapping companion to Sentinel-2.

## At a glance

| Field | Value |
|---|---|
| **Operator** | ESA / EU Copernicus |
| **Cost** | Free (open) |
| **License** | Copernicus open — full and unrestricted |
| **Required citation** | "Contains modified Copernicus Sentinel data [year]" |
| **Coverage** | Global, prioritized over Europe, Arctic, conflict zones |
| **Spatial resolution** | 10 m (GRD), 5 m (SLC range) — see modes below |
| **Temporal resolution** | 6 days at peak (2 sats); often 12 days at single-sat coverage |
| **Bands** | C-band (5.405 GHz), VV+VH (over land), HH+HV (sea ice) |
| **Latency** | NRT-3h available; standard ~24 h |
| **Archive depth** | S1A 2014–present; S1B 2016–2022 (failed Dec 2021); S1C launched 2024 |

## Modes

| Mode | Use | Swath | Resolution |
|---|---|---|---|
| **IW** (Interferometric Wide) | **Default over land** | 250 km | 5×20 m (SLC) → 10 m (GRD) |
| EW (Extra Wide) | Sea ice, maritime | 400 km | 25×100 m |
| SM (Stripmap) | Niche, on request | 80 km | 5×5 m |
| WV (Wave) | Open ocean | 20×20 km vignettes | 5×5 m |

## Product types

- **GRD** (Ground Range Detected) — amplitude only, multi-looked, projected to ground range. **Default for amplitude analysis.**
- **SLC** (Single Look Complex) — preserves phase. **Required for InSAR.**
- **OCN** (Ocean) — derived ocean wind/wave/currents.
- **RTC** (Radiometrically Terrain Corrected) — preprocessed GRD with terrain correction applied. Several providers ship this — Microsoft Planetary Computer's `sentinel-1-rtc` collection is the easiest analysis-ready product.

## What it's good for

- **Surface water mapping** — water has very low backscatter; threshold VV ≈ −17 dB or use Otsu.
- **Flood extent mapping** — pre/post change detection.
- **Cloud-free coverage in tropics** — pair with Sentinel-2.
- **Crop-type classification** — joint with optical, SAR adds structural information.
- **Ground deformation** (InSAR) — volcano monitoring, subsidence, post-earthquake.
- **Ship detection / maritime domain awareness.**
- **Biomass change** in temperate/boreal forests via cross-pol ratios.

## What it's not good for

- Tropical biomass — C-band saturates around 50–100 t/ha; use L-band (ALOS) instead.
- Sub-10 m features — use commercial X-band (Capella, ICEYE, Umbra).
- Vegetation greenness or chlorophyll — that's optical's job.

## How to access

### MPC `sentinel-1-rtc` (recommended for amplitude work)
```python
import pystac_client, planetary_computer
catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(
    collections=["sentinel-1-rtc"],
    bbox=[-95.6, 29.6, -95.4, 29.8],
    datetime="2024-07-01/2024-07-31",
    query={"sat:orbit_state": {"eq": "descending"}},
)
items = list(search.items())
print(items[0].assets.keys())  # vv, vh, ...
```

### ASF (Alaska Satellite Facility) — for SLC and InSAR
[search.asf.alaska.edu](https://search.asf.alaska.edu/) — official source for SLC, RTC, baseline products.

### Copernicus Data Space
Authoritative for raw products. STAC and OData both work.

## Backscatter values (VV, RTC, dB)

Rough orientation — depends on land cover, incidence angle, soil moisture:

| Surface | VV (dB) |
|---|---|
| Calm water | -22 to -25 |
| Bare soil | -10 to -15 |
| Cropland | -10 to -15 |
| Forest | -8 to -12 |
| Urban | -5 to +5 (high variance) |

For flood mapping, a fixed threshold (e.g., −17 dB) works as a baseline; production work uses Otsu thresholding within the AOI.

## Gotchas

- **dB vs linear.** RTC products are usually in linear power (`σ⁰` or `γ⁰`); convert with `10*log10(x)` for thresholding.
- **Speckle.** Always apply spatial averaging (e.g., 3×3 mean or Refined Lee filter) before single-pixel decisions. Or use multi-temporal compositing.
- **Ascending vs descending orbits** see different terrain shadowing — separate them in time series.
- **Layover and radar shadow** in mountainous terrain mask large areas. Use orbit direction matching the slope.
- **InSAR needs SLC, not GRD,** and requires the same relative orbit between acquisitions.
- **S1B failed.** Until S1C is fully operational and tandem with S1A, expect some 12-day gaps.

## Related entries

- [`../satellite-optical/sentinel-2.md`](../satellite-optical/sentinel-2.md) — pair for optical-SAR fusion
- [`../catalogs/microsoft-planetary-computer.md`](../catalogs/microsoft-planetary-computer.md)
- [`../catalogs/copernicus-data-space.md`](../catalogs/copernicus-data-space.md)
- `02-processing/sar-processing/snap.md`
- `02-processing/sar-processing/pyrosar.md`
- `03-insights/disaster/flood-mapping.md`

## References

- [Sentinel-1 mission home (ESA)](https://sentinel.esa.int/web/sentinel/missions/sentinel-1)
- [Sentinel-1 User Handbook](https://sentinel.esa.int/web/sentinel/user-guides/sentinel-1-sar)
- [MPC Sentinel-1 RTC collection](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc)
- [ASF Vertex search](https://search.asf.alaska.edu/)
