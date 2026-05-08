# Attribution Policy

This library is a curated reference. The vast majority of substance lives in upstream projects, papers, and data products. This file documents how attribution and licensing are handled.

## Core rules

1. **No bulk-copying of upstream code.** Linking and summarizing is the default. Direct copying is the exception, not the rule.
2. **When code is copied or closely adapted from upstream**, the file (or block) carries:
   - The upstream project name and URL
   - The upstream license and copyright notice
   - A note describing the adaptation
3. **When data is referenced**, the entry cites:
   - The data product name
   - The producing agency / organization
   - The data license and any required citation string
   - The DOI or persistent identifier when available
4. **When an algorithm is described**, the entry cites:
   - The original paper (DOI when available)
   - The canonical implementation
   - Any well-known refinements or extensions

## License compatibility

- **Original content in this repository** is MIT-licensed.
- **Snippets adapted from MIT/BSD/Apache upstreams** can live alongside MIT content with the upstream notice preserved.
- **Snippets adapted from LGPL upstreams (e.g., GEOS, JTS)** are kept as *reference and link only* unless the wrapping is unambiguously trivial. Larger adaptations live in a separate file with the LGPL notice and a clear scope boundary.
- **GPL upstreams (e.g., GRASS internals, some PostGIS components)** are referenced and linked only — no code lives in this repo from them. We may script *against* them via standard CLIs/APIs (which is not a derived work).

## Data licenses to be aware of

Most freely available satellite data is open with attribution requirements:

| Source | License / Terms | Citation |
|--------|----------------|----------|
| Copernicus Sentinels | Free, open, full and unrestricted | "Contains modified Copernicus Sentinel data [Year]" |
| Landsat (USGS) | Public domain (U.S. government work) | "Landsat data courtesy of the U.S. Geological Survey" |
| MODIS (NASA) | Public domain | NASA LP DAAC citation per product |
| Planet (NICFI) | Free for non-commercial tropical forest monitoring | Per NICFI program terms |
| Planet (commercial) | Paid license, terms vary | Per contract |
| Maxar / Airbus | Paid, varies | Per contract |
| OpenStreetMap | ODbL (Open Database License) | "© OpenStreetMap contributors" + share-alike for derived databases |
| Overture Maps | CDLA-Permissive 2.0 (most layers) | Per Overture terms |
| Natural Earth | Public domain | Optional |

Always check the current product page before redistributing or building a commercial product on a data source.

## Quoting upstream documentation

Per copyright law and our own conservatism: **at most one short quote (under 15 words) per entry**, in quotation marks, with the source linked. For longer ideas, paraphrase with attribution.

## When in doubt

If unsure whether an inclusion violates an upstream license, **link instead of copy**. The library's value is not in being a code dump — it is in being an *opinionated map* to the right upstream tool for the job.
