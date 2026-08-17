---
id: param-salinity
title: "Salinity"
type: parameter
chapter: parameters
order: 17
summary: "A derived quantity, not a measurement. It is computed from conductivity, temperature, and pressure."
confidence: established
sources: [usgs-wsc-conductivity, ndbc, copernicus-marine]
---

| | |
|---|---|
| **Units** | PSU (practical salinity units) or the unitless Practical Salinity Scale; ppt in older records |
| **How obtained** | computed from conductivity, temperature, and pressure — there is no direct salinity sensor |

### The important structural fact

Salinity is **derived**. Every error, drift, and fouling artifact in the conductivity channel propagates into it, and a salinity record therefore carries no independent information beyond conductivity, temperature, and pressure. For diagnostic work, go back to the raw conductivity. For physical and biological interpretation, use salinity.

### What it controls

- **Density, and therefore stratification.** Salinity differences drive haloclines and salt wedges in estuaries, and a freshwater lens after heavy rain can isolate the water beneath it from the atmosphere. See [Estuaries and Tidal Reaches](#ctx-estuary).
- **Oxygen solubility.** Higher salinity means lower oxygen solubility — roughly 20 percent lower in full seawater than in fresh water at the same temperature. Any percent-saturation calculation in brackish water that omits salinity is systematically wrong.
- **Organism tolerance.** Species have salinity envelopes; a rapid change is a stressor in its own right independent of the level.
- **Sensor interference.** High bromide in seawater interferes with UV nitrate measurement, which is why marine nitrate instruments use different fitting procedures than freshwater ones.

### Modelling notes

In tidal systems, salinity at a fixed station is primarily a **tidal phase indicator**. Before treating a salinity anomaly as a water quality event, remove the tidal signal with harmonic terms — otherwise the model will spend its capacity reconstructing the tide. See [Salinity Intrusion](#cause-salinity-intrusion).
