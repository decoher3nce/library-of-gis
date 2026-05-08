# Library of GIS

A curated reference library for **geospatial data sources, first-layer processing, and conversion to actionable insights** — organized around the workflow of getting from raw satellite/sensor data to a decision a non-technical operator can make.

## Why this exists

There is a value gap in the geospatial industry:

- **Satellite manufacturers** know how to build great instruments.
- **Satellite operators** know how to collect good data.
- **Large government and enterprise customers** have the analyst muscle to turn that data into action.
- **Small customers** — NGOs, municipal governments, small companies, community organizations — *do not know what to do with the data*. The data exists, often free, but the path from "GeoTIFF on a server" to "decision on the ground" is opaque.

Closing that gap unlocks millions of customers. This library is the reference manual for closing it.

See [`docs/small-customer-thesis.md`](docs/small-customer-thesis.md) for the full framing.

## Scope

In scope:
- **Data sources** — what's available (free and paid), how to access it, what it's good for
- **First-layer processing** — turning raw data into analysis-ready data (cloud masks, atmospheric correction, indices, composites, change detection)
- **Insights** — patterns for converting processed data into decisions, with fusion across EO + ground + ancillary + social/internet sources

Out of scope (handled by other domains, not this library):
- Instrument design and satellite operations
- Ground-segment infrastructure
- General GIS basics (drawing polygons, choosing projections from scratch)
- Spatial analysis without a remote-sensing component

## Organization

The tree mirrors the workflow:

```
01-data-sources/    Where the data comes from
02-processing/      Turning raw data into analysis-ready data
03-insights/        Decisions you can actually make
04-fusion/          EO + everything else (ground truth, OSM, social, news, LLM extraction)
05-platforms/       End-to-end environments (Earth Engine, Planetary Computer, ODC)
examples/           Runnable end-to-end test cases
snippets/           Bite-sized reusable code
templates/          Standard entry templates
docs/               Glossary, learning paths, contribution rules
```

See [`ORGANIZATION.md`](ORGANIZATION.md) for details and the rationale.

## How to use this library

1. **Lookup** — browse to the topic, read the entry, follow the links to canonical sources
2. **Adapt** — copy patterns from `examples/` and `snippets/` into your project
3. **Extend** — add new entries using the templates in `templates/`

## What this is *not*

- **Not a fork or vendored copy of upstream libraries.** Most major geospatial libraries are LGPL/GPL/BSD with attribution requirements. We link, summarize, and demonstrate — we do not bulk-copy code.
- **Not original research.** This is a curation of what already exists, with original wrappers and worked examples where useful.
- **Not a replacement for the upstream documentation.** It is a map *to* the upstream documentation, with opinions about when and why to use each piece.

## Attribution and licensing

- **Original content in this repo** (READMEs, summaries, original example code) is MIT-licensed — see [`LICENSE`](LICENSE).
- **Quoted upstream content** is attributed inline at the entry level.
- **Code snippets adopted from upstream** preserve the upstream license and are marked. See [`ATTRIBUTION.md`](ATTRIBUTION.md).

## Contributing (to self)

This is a personal reference. The contribution model is `git commit` on the way through. See [`docs/contributing-to-self.md`](docs/contributing-to-self.md).
