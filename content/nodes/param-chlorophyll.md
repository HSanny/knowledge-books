---
id: param-chlorophyll
title: "Chlorophyll-a Fluorescence"
type: parameter
chapter: parameters
order: 13
summary: "An in-vivo proxy for algal biomass. Fast and continuous, but the proxy relationship is not stable."
confidence: typical
sources: [usgs-habs, epa-cyanohabs, usgs-tm1d3]
---

| | |
|---|---|
| **Units** | micrograms per litre (as chlorophyll-a equivalent), or RFU |
| **Sensor** | fluorometer: blue excitation (about 470 nm), red emission (about 685 nm) |
| **Drift** | moderate; heavily affected by window fouling |

### What it is and is not

The sensor measures **in-vivo fluorescence**, then converts to an apparent chlorophyll concentration through a factory or user calibration. That conversion is the weak link. In-vivo fluorescence per unit chlorophyll varies with:

- **Species composition** — different algal groups fluoresce differently per unit pigment.
- **Physiological state** — nutrient-stressed or senescing cells fluoresce differently from healthy ones.
- **Light history: non-photochemical quenching.** Cells exposed to bright light down-regulate fluorescence. The result is a **daytime suppression** in the fluorescence record that is not a decline in biomass. Records commonly show a mid-day dip that is pure artifact.

Because of quenching, **the night-time value is the more reliable biomass estimate**, and a daily night-time aggregate is often a better modelling target than the raw series.

**Turbidity interferes** in both directions: particles scatter excitation light and attenuate emission. Co-modelling with turbidity is standard practice.

### Uses

Chlorophyll is the leading indicator of bloom development and therefore an upstream predictor of the DO swings, pH swings, and crash risk covered in [Harmful Algal Bloom](#cause-algal-bloom) and [Algal Bloom Crash](#cause-bloom-crash). Rate of change matters more than level: a doubling over a few days is more actionable than any absolute threshold.

### Modelling notes

Treat calibrated micrograms per litre with suspicion and prefer raw RFU for within-site work, since the calibration adds error without adding information. Include a solar radiation or time-of-day term explicitly so the model can account for quenching rather than attributing it to biology.
