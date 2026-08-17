---
id: pit-temporal-leakage
title: "Random Splits and Temporal Leakage"
type: pitfall
chapter: pitfalls
order: 6
summary: "Randomly splitting autocorrelated time series lets the model interpolate between neighbours and report a fantasy score."
confidence: established
sources: []
---

**The failure.** Water time series are heavily autocorrelated — consecutive 15-minute samples are nearly identical. A random train/test split puts a sample's immediate neighbours in the training set. The model then does not need to learn dynamics; it interpolates. Reported accuracy is excellent and completely uninformative about deployment.

This is the most common methodological error in published water-quality machine learning, and it is easy to spot: a very high R-squared on a noisy environmental variable at high temporal resolution is a red flag before anything else is examined.

### The correct splits

**Blocked temporal split.** Train on the earliest period, validate on the next, test on the last. This is the minimum acceptable standard.

**Purged and embargoed split.** Insert a gap between train and test at least as long as the autocorrelation length of the series, so residual correlation cannot leak across the boundary. For 15-minute water data with multi-hour autocorrelation, that gap should be at least a day.

**Rolling-origin evaluation.** Repeatedly train up to time t and test on t+1 to t+h, advancing t. This is the closest analogue to operational use and gives an error distribution rather than a single number, which is more honest and more useful.

**Leave-one-event-out.** For event prediction, hold out entire events. Splitting within an event lets the model see the peak it is meant to forecast.

### Other leakage routes specific to this domain

- **Imputed values spanning the split boundary.** Interpolation across a gap that straddles train and test copies test information into training. Impute within folds, never before splitting.
- **Scaling parameters fitted on the whole dataset.** Means, standard deviations, and quantiles must be computed on training data only.
- **Post-hoc corrected data.** Published water-quality records are often drift-corrected retroactively using information from the *following* service visit. A "real-time" model trained on such data has seen the future. This is a subtle and widespread problem when using published agency records to build operational models — the corrections are exactly what you would not have had at the time.
- **Target-derived features.** Rolling means of the target that include the target sample itself.

### The sanity check

If your model predicts a noisy environmental variable hours ahead with very high accuracy, assume leakage and go looking for it. Being right about this suspicion far more often than not is a reasonable prior.
