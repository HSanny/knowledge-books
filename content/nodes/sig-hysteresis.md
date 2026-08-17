---
id: sig-hysteresis
title: "Hysteresis Loop"
type: signature
chapter: signatures
order: 8
summary: "The same value of the driver gives different responses on the way up and on the way down. A real physical memory effect."
confidence: established
sources: [usgs-tm1d5, usgs-wsc-turbidity]
---

**Shape.** Plot a response variable against its driver — turbidity against discharge is the archetype — over a single event. Instead of a line you get a **loop**: the rising limb and the falling limb trace different paths.

This is not noise and it is not error. It is the system telling you it has **memory**.

```figure
name: sig-hysteresis
caption: A clockwise turbidity-discharge loop. The same discharge maps to two different turbidities, so the function is not single-valued in flow alone — the model needs dQ/dt.
```

### The classic case: turbidity versus discharge in a storm

**Clockwise loop (the common case).** Turbidity peaks *before* discharge peaks, so at any given flow the rising limb is more turbid than the falling limb. Interpretation: a readily mobilised sediment supply — road dust, channel-bed fines, streets and gutters — is flushed early and exhausted. The catchment runs out of easy sediment before it runs out of water. This is the **supply-limited** case.

**Anticlockwise loop.** Turbidity peaks *after* discharge, so the falling limb is more turbid. Interpretation: the sediment source is distant and arrives late, or bank erosion and channel adjustment continue after the flow peak, or a tributary contributes with a delay. This is the **transport-limited** or distant-source case.

**Figure-of-eight and complex loops** indicate multiple sources activating at different times, which is common in mixed-land-use catchments.

### Why models fail without an event-phase feature

A model given only instantaneous discharge cannot represent a loop, because the loop assigns two different turbidity values to one discharge value. The function is genuinely not single-valued in discharge alone. The fix is to supply the state that disambiguates:

- **dQ/dt** — the sign and magnitude of the rate of change of discharge. This alone often resolves most of the loop.
- **Time since event start**, or hours since the discharge exceeded a threshold.
- **Antecedent dry period** — how much supply has accumulated since the last flush. This is what makes the first storm after a dry spell so much dirtier than the third storm in a wet week.
- **Cumulative event discharge to date** — a direct measure of how much has already been exported.

Adding these four features typically improves storm-period turbidity prediction more than any change of model architecture.

### Elsewhere

Hysteresis is not confined to sediment. Nutrient concentration-discharge relationships loop; in treatment plants, the relationship between aeration and DO shows hysteresis because of biomass adaptation; and stage-discharge ratings themselves loop during unsteady flow, which is a known source of error in flood-flow estimation.
