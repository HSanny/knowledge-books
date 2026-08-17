---
id: start-signal-anatomy
title: "Anatomy of a Water Time Series"
type: guide
chapter: start
order: 2
summary: "The five components every water sensor signal decomposes into, and which one you are actually trying to predict."
confidence: established
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

Any continuous water-quality series can be read as a sum of five components. Naming which one you care about is the first modelling decision, and it determines everything downstream.

| Component | Timescale | Driver | Typical treatment |
|---|---|---|---|
| **Seasonal / climatic** | months–years | insolation, temperature, hydrology, land use | detrend or model explicitly |
| **Diel (24 h)** | hours | photosynthesis, respiration, solar heating, demand patterns | strong periodic feature; never discard |
| **Event** | minutes–days | storms, discharges, pump operations, blooms | usually the prediction target |
| **Instrument** | days–weeks | drift, fouling, calibration steps, wiper cycles | must be removed, not learned |
| **Noise** | seconds–minutes | electronic noise, bubbles, particles crossing the optical path | filter, but preserve real transients |

```figure
name: decomposition
caption: The five components, at their characteristic timescales. The event component and the instrument component are the two that look alike and are driven by completely different processes.
```

### The critical distinction

The **event** component and the **instrument** component look alike at first glance and are driven by completely different processes. A slow rise in turbidity over three weeks is either a genuine seasonal sediment trend or a lens accumulating biofilm. Nothing in the turbidity channel alone can tell you which. The discriminator is almost always *another channel*: real environmental change moves correlated parameters, whereas fouling drift moves one sensor while its neighbours stay put. This cross-channel consistency check recurs throughout the book — see [Cross-Parameter Consistency Check](#meth-cross-parameter-check).

### Sampling rate matters more than model choice

Water processes span six orders of magnitude in time. A pressure transient from valve closure completes in **under a second**; a lake turnover unfolds over **days**. At a 15-minute logging interval — the default for most environmental monitors — the transient is invisible or, worse, aliased into a single spurious sample. If your target event is faster than roughly five times your sampling interval, no model will recover it. Fix the instrumentation before fixing the architecture. See [Aliasing and Sampling Rate](#pit-aliasing).

### Practical implication

Before writing a single line of model code, plot one month of raw data at full resolution alongside the maintenance log. Most of what looks like signal in the first week of a project turns out to be layer 2.
