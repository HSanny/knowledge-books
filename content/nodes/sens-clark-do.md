---
id: sens-clark-do
title: "Clark-Type Membrane DO Electrode"
type: sensor
chapter: sensors
order: 2
summary: "Legacy technology still present in older records. Its flow dependence is a systematic bias baked into historical data."
confidence: established
sources: [usgs-a6-do]
---

**Principle.** Oxygen diffuses through a gas-permeable membrane and is electrochemically reduced at a cathode, producing a current proportional to oxygen partial pressure.

**The defining limitation: it consumes oxygen.** The measurement itself depletes oxygen at the membrane face, so the sensor requires **continuous flow past it** to read correctly. In stagnant or slow water it reads **low**, and this is a systematic, direction-known bias, not random noise.

### Why this matters for modelling historical data

Many long-term records span the transition from Clark cells to optodes, typically during the 2000s and 2010s. That transition introduces a **step change in the record that is instrumental, not environmental**, and it is often in the direction of higher apparent DO after the change. Any model trained across such a transition will learn a fictitious trend.

Check instrument metadata before using a multi-decade DO record. If the changeover date is unknown, look for a step in the residual against temperature-predicted saturation. See [Unit and Method Drift](#pit-unit-drift).

### Other failure modes

- **Membrane damage or fouling** slows diffusion, so response becomes sluggish and readings fall. A DO channel that has lost its diel amplitude while temperature still cycles is a strong indicator.
- **Electrolyte depletion** produces slow downward drift.
- **Salinity and barometric compensation** must be applied; the sensor measures partial pressure, and the conversion to mg/L needs both.
