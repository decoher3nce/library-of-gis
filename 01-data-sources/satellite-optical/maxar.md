# Maxar (WorldView, GeoEye, Vivid)

> Highest publicly-available commercial resolution — down to ~30 cm. The default for "I need to see individual cars / specific buildings."

## At a glance

| Field | Value |
|---|---|
| **Operator** | Maxar Intelligence (formerly DigitalGlobe; rebranded 2023) |
| **Cost** | Commercial — per scene, subscription, or via Maxar Open Data for select events |
| **License / terms** | Per Maxar EULA; Open Data has a non-commercial CC license |
| **Auth** | Maxar account; SecureWatch / Geospatial Platform |

## Constellations

| Sensor | Resolution (PAN) | Resolution (MS) | Bands | Notes |
|---|---|---|---|---|
| WorldView-1 | 50 cm | — | PAN only | 2007 |
| WorldView-2 | 46 cm | 1.85 m | 8 (incl. coastal, yellow, red-edge, NIR2) | 2009 |
| WorldView-3 | 31 cm | 1.24 m | 8 + SWIR (8 bands) | 2014, the gold standard |
| WorldView Legion (6 sats) | 30 cm | 1.2 m | 8 | 2024+, increases revisit dramatically |
| GeoEye-1 | 41 cm | 1.65 m | 4 | 2008 |

Plus the **Vivid** family — global mosaic basemaps at 50 cm / 30 cm.

## What it's good for

- Sub-meter feature detection: building damage, individual trees, vehicles, infrastructure inspection.
- Insurance loss assessment, urban planning, mining operations.
- Disaster response — Maxar releases Open Data tiles for major events (earthquakes, hurricanes, wildfires).
- Pansharpening to ~30 cm color.

## What it's not good for

- Open-data, low-budget workflows.
- Long time series in a small AOI (low individual revisit pre-Legion; even with Legion, archive is shallow vs Sentinel/Landsat).
- Hyperspectral or thermal.

## How to access

- **SecureWatch** — Maxar's portal for browsing and ordering archive scenes.
- **Maxar Geospatial Platform (MGP)** — newer cloud-native delivery, including STAC integration.
- **Open Data Program** — [maxar.com/open-data](https://www.maxar.com/open-data) — free imagery for major disasters under a CC BY-NC 4.0 license.
- **Earth Engine** has no direct Maxar feed; data lives in Maxar / partner platforms.

## Maxar Open Data (free, event-triggered)

Maxar publishes high-resolution pre/post imagery for major disasters (recent examples: Türkiye/Syria 2023 quake, Maui 2023 wildfire, Hurricane Helene 2024). Direct STAC at:

```
https://maxar-opendata.s3.amazonaws.com/events/
```

Each event has its own STAC Catalog. Search for the event ID, fetch Items, read COGs from S3.

```python
import pystac
catalog = pystac.read_file(
    "https://maxar-opendata.s3.amazonaws.com/events/Maui-Hawaii-fires-Aug-23/collection.json"
)
```

## Gotchas

- **30 cm is downsampled.** Native-native is ~25 cm; standard product is resampled to 30 cm per U.S. licensing rules (was 25 cm restriction; relaxed but most product specs still 30 cm).
- **Per-scene cost adds up fast.** $20+/km² is typical archive; tasking is more.
- **Scene size and AOI clipping.** Maxar scenes are large strips; cost is per-area, AOI-clipped.
- **NDA / restricted distribution** common in commercial contracts. Be careful with publication.
- **Pansharpening required** for 30 cm color — the multispectral bands are 1.24 m native.

## Related entries

- [`airbus.md`](airbus.md) — comparable quality, different pricing/access
- [`planet.md`](planet.md) — SkySat tier for sub-meter at higher cadence
- `01-data-sources/satellite-optical/sentinel-2.md` — free fallback

## References

- [Maxar home](https://www.maxar.com/)
- [Maxar Open Data](https://www.maxar.com/open-data)
- [Maxar Geospatial Platform](https://www.maxar.com/products/maxar-geospatial-platform)
- [WorldView constellation overview](https://www.maxar.com/constellation)
