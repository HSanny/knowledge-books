---
id: pit-imbalance
title: "Metric Illusion Under Class Imbalance"
type: pitfall
chapter: pitfalls
order: 7
summary: "Rare-event detection with accuracy or ROC-AUC produces excellent numbers for useless models."
confidence: established
sources: []
---

**The failure.** Overflows, bursts, bloom crashes, and toxic shocks are rare — often well under one percent of samples. A model predicting "no event" always achieves over 99 percent accuracy and is worthless. Everyone knows this about accuracy; fewer people apply the same scepticism to ROC-AUC, which is also misleading under heavy imbalance because the false-positive rate is computed against an enormous negative class and stays small even when the absolute number of false alarms is operationally intolerable.

### Use instead

- **Precision-recall curves and average precision.** The baseline is the positive class prevalence, which keeps the difficulty visible.
- **Precision at a fixed recall**, chosen to match what operations require: "at 80 percent recall, what fraction of alarms are real".
- **Alarms per week at the chosen threshold.** This is the number operators actually care about, and it converts an abstract metric into an operational one immediately.
- **Detection latency.** For events with duration, detecting the event at all is not enough — detecting it early is the point. Report time-to-detection, not just whether it was detected.

### Event-based rather than sample-based scoring

Sample-level scoring is misleading for events with duration. A model that flags 3 samples of a 200-sample overflow has detected the overflow — a sample-level recall of 1.5 percent misrepresents that completely. Conversely, a model that flags 200 scattered samples across a quiet month has raised a continuous nuisance alarm, and sample-level precision understates how bad that is.

**Score at the event level:** was each true event detected, how quickly, and how many distinct false alarm episodes occurred. Contiguous flagged samples count as one alarm.

### The threshold is an operational decision, not a modelling one

The right threshold depends on the cost of a missed event versus the cost of a false alarm, and those costs are wildly asymmetric in water. A missed fish kill costs an entire crop; a false alarm costs someone checking a sensor. Present the full precision-recall trade-off and let operations choose, rather than reporting a single F1 at 0.5 as if the model had made that decision.

### Related

Threshold-shaped harm also implies a threshold-shaped loss function during training, not just during evaluation. See [Asymmetric Loss for Threshold Events](#meth-asymmetric-loss).
