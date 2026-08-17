---
id: meth-state-space
title: "State-Space Models and Kalman Filtering"
type: method
chapter: methods
order: 9
summary: "Separate true state from measurement error, handle gaps honestly, and fuse sensors. Underused in water work."
confidence: established
sources: []
---

**Why it fits this domain so well.** State-space models formalise exactly the distinction this book opens with: there is a **true physical state**, and there is a **noisy, biased measurement** of it. The filter estimates the former from the latter, given models of how the state evolves and how the measurement relates to it.

That is precisely the structure of the water sensing problem.

### What you get

**Explicit separation of process noise and measurement noise.** You can encode that conductivity is measured well and pH poorly, and the filter weights them accordingly. This is a far more honest treatment than feeding both into a regression as equals.

**Correct handling of gaps.** With no observation, the filter propagates the state forward using the process model and **widens its uncertainty**. When data returns, it updates. No imputation, no fabricated values, and an uncertainty estimate that correctly reflects the gap. Given how gap-prone water data is, this alone justifies the approach. See [Data Gap / Dropout](#sig-dropout).

**Irregular sampling handled naturally**, since the time step can vary between updates. Water datasets from multiple sources rarely share a sampling grid.

**Sensor fusion.** Multiple sensors measuring related quantities — several depths, a redundant pair, a continuous sensor plus occasional laboratory samples — are combined in a principled way. **The lab-sample-as-occasional-observation pattern is particularly valuable**: a high-frequency drifting sensor plus infrequent accurate grab samples is a textbook fusion problem, and the filter will estimate the drift.

**Drift as a state.** Augment the state vector with a slowly varying sensor bias and the filter will estimate and remove it online, using the physical coupling with other channels as the constraint. This is [fouling correction](#meth-drift-correction) done continuously rather than at service visits.

### Variants

Linear Gaussian problems use the standard Kalman filter. Nonlinear dynamics need the extended or unscented variants; strongly nonlinear or non-Gaussian problems need a particle filter. Structural time series formulations (level, trend, multiple seasonal components, regression effects) are a good fit for the [five-component decomposition](#start-signal-anatomy) and are available in accessible libraries.

### The practical cost

You must specify the process and measurement models, which requires thinking about the physics. That is real work, and it is also the reason the resulting model degrades gracefully and remains interpretable when a black-box model would simply fail.
