# Examples — runnable end-to-end test cases

Each subdirectory is a complete data → processing → insight pipeline that runs against publicly-available data with no auth required (or with auth clearly documented).

These are *reference patterns*. Adapt the AOI, dates, and thresholds for your use case.

## Examples

| ID | Title | Insight | Primary data |
|---|---|---|---|
| [`01-ndvi-crop-stress/`](01-ndvi-crop-stress/) | Crop stress monitoring | Field-scale NDVI anomaly | Sentinel-2 L2A via MPC |
| [`02-flood-extent-sentinel1/`](02-flood-extent-sentinel1/) | Flood extent mapping | Pre/post SAR backscatter change with permanent-water exclusion + exposure | Sentinel-1 RTC + JRC GSW + WorldPop via MPC |

## Conventions

Each example contains:

- `README.md` — what it does, why, expected output, how to run
- `script.py` — runnable Python script
- `data-source.md` — links back to data-source entries
- `interpretation.md` — how to read the output and what *not* to claim
- `requirements.txt` — pinned dependencies

## Running

```bash
# In a fresh venv
cd examples/01-ndvi-crop-stress
pip install -r requirements.txt
python script.py
```

Outputs land in `out/` (gitignored). Re-run is idempotent.

## What these examples are NOT

- **Production-grade pipelines** — they skip retry logic, robust auth handling, alerting, observability
- **Validated science** — they demonstrate the *shape* of the chain; the thresholds and parameters are seed values, not validated for any specific region or crop
- **A replacement for ground truth** — every output should be cross-checked before any operational decision

## Adding a new example

1. Mirror the convention (README + script + data-source + interpretation).
2. Use only public-no-auth data, or document the account/quota required.
3. Keep total runtime under ~5 minutes for a small AOI.
4. Cache intermediate downloads under `cache/` (gitignored).
5. Include a `requirements.txt` pinned at the time of writing.
