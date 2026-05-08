# USGS EarthExplorer / M2M

> The authoritative archive for USGS-managed missions — Landsat (1972–present), aerial imagery, declassified historical scans, and a long tail of niche products.

## At a glance

| Field | Value |
|---|---|
| **Operator** | USGS Earth Resources Observation and Science (EROS) Center |
| **Cost** | Free |
| **Terms** | Public domain (U.S. government work) |
| **Required citation** | "Landsat data courtesy of the U.S. Geological Survey" |
| **Auth** | Free USGS account (also serves M2M API) |
| **Primary access** | Web portal + Machine-to-Machine (M2M) JSON API |

## What it's good for

- Landsat back to 1972 — *the* longest continuous land-imaging archive.
- Aerial photography (NAIP and historical).
- Declassified Corona / KH satellite imagery (1960s–70s panchromatic, useful for change detection over very long baselines).
- Hyperion (2000–2017) hyperspectral archive.
- Datasets that haven't migrated to STAC yet.

## What it's not good for

- Latest-and-greatest cloud-native workflow — Landsat Collection 2 is on STAC at MPC and AWS for free.
- Sentinel data (use [Copernicus Data Space](copernicus-data-space.md)).

## How to access

### Web portal
[earthexplorer.usgs.gov](https://earthexplorer.usgs.gov/) — draw an AOI, pick a dataset, filter by date and cloud cover, request products.

### M2M API (Python)
```python
import requests, json

# Login — POST credentials, get apiKey
r = requests.post(
    "https://m2m.cr.usgs.gov/api/api/json/stable/login",
    json={"username": "USER", "password": "PASS"},
)
api_key = r.json()["data"]

# Search
search = requests.post(
    "https://m2m.cr.usgs.gov/api/api/json/stable/scene-search",
    headers={"X-Auth-Token": api_key},
    json={
        "datasetName": "landsat_ot_c2_l2",
        "spatialFilter": {"filterType": "mbr", "lowerLeft": {"latitude": 40.0, "longitude": -100.5},
                          "upperRight": {"latitude": 40.1, "longitude": -100.4}},
        "temporalFilter": {"start": "2024-06-01", "end": "2024-08-31"},
        "maxResults": 50,
    },
)
```

For most workflows, [`landsatxplore`](https://github.com/yannforget/landsatxplore) or the STAC mirror at MPC is friendlier.

## Notable datasets

| Dataset | Notes |
|---|---|
| Landsat Collection 2 L1/L2 | Full archive 1972–present, harmonized across sensors |
| Landsat ARD (Analysis Ready Data) | CONUS + Hawaii + Alaska, projected to common grid |
| NAIP (aerial) | 60 cm CONUS, ~3-year cadence |
| HCMM, ASTER GDEM, Hyperion | Legacy |
| Declassified imagery (Corona, Argon, Lanyard) | Pre-Landsat panchromatic |
| AVHRR | Long-term coarse resolution |

## Gotchas

- **Username/password auth, not OAuth.** Required for both portal and M2M.
- **Rate limits** on M2M; bulk download via "Bulk Download Application" is recommended for large requests.
- **Collection 2 is the current standard.** Collection 1 was deprecated.
- **STAC mirror exists** at `https://landsatlook.usgs.gov/stac-server` for cloud-native access without M2M.

## Related entries

- `01-data-sources/satellite-optical/landsat-8-9.md`
- [`microsoft-planetary-computer.md`](microsoft-planetary-computer.md) (Landsat mirror, friendlier)
- [`aws-open-data.md`](aws-open-data.md) (`usgs-landsat` bucket)

## References

- [EarthExplorer](https://earthexplorer.usgs.gov/)
- [M2M API docs](https://m2m.cr.usgs.gov/api/docs/json/)
- [`landsatxplore`](https://github.com/yannforget/landsatxplore)
- [USGS Landsat Missions](https://www.usgs.gov/landsat-missions)
