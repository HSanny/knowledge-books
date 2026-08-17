---
id: meth-saturation-transform
title: "Percent Saturation Transform"
type: method
chapter: methods
order: 1
summary: "Divide out the physics before modelling the biology. The highest-value single transform in this book."
confidence: established
sources: [usgs-a6-do]
---

**What it does.** Convert dissolved oxygen from mg/L to percent of atmospheric saturation, using temperature, salinity, and barometric pressure. Saturation concentration is a known function of those three; percent saturation is the measured value divided by it.

**Why it matters.** A large fraction of the variance in a raw DO series is pure solubility physics — water warms, oxygen solubility drops, DO falls. That component is exactly computable and contains no biological information. Removing it leaves the **metabolic residual**, which is what you actually wanted to model.

Concretely: a DO drop from 9 to 7 mg/L across an afternoon may be entirely solubility, in which case percent saturation is flat and nothing biological happened. Or it may be respiration, in which case percent saturation falls too. **The raw channel cannot distinguish these; the transform does it for free.**

```figure
name: saturation
caption: The same afternoon, two ways. In mg/L it looks like a biological event; as percent saturation it is flat, because the whole change was solubility physics.
```

### Interpretation of the transformed series

- **Around 100 percent** — at equilibrium with the atmosphere. Gas exchange dominates.
- **Above 100 percent** — net production exceeds gas exchange. Photosynthesis, or physical bubble entrainment below a weir or diffuser.
- **Below 100 percent** — net consumption exceeds resupply. Respiration, decomposition, chemical oxygen demand, or a groundwater or hypolimnetic source.

### Do not omit salinity or barometric pressure

Full seawater holds roughly 20 percent less oxygen than fresh water at the same temperature, so an unsalinity-corrected saturation in brackish water is systematically wrong. Barometric pressure varies enough with weather and altitude to matter, and at altitude the error is large and constant, which makes it particularly easy to miss.

### The general principle

This is the template for physics-informed feature engineering throughout this book: **where a deterministic relationship is known, apply it and model the residual.** The other clear instances are:

- Un-ionised ammonia fraction from total ammonia, pH, and temperature — see [Ammonium and Ammonia](#param-ammonium).
- Specific conductance from raw conductivity and temperature.
- Load from concentration and flow.
- Un-ionised H2S fraction from total sulphide and pH.

Each of these replaces something a model would have to learn imperfectly from noisy data with something computed exactly, freeing capacity for the part that is genuinely unknown. In practice this consistently outperforms adding model capacity.
