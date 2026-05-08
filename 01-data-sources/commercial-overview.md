# Commercial data — overview

A flat-affect tour of the commercial geospatial data market for someone who has only used free data. **Cost figures are rough orientation. Always verify with current sales conversations — pricing for NGOs, academia, and startups is often substantially better than published rates.**

## When commercial is the right answer

- **Sub-meter detail** that Sentinel-2 / Landsat fundamentally can't deliver.
- **Sub-week revisit at high res** (PlanetScope, BlackSky).
- **On-demand tasking** of a specific area at a specific time (response to events).
- **High-value verticals** where the analyst time saved exceeds the data cost (oil & gas, defense, insurance loss assessment).
- **Specialized sensors** (commercial hyperspectral, methane plume mapping, AIS-fused imagery, sub-meter SAR).

## When commercial is the wrong answer

- **Most small-customer use cases** — Sentinel + Landsat + MODIS + WorldCover + OSM cover ~80% of value.
- **Open-data-driven products** for transparency, public goods, citizen science.
- **Long historical time series** — commercial archives are usually shallow vs Landsat's 1972 baseline.

## Operator landscape

### Optical — sub-meter to ~1 m

| Operator | Best res | Pricing model | Notes |
|---|---|---|---|
| **Maxar** | 30 cm | Per scene, subscription, Geospatial Platform | The historical leader; WorldView Legion expanding revisit |
| **Airbus** | 30 cm (Pléiades Neo) | Per scene, OneAtlas subscription | European alternative |
| **BlackSky** | 1 m | Tasking + subscription | High revisit emphasis |
| **Satellogic** | 70 cm | Tasking + subscription | Lower-cost tasking model |
| **Planet (SkySat)** | 50 cm | Tasking + subscription | On-demand within Planet's daily PSI cadence |

### Optical — daily-cadence mid-resolution

| Operator | Resolution | Notes |
|---|---|---|
| **Planet (PlanetScope)** | ~3 m | Daily global; subscription scales by km² and refresh |

### SAR

| Operator | Best res | Notes |
|---|---|---|
| **Capella Space** | 50 cm | X-band; on-demand |
| **ICEYE** | 25 cm spotlight | X-band; high-revisit constellation |
| **Umbra** | 16 cm spotlight | X-band; **Open Data program publishes select scenes free** |
| **Synspective** | 1 m | X-band; Japanese |

### Hyperspectral

| Operator | Notes |
|---|---|
| **Pixxel** | Constellation rolling out |
| **Wyvern** | Hyperspectral on demand |
| **Carbon Mapper / Planet Tanager** | Targeted GHG and oil-spill detection |
| **Orbital Sidekick** | Pipelines, methane, mineral |

### Thermal

| Operator | Notes |
|---|---|
| **Constellr** | High-res thermal microsats |
| **Hydrosat** | Daily 50 m thermal (early ops) |
| **Albedo** | Sub-meter optical + thermal (early stage) |

### Specialized

| Operator | What |
|---|---|
| **Spire** | RO atmospheric profiles, AIS, ADS-B |
| **HawkEye 360** | RF geolocation |
| **GHGSat** | Methane plume mapping at 25 m |
| **Kuva Space** | Hyperspectral |

## Pricing rough orientation (verify current)

| Tier | Typical $/km² (archive) | Typical $/km² (new tasking) |
|---|---|---|
| 30–50 cm optical (Maxar, Pléiades Neo) | $20–$50 | $50–$200 |
| ~1 m optical (BlackSky, Satellogic) | $5–$20 | $10–$50 |
| 3 m PlanetScope subscription | km² × refresh-rate basis | n/a |
| SAR commercial | $100–$1000 per spotlight collect | depends on tasking complexity |
| Hyperspectral commercial | typically high-touch sales | varies |

These figures move month to month. The most reliable signal is talking to a sales engineer for your specific AOI, refresh, and use case.

## Aggregators / resellers

- **UP42** — multi-sensor procurement marketplace
- **EOS Data Analytics** — value-added products + reselling
- **Skyfi** — consumer-friendly tasking
- **OpenSpaceData / SkyWatch (legacy)** — varying status

## Pricing levers most users miss

- **NGO / humanitarian discount** — most operators have a structured non-profit program.
- **Academic discount** — also common, sometimes free under research agreements.
- **Maxar/Umbra/Planet "Open Data" tiers** for major events — free archive scenes for disaster response.
- **Quotation negotiation** for sub-AOIs — published per-scene rates often assume full strips; clipped AOIs cost less.
- **Constellation pre-tasking** — committing to refresh cadence often reduces unit cost vs ad-hoc tasking.
