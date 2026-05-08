# The small-customer thesis

## The value chain today

The Earth observation value chain has four stages, and each stage is dominated by different actors:

| Stage | Who does it well | Who is locked out |
|-------|------------------|-------------------|
| Build the instrument | Satellite manufacturers (Maxar, Planet, Airbus, ICEYE, etc.) | Almost everyone else |
| Collect the data | Satellite operators (same set, plus Sentinel/Landsat/MODIS as public goods) | Almost everyone else |
| Process the data into a product | Large governments, defense, and big enterprise (with analyst armies) | NGOs, municipal governments, small companies, community orgs |
| Turn the product into action | Same large customers | Same set of small customers, again |

The first two stages are capital-intensive and supply-constrained. The third and fourth stages are *not* capital-intensive — the data is free, the algorithms are published, the cloud compute is metered — but they are *expertise-constrained*. A municipal water utility, a regional NGO, a small farm cooperative, a borough council, a small humanitarian responder: each has decisions that satellite data could inform, and none has the in-house GIS-and-Python team to do it.

## The arithmetic of the gap

A handful of large customers pay for current EO commercial revenue. The set of small customers who *could* benefit if the processing-and-insight layer were turnkey is a few orders of magnitude larger. Closing the gap is not a technology problem — the technology exists. It is a *productization* problem: turning published methods into reliable, low-maintenance, low-expertise pipelines that yield decisions.

## What this library is for

This library is a working reference for the productization layer. Specifically:

1. **Data sources** — what's available, what it costs, what it's good for, how to access it. So a small customer (or someone serving them) can pick the right input fast, instead of wandering for weeks.
2. **First-layer processing** — the cleanups, corrections, masks, and transformations that turn a raw scene into something an analyst (or model) can use. Documented as patterns, not as a textbook.
3. **Insights** — application-level patterns: "if you want to flag stressed crops, here is the chain. If you want to estimate flood extent, here is the chain. If you want to track informal settlement growth, here is the chain."
4. **Fusion** — the multiplier. EO alone tells you "the field is greener than last week." EO + ground sensor + weather + crop calendar + farmer SMS reports tells you "field 7 needs irrigation by Tuesday." This layer is where most small-customer value lives.

## Design principles

- **Free and open data first.** The vast majority of small-customer value is unlocked by Sentinel, Landsat, MODIS, SRTM/Copernicus DEM, OSM, and the WorldCover/Dynamic World derived products. Commercial data is documented but not the default path.
- **Reproducibility over novelty.** Every example must run end-to-end with public data and free tier compute. If it requires an account, the entry says so up front.
- **Explain the *why*, link the *how*.** The library is opinions and pointers — not a textbook and not a duplicate of upstream docs.
- **Insights are first-class.** A processing chain that doesn't end at a decision is incomplete. Every insight entry names the question it answers and the customer who would ask it.
- **Fusion is where the leverage is.** The library is biased toward patterns that combine sources, not single-modality plays.

## What this thesis explicitly rejects

- **"Pixel pushing for its own sake."** Building yet another false-color composite is not the goal. The goal is the decision the small customer makes.
- **"Build a giant platform."** This is a *library*, not a platform. Platforms exist (Earth Engine, Planetary Computer, Open Data Cube) — we use them.
- **"More resolution / more data is always better."** For small customers, *latency, cost, and explainability* often dominate spatial resolution. The library reflects that.
