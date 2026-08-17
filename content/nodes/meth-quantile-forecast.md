---
id: meth-quantile-forecast
title: "Probabilistic and Quantile Forecasting"
type: method
chapter: methods
order: 8
summary: "Report a distribution, not a number. Uncertainty in water data is large, heteroscedastic, and decision-relevant."
confidence: typical
sources: []
---

**Why a point forecast is inadequate here.** Water prediction uncertainty is large, varies enormously with conditions, and is exactly what the operational decision depends on. "Dawn DO will be 3.2 mg/L" supports no decision. "There is a 30 percent chance dawn DO falls below 3.0" supports one immediately.

### Heteroscedasticity is the norm, not an exception

Uncertainty is systematically larger:

- **During events** — storms, upsets, blooms — because the dynamics are faster and less well sampled.
- **When sensors are degraded** — late in a service interval, in high turbidity for UV nitrate, in foam for ultrasonic level.
- **At longer horizons**, obviously, but often non-linearly so.
- **In unusual conditions** the model has seen little of.

A constant prediction interval is therefore wrong everywhere: too wide in quiet periods, dangerously too narrow during events. Since events are what you care about, a constant interval understates risk exactly when it matters.

### Methods

**Quantile regression.** Fit several quantiles directly with pinball loss. Gradient boosting implementations support this natively. Simple and effective, though quantiles can cross and may need post-hoc sorting.

**Conformal prediction.** Wraps any point predictor and produces intervals with finite-sample coverage guarantees under exchangeability. Adaptive variants handle time-series drift and heteroscedasticity. Attractive because it is model-agnostic and the guarantee is honest.

**Bayesian / ensemble methods.** Gaussian processes, Bayesian neural networks, deep ensembles, or simply an ensemble of models trained on different periods. Ensembles are the cheapest reasonable option and usually the most robust.

**State-space models.** Kalman filters and their nonlinear variants propagate uncertainty naturally and **widen intervals across data gaps** — exactly the right behaviour when telemetry drops out during a storm. See [State-Space and Kalman Filtering](#meth-state-space).

### Validate calibration, not just sharpness

A 90 percent interval should contain the truth 90 percent of the time. Check it, and check it **conditionally** — by season, by flow band, by event versus baseline. A model that is well calibrated on average and badly calibrated during events is worse than useless, because it is confident precisely when it should not be.

Report both calibration (coverage) and sharpness (interval width). Wide intervals are trivially well calibrated; the goal is the narrowest intervals that maintain coverage.
