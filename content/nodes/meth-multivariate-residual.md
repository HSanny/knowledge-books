---
id: meth-multivariate-residual
title: "Multivariate Residual Monitoring"
type: method
chapter: methods
order: 6
summary: "Model each channel from the others and watch the residuals. Detects and localises sensor faults in one step."
confidence: typical
sources: [batadal]
---

**The idea.** Build a model that reconstructs each channel from the others, exploiting the physical coupling between water parameters. Then monitor reconstruction error. A **single-channel** fault produces a large residual in that channel while the rest reconstruct normally — so the method **localises as well as detects**. A **real environmental event** produces either a coordinated shift the model absorbs, or residuals spread across many channels.

This is the statistical formalisation of the [Cross-Parameter Consistency Check](#meth-cross-parameter-check), and it scales to more channels than a hand-written rule table can.

### Implementations, roughly in order of complexity

**Principal component analysis with Q and T-squared statistics.** The classical multivariate statistical process control approach. Project onto the principal subspace; the Q statistic (squared prediction error) measures departure from the normal correlation structure, and T-squared measures unusual position within it. Well understood, cheap, interpretable, and often sufficient. Contribution plots identify which variable drove the alarm.

**Per-channel regression.** Fit a model for each channel given all the others. Direct, interpretable, and gives a natural per-channel residual. Slightly more work to maintain but easy to explain to operators.

**Autoencoder.** Learns a nonlinear low-dimensional representation; reconstruction error is the residual. Handles nonlinear coupling that PCA misses, at the cost of interpretability and of needing more data.

**Sequence models (LSTM or temporal convolutional autoencoders).** Reconstruct windows rather than points, so they capture temporal as well as cross-channel structure. Necessary for collective anomalies.

### Practical requirements

- **Train on verified-clean data.** If the training period contains fouling drift or an undetected fault, the model learns it as normal. Curating a clean training window is the main effort and is worth doing carefully.
- **Handle missing data explicitly.** Water data has gaps, and a naive reconstruction over an imputed gap will produce a spurious residual — or worse, suppress a real one.
- **Include context as inputs, not as channels to reconstruct.** Time of day, flow, and rainfall should condition the model rather than be reconstructed by it.
- **Recalibrate after operational changes.** See [Non-Stationarity](#pit-nonstationarity).

### What it will not do

It cannot detect a fault that is **consistent across all channels** — a shared power or timing problem, or a systematic calibration error applied to every sensor at once. And it will confidently flag genuinely novel environmental conditions as anomalies, which is correct behaviour but requires an operator to adjudicate.
