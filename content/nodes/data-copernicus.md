---
id: data-copernicus
title: "Copernicus Marine Service and Satellite Products"
type: dataset
chapter: datasets
order: 5
summary: "Model reanalysis, forecasts, and satellite ocean colour. The way to get regional context you cannot instrument."
confidence: typical
sources: [copernicus-marine, usgs-habs]
---

**What it is.** The European Union's marine monitoring service, providing ocean physical and biogeochemical variables as satellite observations, model reanalyses, and forecasts. Global and regional coverage, free with registration.

**Relevant products.** Sea surface temperature, salinity, currents, sea level, and — most usefully for water quality — **chlorophyll-a from ocean colour**, plus modelled oxygen and nutrients.

### Why this is the right tool for advective risk

For [marine cages and coastal sites](#ctx-marine-cage), the dominant risks arrive on currents: harmful algal blooms, low-oxygen water, freshwater plumes. A local sensor tells you when the threat has already arrived. **A regional product can tell you it is coming**, which is the difference between a warning and an observation.

Satellite chlorophyll upstream of a site, combined with modelled surface currents, gives a genuinely predictive picture of bloom advection with days of lead time. This is one of the clearest cases in this book where remote data beats local data.

### Limitations to design around

- **Clouds block optical satellites.** Coverage gaps are frequent and are correlated with weather — which means with the storm and bloom conditions you care about.
- **Coarse spatial resolution** relative to a farm site. Ocean colour products are typically kilometre-scale at best, and coastal pixels are contaminated by land and by shallow-bottom reflectance.
- **Coastal water is optically complex.** Standard chlorophyll algorithms are tuned for open ocean and perform poorly in turbid, CDOM-rich coastal water — exactly where aquaculture sits. Regional algorithms exist and should be preferred.
- **Latency.** Reanalysis products lag substantially; forecast products are timelier but less accurate.

### Freshwater equivalents

For lakes and reservoirs, Sentinel-2 and Sentinel-3 imagery supports cyanobacteria monitoring, and several national programmes publish derived bloom products. The same caveats about optical complexity and cloud gaps apply, more strongly.
