---
id: meth-validation
title: "Validation Protocol for Water Models"
type: method
chapter: methods
order: 12
summary: "A checklist that catches the errors this chapter has been describing, in the order they bite."
confidence: established
sources: []
---

Run through this before believing any result.

### Splitting

- [ ] **Temporal split**, never random. Train on the earliest period, test on the latest.
- [ ] **Purge and embargo** a gap between train and test at least as long as the autocorrelation length — for 15-minute data, at least a day.
- [ ] **Whole events held out**, not samples within events.
- [ ] **Whole service intervals held out**, so residual instrument drift cannot leak.
- [ ] **Leave-one-site-out** if you intend to claim the method transfers between sites.
- [ ] **Rolling-origin evaluation** to get an error distribution rather than one number.

### Leakage audit

- [ ] Scaling, imputation, and feature statistics fitted on **training folds only**.
- [ ] No target-derived features that include the target sample.
- [ ] Not evaluating on imputed points.
- [ ] Aware whether the training data was **retrospectively drift-corrected** using future service visits. If so, an operational model has effectively seen the future.

### Baselines

- [ ] **Persistence** ("next equals current").
- [ ] **Seasonal naive** ("this hour equals this hour yesterday"). Strong on diel-dominated data.
- [ ] **Climatology** (the seasonal mean).
- [ ] A **simple regression** on the obvious drivers.

If the complex model does not clearly beat all four, it is not ready. Reporting these costs nothing and is skipped remarkably often.

### Metrics matched to the decision

- [ ] Not accuracy or ROC-AUC on imbalanced event data. Use **precision-recall**, precision at target recall, **alarms per week**, and **detection latency**.
- [ ] **Event-level scoring** for events with duration.
- [ ] Metrics reported **conditionally** — by season, by flow band, by event versus baseline. Aggregate metrics hide regime-specific failure.
- [ ] **Calibration checked** for probabilistic outputs, conditionally as well as marginally.

### Diagnostics that catch the domain-specific failures

- [ ] **Error versus days-since-service.** Structure here means instrument effects remain in the model.
- [ ] **Error versus flow, and versus event phase.** Structure here means missing event-state features.
- [ ] **Feature importance reviewed for actuators and controller outputs.** See [Learning the Controller](#pit-controller-confound).
- [ ] **Residual autocorrelation.** Strong remaining autocorrelation means predictable structure is unmodelled.
- [ ] **Performance on the most recent period specifically**, as a drift check.

### Before deployment

- [ ] A stated **re-validation date**.
- [ ] Monitoring of **input distributions**, which detects covariate shift without needing labels.
- [ ] A defined fallback behaviour when inputs are missing or out of range.
