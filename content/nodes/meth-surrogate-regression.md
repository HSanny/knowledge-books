---
id: meth-surrogate-regression
title: "Surrogate Regression for Unmeasurable Parameters"
type: method
chapter: methods
order: 13
summary: "Estimate what you cannot measure continuously from what you can. The established way to get continuous concentration records."
confidence: established
sources: [usgs-tm1d5]
---

**The problem.** Many parameters of interest — suspended sediment, total phosphorus, bacteria, total organic carbon — have no practical continuous sensor. They are measured by laboratory analysis of discrete samples, at best weekly. Meanwhile turbidity, conductivity, and discharge are measured continuously.

**The solution.** Build a regression from the continuous surrogates to the laboratory-measured target, then apply it to the continuous record to produce a continuous estimate of the unmeasurable parameter. This is established agency practice with a published methodology, not an improvisation.

### The standard pairings

| Target | Usual surrogates |
|---|---|
| Suspended sediment concentration | turbidity, discharge |
| Total phosphorus | turbidity, discharge, season |
| Total organic carbon | fDOM, UV absorbance at 254 nm |
| Bacteria indicators | turbidity, discharge, temperature, season |
| Chloride | specific conductance |
| Nitrate | UV absorbance, corrected for turbidity and fDOM |

### Doing it properly

**Sample across the full range, especially the extremes.** A regression built from routine samples collected in convenient weather will be extrapolating during every storm — which is when most of the annual load is transported. **Event-targeted sampling is essential**, and it is the part most often skipped because it means going out in bad weather.

**Log-transform where appropriate.** These relationships are usually multiplicative, and errors are usually proportional. Fitting in log space is standard, and it requires a **bias correction** when back-transforming to the original units — the naive back-transform systematically under-estimates the mean.

**Check for and model non-constant variance.** Scatter typically grows with concentration.

**Test for hysteresis and seasonality.** If the relationship differs between rising and falling limbs, or between seasons, add those terms rather than averaging over them. See [Hysteresis Loop](#sig-hysteresis).

**Report the uncertainty and carry it forward.** The surrogate regression's prediction interval is part of the final answer, and it is frequently larger than any subsequent modelling error. Suppressing it produces a continuous record that looks far more certain than it is.

### The recurring caution

**The relationship is site-specific and can change over time.** Channel change after a flood, a shift in sediment source, or a change in the algal community can all alter it. Re-validate periodically with fresh samples, and treat a systematic shift in residuals as a signal that the relationship needs refitting rather than as model error. See [Assuming a Model Transfers Between Sites](#pit-station-transfer).
