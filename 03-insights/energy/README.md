# Energy insights

Decisions enabled by EO for the energy sector.

## Patterns covered

- `solar-pv-detection.md` *(stub)* — Identifying rooftop and utility-scale solar from imagery
- `powerline-mapping.md` *(stub)* — Powerline corridors from imagery + OSM gap-fill
- `wind-turbine-inventory.md` *(stub)* — Turbine detection and counting
- `oil-gas-infrastructure.md` *(stub)* — Pad / well / pipeline detection
- `methane-from-oil-gas.md` *(stub)* — Plume attribution to facilities (cross-reference [`../climate-and-air/methane-plume-detection.md`](../climate-and-air/methane-plume-detection.md))

## Common data + processing

- **Default optical:** Sentinel-2 + Planet for high-res confirmation
- **High-res:** Maxar / Airbus for individual turbines, well pads
- **Vector context:** OSM `power=line`, `power=substation`, `power=plant` for infrastructure baseline
- **Public registries:** Global Power Plant Database (WRI), country regulators
- **Methane:** EMIT, GHGSat, MethaneSAT
