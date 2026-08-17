---
id: meth-sequence-models
title: "Sequence Models: LSTM, TCN, and Transformers"
type: method
chapter: methods
order: 10
summary: "Powerful when you have long clean records and genuine nonlinear dynamics. Frequently not the constraint."
confidence: typical
sources: []
---

**Where they genuinely help.** Long-horizon dependencies, nonlinear interactions among many channels, and multi-step forecasting where errors compound. Rainfall-runoff modelling is the standout success in water: LSTM-based models have been shown to outperform calibrated conceptual hydrological models across large catchment samples, particularly in ungauged basins, because they learn transferable structure across sites.

**Where they usually do not.** Short records, few channels, strong known physics, or data dominated by instrument artifacts. In those cases a well-specified feature set plus gradient boosting matches or beats them at a fraction of the cost and with far better interpretability.

### Honest guidance on choosing

**Try gradient boosting on engineered features first.** It is a genuinely strong baseline on tabular time-series problems, trains in seconds, and its feature importances will teach you about your data. If a sequence model cannot beat it convincingly, the extra complexity is not earning its place.

**LSTM/GRU** — proven, handles variable-length sequences, good with moderate data. Still the sensible default recurrent choice for hydrological work.

**Temporal convolutional networks** — often train faster than recurrent models and handle long receptive fields well via dilated convolutions. Underrated for this domain.

**Transformers** — need substantial data. Their advantage on long-horizon forecasting over strong simple baselines has been contested in the general time-series literature, so treat claims with some caution and always benchmark against a naive seasonal baseline.

### Domain-specific cautions

- **Leakage is the dominant risk.** Autocorrelated data plus a flexible model plus a random split gives a spectacular and meaningless score. See [Random Splits and Temporal Leakage](#pit-temporal-leakage).
- **They will learn the maintenance schedule** if you leave it in. Flexible models are better at finding artifacts than at finding physics. See [Learning the Maintenance Schedule](#pit-maintenance-leak).
- **Encode known physics as features anyway.** Percent saturation, un-ionised fraction, load. A sequence model given these outperforms one asked to discover them, and it needs less data to do it.
- **Missing data needs explicit handling.** Naive imputation before a sequence model propagates fabricated values through the whole receptive field.

### Always report a naive baseline

Persistence ("tomorrow equals today") and seasonal naive ("this hour equals this hour yesterday") are strong on water data because of its autocorrelation and diel structure. A model that does not clearly beat them is not ready, and reporting them costs nothing.
