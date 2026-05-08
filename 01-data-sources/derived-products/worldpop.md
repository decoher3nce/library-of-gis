# WorldPop

> Top-down disaggregated population estimates at 100 m global. Combines census data with built-up extent and ancillary covariates. The default population layer for sub-national work in the Global South.

## At a glance

| Field | Value |
|---|---|
| **Operator** | WorldPop, University of Southampton |
| **Cost** | Free |
| **License** | CC BY 4.0 |
| **Resolution** | 100 m (3″) standard; 1 km also available |
| **Coverage** | Global, 2000–2020+ |
| **Output variants** | Total population, age/sex pyramids, births, pregnancies |

## What it's good for

- Sub-national population estimates where the latest census is old or coarse.
- Disaster exposure assessment (population × hazard footprint).
- Service-area population (catchment of a clinic, school).
- Combining with [Google Open Buildings](google-open-buildings.md) and [GHS-POP](ghs-pop.md) for triangulation.

## What it's not good for

- Authoritative population for legal / electoral purposes — use national census.
- Urban-rural distinction at the building level — the disaggregation is to a 100 m grid, not to individual structures.
- Movement / mobility — WorldPop is residence-based.

## How to access

### Direct download
[hub.worldpop.org](https://hub.worldpop.org/) — country-by-country GeoTIFFs.

### Earth Engine
`WorldPop/GP/100m/pop` (annual rasters by country and year).

### Python helper
```python
import requests, rasterio
from io import BytesIO
url = "https://data.worldpop.org/GIS/Population/Global_2000_2020/2020/USA/usa_ppp_2020.tif"
# (large; prefer COG-aware reads or download once and cache)
```

## Gotchas

- **Constrained vs unconstrained** versions exist. *Constrained* uses a built-up mask (people only in built-up pixels); *unconstrained* spreads further. Constrained is usually better.
- **Annual updates lag** — verify the latest year per country.
- **Disaggregation introduces methodology assumptions** — uncertainty is real even though the raster is "smooth."

## Related entries

- [`ghs-pop.md`](ghs-pop.md)
- [`google-open-buildings.md`](google-open-buildings.md)
- `04-fusion/socioeconomic-fusion/`

## References

- [WorldPop home](https://www.worldpop.org/)
- [Hub data portal](https://hub.worldpop.org/)
- [Methods documentation](https://www.worldpop.org/methods/populations/)
