---
id: param-level
title: "Water Level / Stage / Depth"
type: parameter
chapter: parameters
order: 8
summary: "Geometry, not chemistry. Simple to measure, and the substrate for flow, storage, and overflow prediction."
confidence: established
sources: [usgs-api-legacy, usgs-tm1d3]
---

| | |
|---|---|
| **Units** | metres, feet; stage is relative to a local datum |
| **Typical sensors** | submerged pressure transducer, ultrasonic (non-contact), radar, bubbler, float |
| **Accuracy** | millimetres to centimetres depending on technology and range |
| **Drift** | datum shift is the characteristic failure — a bracket moves and the whole record offsets |
| **Response time** | fast, but ultrasonic averaging can smooth genuinely fast changes |

### Technology determines the failure mode

**Submerged pressure transducer** infers depth from hydrostatic pressure. It requires barometric compensation — an uncompensated vented-versus-absolute mismatch produces a spurious signal that tracks **weather systems**, which is a beautifully misleading artifact because it correlates with rainfall and therefore looks causal.

**Ultrasonic** measures time of flight to the surface. It is sensitive to **air temperature** (sound speed changes about 0.17 percent per degC), to foam and steam, and to condensation on the transducer face. In sewers, foam gives spuriously *high* level readings.

**Radar** is largely immune to air temperature and foam, and is the current preference for difficult service.

### Uses

- **Flow inference.** In open channels, level is converted to discharge through a rating curve or a hydraulic structure relationship. The rating is site-specific and **shifts** when channel geometry changes after a flood. A silently shifted rating is a classic source of systematic error in long records.
- **Storage and mass balance.** Tank level differentiated over time gives net inflow-minus-outflow, which is how minimum-night-flow leak analysis is built.
- **Overflow prediction.** Weir crest exceedance is a hard threshold and therefore a severely imbalanced classification target.

### Reading the signal

A slow sustained rise in dry weather at one sewer location, with no rainfall and no corresponding rise up- or downstream, is the classic **blockage** signature. A step change with no hydraulic explanation is usually a datum shift — the sensor moved, not the water. Always check the maintenance log before modelling a step in a level record.
