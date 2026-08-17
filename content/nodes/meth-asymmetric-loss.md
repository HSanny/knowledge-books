---
id: meth-asymmetric-loss
title: "Asymmetric Loss for Threshold Events"
type: method
chapter: methods
order: 7
summary: "Harm in water is threshold-shaped and one-sided. Symmetric loss functions optimise for the wrong thing."
confidence: typical
sources: []
---

**The problem with RMSE.** Mean squared error treats over- and under-prediction as equally bad and weights all regions of the range equally. Neither assumption holds in water.

Consider forecasting the dawn DO minimum in an aquaculture pond. Predicting 5.0 when the truth is 6.0 costs an unnecessary night of aeration — a few dollars of electricity. Predicting 4.0 when the truth is 2.5 costs the crop. **The errors are the same magnitude and differ in consequence by four orders of magnitude.** A model trained on RMSE is indifferent between them.

Worse, RMSE is dominated by the bulk of the data, which is the comfortable range nobody cares about. The model spends its capacity getting 8 mg/L right.

### Approaches

**Quantile regression / pinball loss.** Predict a low quantile — the 10th percentile of the dawn minimum, say — rather than the mean. The pinball loss is inherently asymmetric and the quantile choice directly encodes risk tolerance. This is usually the cleanest and most defensible option, and it delivers a prediction interval as a by-product.

**Explicit cost-weighted loss.** Weight errors by a function reflecting actual consequence: heavier penalty for under-prediction, and heavier penalty near the critical threshold. Requires eliciting costs, which is uncomfortable but clarifying — the discussion itself usually improves the project.

**Reframe as classification.** "Will the dawn minimum fall below 3 mg/L?" is often the real question. Classification gives a calibrated probability that maps directly onto an operational decision, and it sidesteps the pointlessness of precise regression in the safe range.

**Train on the tail.** Weight or oversample the low-DO periods so the model's capacity is spent where the decisions are.

### Evaluate the same way you trained

Reporting RMSE for a model trained on pinball loss is incoherent and common. Report metrics that reflect the decision: recall of threshold breaches at an acceptable false-alarm rate, expected cost, or calibration of the predicted quantile.

### The general lesson

**Elicit the decision before choosing the loss.** In water, the decision is nearly always "do I intervene", the intervention has a modest and known cost, and the failure has a large and asymmetric cost. That structure argues for probabilistic threshold forecasts far more often than for point predictions, and yet point predictions remain the default.
