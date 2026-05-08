# Umbra Open Data

> Commercial X-band SAR with a free **Open Data Program** that publishes select scenes — including very-high-resolution spotlight (down to 16 cm) — on AWS S3.

## At a glance

| Field | Value |
|---|---|
| **Operator** | Umbra Lab, Inc. |
| **Cost** | Open Data tier free under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); commercial tasking and archive paid |
| **Coverage** | Where the constellation has imaged (small AOIs in the Open Data set) |
| **Spatial resolution** | Open Data: typically 25 cm or 50 cm spotlight |
| **Bands** | X-band (9.6 GHz), HH or VV |
| **Archive depth** | Open Data scenes from ~2022 onward |

## What it's good for

- **The only freely available 25-cm SAR.** Use for proof-of-concept work, training data, demos.
- Disaster response — Umbra publishes Open Data scenes for major events alongside Maxar.
- Comparison studies between X-band high-res and C-band Sentinel-1.

## What it's not good for

- Production at-scale workflows over arbitrary AOIs — only Open Data AOIs are free.
- Long time series — sparse coverage in the open set.

## How to access

- AWS bucket: `s3://umbra-open-data-catalog/`
- STAC catalog: [umbra-open-data-catalog.s3.amazonaws.com/stac/catalog.json](https://umbra-open-data-catalog.s3.amazonaws.com/stac/catalog.json)
- Browser: [umbra.space/open-data](https://umbra.space/open-data/)

```python
import pystac
catalog = pystac.read_file(
    "https://umbra-open-data-catalog.s3.amazonaws.com/stac/catalog.json"
)
for child in catalog.get_children():
    print(child.id, child.title)
```

## Gotchas

- **AOIs are not user-selectable** in the Open Data set — you get what Umbra published.
- **Single polarization** in most products.
- **GEC (Geocoded Ellipsoid Corrected) products** are easier to use than raw; check what each scene provides.

## Related entries

- [`sentinel-1.md`](sentinel-1.md)
- [`../satellite-optical/maxar.md`](../satellite-optical/maxar.md) — analogous Open Data program for optical

## References

- [Umbra Open Data](https://umbra.space/open-data/)
- [STAC catalog](https://umbra-open-data-catalog.s3.amazonaws.com/stac/catalog.json)
- [AWS Registry entry](https://registry.opendata.aws/umbra-open-data/)
