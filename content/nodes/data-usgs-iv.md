---
id: data-usgs-iv
title: "USGS Instantaneous Values (Legacy Water Services)"
type: dataset
chapter: datasets
order: 1
summary: "High-frequency continuous US monitoring data. The best free training set for surface water sensor modelling."
confidence: established
sources: [usgs-api-legacy, usgs-tm1d3]
---

**What it is.** Continuous (typically 15-minute) sensor data from thousands of USGS monitoring stations: discharge, gage height, temperature, specific conductance, dissolved oxygen, pH, turbidity, and at some sites nitrate, fDOM, and chlorophyll.

**Access.** REST service at `waterservices.usgs.gov`, returning JSON, WaterML, or RDB. No authentication, no key.

Query by site number, by state, by county, by bounding box, or by hydrologic unit. Parameters are selected by five-digit **parameter codes** — 00060 discharge, 00065 gage height, 00010 temperature, 00095 specific conductance, 00300 dissolved oxygen, 00400 pH, 63680 turbidity. Learn the codes; they are the main friction on first use.

**Why it is the best starting point.** Long records, high frequency, many co-located parameters, national coverage across every climate and land use, and consistent documented procedures behind the data. If you want to learn what real water sensor data looks like, start here.

### Practical notes

- **Qualification codes matter.** Values carry codes such as `P` (provisional), `A` (approved), `e` (estimated), `Ice`, `Eqp` (equipment malfunction), `Mnt` (maintenance). **Filter on these** — `Eqp` and `Mnt` flagged data is exactly the instrument artifact you do not want to model, and it is right there labelled for you.
- **Provisional data changes.** Recent data is provisional and gets revised, sometimes substantially, after review. A model trained on provisional data and evaluated against later approved data will show phantom degradation.
- **Approved data has been retrospectively drift-corrected**, using information from subsequent service visits. That is exactly the future information a real-time model would not have. See [Random Splits and Temporal Leakage](#pit-temporal-leakage).
- Rate limits are informal; be considerate, cache locally, and pull incrementally.

### Note on the API transition

USGS has published a newer family of APIs — see [USGS Water Data APIs](#data-usgs-newapi). The legacy service remains available and is what most existing tooling targets, but for new work check the newer endpoints, since the legacy service is expected to be retired eventually.
