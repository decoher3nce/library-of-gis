# [Insight name]

> The decision this insight enables, in one sentence.

## Question answered

[The exact question the insight answers, phrased the way a non-technical operator would ask it. e.g., "Which fields in my district are showing crop stress this week?"]

## Who would ask this

- [Customer type 1, e.g., "County agricultural extension agent"]
- [Customer type 2, e.g., "Insurance adjuster after a drought event"]
- [Customer type 3, e.g., "Farm cooperative manager"]

## Required data

- **Primary EO source** — [link to data-source entry]
- **Ancillary** — [DEM / weather / vector layers / ground sensors]
- **Ground truth (for validation)** — [what would calibrate this]

## Processing chain

```
[Data source]
   ↓ [step 1 — link to processing entry]
   ↓ [step 2 — link to processing entry]
   ↓ [step 3 — link to processing entry]
[Insight artifact: map / table / alert]
```

1. **[Step 1]** — [one line why]
2. **[Step 2]** — [one line why]
3. **[Step 3]** — [one line why]

## Validation approach

- [How to confirm the insight matches reality]
- [Common failure modes of *this insight* — distinct from failure modes of the underlying tools]
- [Suggested ground-truth fusion — see `04-fusion/` entries]

## Output the customer sees

- [Concrete artifact: e.g., "GeoJSON of stressed-field polygons with severity score, plus a map PNG"]
- [How they consume it: dashboard / email / GIS layer / SMS alert]

## Example notebook

- [`examples/<id>/`] — runnable end-to-end with public data.

## References

- Methodology paper(s): [DOI]
- Operational implementations: [examples in industry / NGOs]
- Related insights in this library:
