---
id: sig-dropout
title: "Data Gap / Dropout"
type: signature
chapter: signatures
order: 11
summary: "Missing data. Rarely missing at random, which is what makes naive imputation dangerous."
confidence: typical
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

**Shape.** Absent samples — either explicit nulls or, worse, silently skipped timestamps in an irregular series.

### The critical property: gaps are not random

```figure
name: sig-dropout
caption: Linear interpolation across a storm gap replaces a real excursion with a smooth ramp. Do that across a training set and the model learns that peaks are modest.
```

Data goes missing for reasons that **correlate with conditions**, which means the missingness itself carries information and imputation introduces bias:

- **Storms** cause power failures, telemetry loss, debris damage, and sensor burial. Gaps cluster in high-flow events.
- **Extreme values** trigger out-of-range rejection by QA rules, deleting real extremes.
- **Cold weather** freezes sensors and depletes batteries.
- **Site visits** produce short gaps during servicing, so gaps cluster at the exact timestamps where drift resets occur.
- **Fouling** produces failed readings that are dropped.

Every one of those correlates with an interesting condition. So a model trained on gap-filled data has been trained to believe that storms are quieter than they are.

### The specific harm from naive imputation

**Linear interpolation across a storm gap** draws a straight line through the event peak, replacing a real excursion with a smooth ramp. Do that across a training set and the model learns that peaks are modest.

**Forward fill** creates a synthetic [flatline](#sig-flatline) that the model reads as strong evidence of stability.

**Mean imputation** pulls every gap towards the centre of the distribution, shrinking apparent variance and biasing every downstream uncertainty estimate low.

### Better practice

1. **Keep an explicit missingness indicator** as a model feature. It is genuinely informative — the fact that data is missing predicts that conditions were extreme.
2. **Prefer models that handle missingness natively** — state-space and Kalman formulations propagate uncertainty through gaps correctly and widen their intervals, which is exactly the honest behaviour.
3. **If imputing, impute from a covariate, not from the gap's own neighbours.** Turbidity during a gap is better estimated from discharge than from interpolation between the values either side.
4. **Never evaluate on imputed points.** Scoring a model on values you invented measures your imputation, not your model, and it will look excellent.

### Bookkeeping

Distinguish **absent** (no measurement) from **rejected** (measured but failed QA) from **zero** (a genuine measurement of nothing). Collapsing these into a single null is a common and irreversible loss of information, and rejected values in particular often turn out to be real extremes.
