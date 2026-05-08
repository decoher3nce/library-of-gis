# Microsoft Planetary Computer (as a platform)

> The catalog entry [`../01-data-sources/catalogs/microsoft-planetary-computer.md`](../01-data-sources/catalogs/microsoft-planetary-computer.md) covers MPC as a *data catalog*. This entry covers MPC as a *processing platform* — the Hub, the Dask deployments, and the choice of "MPC vs my laptop vs Earth Engine."

## At a glance (platform-perspective)

| Field | Value |
|---|---|
| **Operator** | Microsoft AI for Earth |
| **Hub access** | Free for approved applicants (research, NGO, education, journalism) |
| **Compute model** | JupyterHub on Azure; CPU and GPU profiles; Dask Gateway for scale-out |
| **Data co-location** | Compute runs in `westeurope` Azure region — same as the data |

## What the Hub gives you

A pre-configured Python environment with rasterio, rioxarray, stackstac, dask, geopandas, pystac-client, planetary-computer, and ML stacks (PyTorch, TF). No environment setup; data reads are zero-egress to your Hub session.

## What the Hub doesn't give you

- A persistent compute environment (sessions are ephemeral)
- Reliable production scheduling (this is for analytics, not ops)
- Custom OS / container — you get what's pre-installed
- Unlimited credits — you have a quota

## Standing up your own deployment

If MPC Hub doesn't fit, you can replicate the pattern on Azure (or AWS if you mirror data) with:

- A JupyterHub on Kubernetes (e.g., [Z2JH](https://zero-to-jupyterhub.readthedocs.io/))
- [Dask Gateway](https://gateway.dask.org/) for elastic scale-out
- A Pangeo Helm chart deployment
- Direct rasterio/dask reads against the public MPC Blob Storage URLs (with `planetary-computer.sign_inplace` for SAS signing)

## When to choose MPC over Earth Engine

- You need libraries beyond what EE expressions provide (PyTorch, scikit-learn, etc.)
- You want to keep raw arrays and intermediates around — EE is server-side opaque
- Your workflow doesn't reduce to a per-pixel reducer
- You want to write ML training pipelines on EO

## When to choose Earth Engine over MPC

- You're aggregating continent-scale to a small statistic
- You don't need raw data back — just a number or a chart
- You want ~zero infrastructure
- The catalog you need is on EE but not on MPC (some derived products)

## When to skip both

- One-shot analysis on a small AOI on your laptop
- The dataset isn't on either platform but is small enough to download

## See also

- [`../01-data-sources/catalogs/microsoft-planetary-computer.md`](../01-data-sources/catalogs/microsoft-planetary-computer.md) — as a catalog
- [`google-earth-engine.md`](google-earth-engine.md)

## References

- [Hub access request](https://planetarycomputer.microsoft.com/account/request)
- [MPC examples gallery](https://planetarycomputer.microsoft.com/docs/quickstarts/reading-stac/)
- [Dask Gateway docs](https://gateway.dask.org/)
