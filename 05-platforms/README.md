# 05 — Platforms

End-to-end environments where you can run the full data → processing → insight pipeline without standing up your own infrastructure. Lower-priority for this library because they're externally documented; we capture the *opinionated when-to-use*.

## Free / freemium

| Platform | Best for | Use when |
|---|---|---|
| [Google Earth Engine](google-earth-engine.md) | Continental-scale aggregation, exploration, server-side compute | Free for non-commercial; "reduce continents to a number" workflows |
| [Microsoft Planetary Computer](microsoft-planetary-computer.md) | Python notebook against Sentinel/Landsat/MODIS/derived | Free Hub (with approval); STAC + signed URLs is best free starting point in Python |
| [Open Data Cube](opendatacube.md) | Self-hosted datacube | When you need an on-prem datacube system, e.g., national EO programs |

## Commercial

| Platform | Best for | Use when |
|---|---|---|
| [Sentinel Hub](sentinel-hub.md) | On-the-fly tiling, OGC services, Custom Scripts | Web-app delivery, low-latency tile rendering |
| [Descartes Labs](descartes-labs.md) | Continental analytics for paying enterprise | Defense, supply-chain, energy verticals |
| UP42 | Multi-source procurement + simple processing | Buy-once data orchestration |
| EOS Data Analytics | Vertical SaaS (mostly agriculture) | Off-the-shelf agriculture insights |
| Skyfi | Consumer-friendly tasking | Casual tasking without sales conversation |

## How to choose

- **Continent-scale / "what is the global average X over the year":** Google Earth Engine
- **Python-first analytics on free data:** Microsoft Planetary Computer
- **Need to deliver web tiles and OGC services to a customer:** Sentinel Hub or self-hosted [`titiler`](https://devseed.com/titiler/)
- **Self-hosting a national EO datacube:** Open Data Cube
- **Already on AWS, want raw COGs:** AWS Open Data + your own compute

## When to skip the platforms entirely

For one-off analyses on a small AOI:
- Pull the COGs directly from [MPC](microsoft-planetary-computer.md) or [AWS](../01-data-sources/catalogs/aws-open-data.md) STACs
- Process with rasterio/rioxarray on your laptop
- Ship the result

Platforms become necessary at continental scale, recurring operational pipelines, or when you're delivering a service to many users.
