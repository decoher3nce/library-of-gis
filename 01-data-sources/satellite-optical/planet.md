# Planet (PlanetScope, SkySat, NICFI basemaps)

> Commercial high-cadence and high-resolution constellations. PlanetScope = ~3 m daily global. SkySat = ~50 cm tasked. NICFI = free monthly basemaps for tropical forests.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Planet Labs PBC |
| **Cost** | Commercial — subscription + per-AOI; **NICFI tier free for non-commercial tropical forest monitoring** |
| **License / terms** | Per Planet EULA; NICFI per program terms |
| **Auth** | Planet account + API key |
| **APIs** | Planet API v2 (Data, Orders, Tasking, Subscriptions); STAC-compatible endpoints |

## Three product lines

### PlanetScope (Doves)

| | |
|---|---|
| **Resolution** | ~3 m (PSB.SD: 3.7 m, SuperDove 8-band) |
| **Revisit** | Daily global at high latitudes; near-daily mid-latitudes (~200 satellites) |
| **Bands** | 4 band classic (BGRN), 8 band SuperDove (Coastal, Blue, Green-I, Green, Yellow, Red, Red-Edge, NIR) |
| **Best for** | Daily monitoring at field scale, change detection at high cadence |

### SkySat

| | |
|---|---|
| **Resolution** | ~50 cm |
| **Revisit** | Tasked (on-demand) |
| **Bands** | Pan + 4-band MS (BGRN); pansharpened |
| **Best for** | Detail confirmation, infrastructure inspection, event response |

### NICFI Tropical Basemaps (free)

| | |
|---|---|
| **Coverage** | Tropics 30°N to 30°S |
| **Cadence** | Monthly mosaics |
| **Resolution** | ~5 m (visualized; underlying PlanetScope) |
| **Cost** | Free for non-commercial use under [NICFI program](https://www.planet.com/nicfi/) |
| **Access** | Direct via Planet portal, or via Earth Engine (`projects/planet-nicfi/assets/...`) |

## What it's good for

- **Sub-weekly cadence at high resolution** — neither Sentinel-2 nor Landsat can match.
- **Tropical forest monitoring** via the free NICFI basemaps — most powerful free tool for this domain.
- Tasking specific events (disasters, infrastructure inspections) with SkySat.
- Pre/post change detection where days matter.

## What it's not good for

- Open-data workflows where users can't authenticate against Planet.
- Long historical archives — Planet didn't exist before ~2014; coverage thinner before ~2017.
- Atmospheric / hyperspectral / SAR.

## How to access

### NICFI in Earth Engine (free)
```python
import ee
ee.Initialize(project="your-project")

# Monthly basemap, July 2024
nicfi = (ee.ImageCollection("projects/planet-nicfi/assets/basemaps/africa")
         .filterDate("2024-07-01", "2024-08-01")
         .first())
```

### Planet API (commercial)
```python
import planet

async with planet.Session() as sess:
    client = sess.client("data")
    request = await client.search(
        item_types=["PSScene"],
        search_filter=planet.data_filter.and_filter([
            planet.data_filter.geometry_filter({"type": "Polygon", "coordinates": [...]}),
            planet.data_filter.date_range_filter("acquired",
                gt="2024-07-01T00:00:00Z", lt="2024-08-01T00:00:00Z"),
            planet.data_filter.range_filter("cloud_cover", lt=0.1),
        ]),
    )
```

### Planet STAC
[planet.com/docs/integrations/stac/](https://www.planet.com/docs/integrations/stac/) — STAC-compliant endpoints for subscription holders.

## Pricing notes (rough orientation, verify current)

- PlanetScope subscription pricing scales with km² and refresh rate. Historic single-area access typically thousands of $/year for small AOIs.
- SkySat tasking is per-collection, generally $$$ per scene.
- NICFI tropical basemaps free for qualifying users (NGOs, researchers, governments).

Always check current pricing — Planet pricing changes; commercial sales conversation often unlocks better terms for NGO / academic users.

## Gotchas

- **PlanetScope is multiple sensors** (Dove Classic, Dove-R, SuperDove) — radiometry varies. The "harmonized" product corrects most of this; verify before time-series work.
- **Per-strip clipping.** Planet scenes are narrow strips, not square tiles. Mosaicking and AOI-clipping is usually required.
- **NICFI license forbids commercial redistribution.** If you build a product, talk to Planet sales for commercial licensing.
- **API quota / order size limits** — bulk pulls need the Subscriptions API or Bulk Orders.

## Related entries

- [`maxar.md`](maxar.md), [`airbus.md`](airbus.md) — even higher resolution
- [`../satellite-optical/sentinel-2.md`](sentinel-2.md) — free alternative when daily cadence not required
- `03-insights/forestry/deforestation-monitoring.md`

## References

- [Planet home](https://www.planet.com/)
- [NICFI program](https://www.planet.com/nicfi/)
- [Planet developer docs](https://developers.planet.com/)
- [Planet Python SDK](https://planet-sdk-for-python-v2.readthedocs.io/)
