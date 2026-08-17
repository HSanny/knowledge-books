---
id: meth-anomaly-detection
title: "Anomaly Detection Strategy"
type: method
chapter: methods
order: 5
summary: "Choose the method from the anomaly type. Point, contextual, and collective anomalies need different machinery."
confidence: typical
sources: [batadal]
---

**The first decision is which kind of anomaly you are looking for**, because the three kinds need genuinely different methods and conflating them is why so many detection projects underperform.

### Three types

**Point anomaly.** A single sample far from normal. Bubbles, electrical noise, telemetry corruption. Handled well by robust local statistics — a Hampel filter or rolling median absolute deviation. Cheap and effective. Note that most point anomalies in water data are artifacts, so this is largely a **data quality** tool rather than an event detector.

**Contextual anomaly.** A value that is normal in general but abnormal **in its context**. 4 mg/L DO is unremarkable — at 3 a.m. in a pond it is fine, at 3 p.m. under a bloom it is alarming. This is the most common genuinely interesting case in water. It requires a model of expected value given context (time of day, season, flow, temperature) and detection on the **residual**. Contextual anomalies are invisible to threshold alarms, which is why threshold alarms miss so much.

**Collective anomaly.** No individual sample is unusual but the **pattern** is. A slow bloom development, a developing bulking episode, a gradual leak. Needs sequence-level methods: sliding-window features, subsequence distance measures, or reconstruction error from a sequence autoencoder.

### The general recipe that works

1. **Model expected behaviour** given context, using the strongest available covariates.
2. **Compute residuals.**
3. **Monitor the residual distribution** — its level, its spread, and its multivariate structure.
4. **Alarm on residual behaviour**, not on raw values.

This handles all three types with one architecture and, crucially, it means that **known events do not generate alarms** — a storm is expected given rainfall, so it produces small residuals. That is exactly the behaviour operators want, and it is the main reason residual-based detection is trusted where raw-threshold detection is not.

### Evaluation

Score at the **event level**, report **alarms per week** at the operating threshold, and report **detection latency**. Do not report accuracy or ROC-AUC on heavily imbalanced event data. See [Metric Illusion Under Class Imbalance](#pit-imbalance).

### Benchmark before deploying

BATADAL provides labelled attack scenarios in a water distribution context and remains a reasonable standard reference for multivariate detection machinery. Validating on it costs little and tends to be sobering.
