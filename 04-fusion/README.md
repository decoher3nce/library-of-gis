# 04 — Fusion

The horizontal layer that combines EO with everything else. **Where most small-customer value is unlocked.**

EO alone tells you "the field is greener than last week." EO + ground sensor + weather + crop calendar + farmer SMS reports tells you "Field 7 needs irrigation by Tuesday." EO + buildings + population × flood polygon tells you "estimated 12,000 people exposed in Brgy. Concepcion." Same data — radically different decision-grade.

## Subdirectories

- [`ground-truth-and-calibration/`](ground-truth-and-calibration/) — Validating EO products against in-situ measurements; building cal/val pipelines
- [`multi-sensor-fusion/`](multi-sensor-fusion/) — Optical + SAR, optical + thermal, multi-mission stacks
- [`socioeconomic-fusion/`](socioeconomic-fusion/) — EO + census + WorldPop + DHS / health surveys
- [`osm-and-vector-fusion/`](osm-and-vector-fusion/) — EO × OSM (e.g., flood × buildings, deforestation × concessions)
- [`social-media-and-news/`](social-media-and-news/) — Twitter/X, Bluesky, Reddit, news scraping for ground signal
- [`llm-extraction-from-text/`](llm-extraction-from-text/) — Pulling structured signal (places, events, severity) from unstructured text using LLMs

## Common patterns

| Pattern | EO part | Other part | Output |
|---|---|---|---|
| Flood exposure | S1 flood polygon | Buildings + WorldPop | People + buildings exposed |
| Crop stress alert | S2 NDVI anomaly | ERA5 rainfall + crop calendar | "Likely water stress" vs "post-harvest" |
| Methane attribution | EMIT plume | EIA / Climate TRACE facility registry | Plume → company → emission rate |
| Deforestation alert | RADD / GLAD | Concession boundaries + ownership | Who is clearing where |
| Heat-vulnerability | Landsat LST | Census + age + AC ownership | Vulnerable-block heat-hazard index |
| Water quality alert | S2 chlorophyll | Watershed + tributary inflows | Source attribution for HAB |
| Disaster damage | SAR coherence loss | Buildings + occupancy schedule | Likely-damaged buildings + likely occupancy |

## Why this layer is hardest

- **Schema heterogeneity** — every dataset has its own grid, projection, coordinate convention.
- **Temporal alignment** — EO is per-acquisition; weather is per-hour; census is per-decade. Aligning is non-trivial.
- **Privacy and ethics** — combining mobility, social media, EO can re-identify individuals if not handled carefully.
- **Quality grading** — fusion amplifies upstream errors. The output is only as good as the worst input.

## Why this layer matters most

The hand-off from "interesting raster" to "decision an operator can take" lives here. A small customer who never opens QGIS can still read a CSV like "12,000 people likely exposed in these neighborhoods" and act.
