---
id: pit-maintenance-leak
title: "Learning the Maintenance Schedule"
type: pitfall
chapter: pitfalls
order: 1
summary: "Uncorrected fouling drift makes the technician's calendar the strongest signal in your data."
confidence: typical
sources: [usgs-tm1d3]
---

**The failure.** Fouling produces a slow drift that resets at each service visit. If that drift is not corrected, the resulting sawtooth is a large, highly regular, highly predictable pattern — often larger than the environmental variability you are trying to model. Gradient boosting and neural networks find it immediately and exploit it, because it is the easiest structure in the data.

**How it shows up.** Excellent validation performance, then poor deployment performance. Feature importance dominated by date-derived or index-like features. A model whose errors spike right after each site visit — because it learned to expect continued drift and the drift was just reset.

**Worse still,** it is self-fulfilling in the short term. The model predicts the sawtooth accurately, so metrics look good, and the failure is invisible until the service interval changes, a wiper is installed, or a technician goes on leave.

### The fix

1. **Correct the record first.** Apply the established fouling and drift corrections, distributing the observed correction across each service interval, before any modelling. This is the standard published procedure and it exists precisely because of this problem.
2. **Then add instrument state as explicit features** — days-since-cleaning, days-since-calibration, wiper cycle count, sensor cap age. Adding these lets the model represent any residual instrument effect **explicitly and separably**, rather than smearing it into the environmental terms.
3. **Validate on service-aligned splits.** Hold out whole service intervals rather than random points, so a model that has learned the drift pattern cannot use in-interval neighbours to cheat.
4. **Inspect the error-versus-days-since-service curve.** If model error has structure against that variable, instrument effects are still in the model. This single diagnostic plot catches the problem faster than anything else.

### The general principle

Any variable that is a function of **human operational scheduling** rather than of the physical system is a leakage risk. Maintenance dates, sampling campaigns, shift patterns, and reporting deadlines all qualify. They are legitimate as **explicit covariates**; they are dangerous when they leak in implicitly through an uncorrected artifact.
