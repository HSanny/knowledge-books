---
id: data-usgs-newapi
title: "USGS Water Data APIs (OGC API and STAC)"
type: dataset
chapter: datasets
order: 2
summary: "The newer USGS API family. Standards-based, and where new integrations should look first."
confidence: typical
sources: [usgs-api-new, usgs-api-legacy]
---

**What it is.** A modernised set of USGS water data services published at `api.waterdata.usgs.gov`, organised as several API families:

- **OGC API** — standards-based access to continuous sensor measurements and daily values, following the Open Geospatial Consortium API specifications.
- **STAC** — a SpatioTemporal Asset Catalog for discovering collections by metadata.
- **USGS Water Quality API** — water quality information.
- **Water Quality Portal APIs** — discrete multi-agency water-quality data.
- **NIMS** — imagery from USGS gaging stations, which is genuinely useful for visually verifying flood and ice conditions against sensor anomalies.
- **Legacy Water Services** — the original production API described in [USGS Instantaneous Values](#data-usgs-iv).

**Why it matters.** OGC API conformance means generic geospatial clients work against it without custom code, and the STAC catalog makes programmatic discovery of what exists at a site far easier than the legacy site-file approach.

### Practical advice

The transition between the legacy and new services has been gradual, and documentation and tooling maturity differ between them. As of writing, the pragmatic approach is:

- **For established pipelines**, the legacy service still works and has the most community tooling, code examples, and R and Python packages targeting it.
- **For new integrations**, evaluate the OGC API endpoints first, since they are where development is directed.
- **Check the documentation for current retirement notices** before committing to the legacy service for anything long-lived. The published documentation did not carry explicit decommissioning dates at the time this book was written, so verify rather than assume.

**Do not build a pipeline that depends on the legacy endpoint without a migration plan.**
