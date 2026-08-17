---
id: param-do
title: "Dissolved Oxygen (DO)"
type: parameter
chapter: parameters
order: 2
summary: "The single most operationally important parameter in natural and aquaculture waters. Highly informative and highly confounded."
confidence: established
sources: [usgs-wsc-do, usgs-a6-do, gsa-do-ponds, gsa-do-respiration, usgs-tm1d3]
---

| | |
|---|---|
| **Units** | mg/L (equivalently ppm), and percent saturation |
| **Typical sensors** | optical/luminescent optode (modern default), Clark-type membrane electrode (legacy) |
| **Accuracy** | roughly plus/minus 0.1-0.2 mg/L or 1-2 percent of reading for field optodes |
| **Drift** | optical: slow, mainly from sensing-film ageing and fouling. Membrane: faster, membrane- and electrolyte-dependent |
| **Response time** | optodes typically tens of seconds to a stable reading |

### Read it two ways

**mg/L** is the concentration the organism experiences — the physiologically relevant quantity.
**Percent saturation** is the concentration relative to equilibrium with the atmosphere at that temperature, salinity, and barometric pressure — the biogeochemically relevant quantity.

Separating them is the highest-leverage transform in this whole book. A drop from 9 to 7 mg/L caused purely by afternoon warming is **not a biological event**, and percent saturation will show it as flat. Undersaturation means net consumption exceeds resupply; supersaturation means photosynthesis (or physical bubble entrainment) is outrunning gas exchange. See [Percent Saturation Transform](#meth-saturation-transform).

### The oxygen budget

DO at any moment is the running balance of:

- **Photosynthesis** (+, daylight only, scales with algal biomass and light)
- **Respiration** (-, continuous, scales with total biomass and temperature)
- **Sediment oxygen demand** (-, continuous, often the largest sink in shallow productive systems)
- **Reaeration** (plus or minus, driven towards saturation by wind, turbulence, and waterfalls)
- **Advection** (plus or minus, water of different DO arriving)

Almost every DO signature in this book is a change in one of those five terms.

### Threshold behaviour

Harm is threshold-shaped rather than proportional. Pond aquaculture guidance places practical minima above about 3 mg/L, with appetite and growth declining as minima approach 2 mg/L; cold-water salmonids need considerably more than warm-water species. This threshold structure means **the daily minimum is the operational target**, not the mean, and it argues for asymmetric loss functions and quantile forecasting rather than mean-squared error.

### Characteristic confounders

Bubbles on the optical window read as high DO. Fouling reads as low DO. A sensor sitting in a stagnant pocket reads local depletion that is not representative. Multi-depth deployment matters wherever stratification is possible.
