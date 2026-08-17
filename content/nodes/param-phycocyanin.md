---
id: param-phycocyanin
title: "Phycocyanin / Phycoerythrin Fluorescence"
type: parameter
chapter: parameters
order: 14
summary: "The cyanobacteria-specific pigment channel. Chlorophyll says algae; phycocyanin says the kind you worry about."
confidence: typical
sources: [epa-cyanohabs, usgs-habs]
---

| | |
|---|---|
| **Units** | micrograms per litre equivalent, or RFU |
| **Sensor** | fluorometer with orange excitation (about 590 nm) for phycocyanin (freshwater cyanobacteria); green excitation (about 525 nm) for phycoerythrin (marine and some freshwater types) |

### Why a second pigment channel

Chlorophyll-a is present in essentially all photosynthetic plankton, so it measures total algal biomass without saying what kind. Phycocyanin is an accessory pigment characteristic of **cyanobacteria**, the group responsible for most freshwater harmful blooms and for cyanotoxins such as microcystin.

The **ratio of phycocyanin to chlorophyll** is therefore more informative than either channel alone: a rising ratio indicates the community is shifting towards cyanobacterial dominance, which is the transition that turns a productivity event into a public-health event.

### Behaviour that complicates the measurement

Cyanobacteria **regulate their own buoyancy** using gas vesicles. They rise in calm conditions and can form dense surface scums within hours, then mix down when wind returns. A fixed-depth sensor therefore sees enormous, rapid, apparently erratic swings that reflect **vertical position rather than population change**. Wind speed is close to essential as a covariate; a phycocyanin series without wind data is very hard to interpret.

The same buoyancy behaviour means a single-depth sensor can badly under-report a bloom that is concentrated at the surface, and satellite products can over-report the water-column total for the same reason.

### Modelling notes

Use the ratio to chlorophyll, include wind speed and a calm-period accumulator, and prefer classification of risk state over regression of concentration — the operational decision is usually a beach or intake advisory, which is a threshold call. Pigment fluorescence is a proxy for cell abundance, not for toxin concentration; toxin production varies by strain and conditions, so a high phycocyanin reading raises the probability of toxins without establishing it.
