---
id: data-batadal
title: "BATADAL — Attack Detection Benchmark"
type: dataset
chapter: datasets
order: 6
summary: "Labelled cyber-physical attacks on a simulated water network. The reference problem for multivariate detection."
confidence: established
sources: [batadal]
---

**What it is.** The Battle of the Attack Detection Algorithms: a benchmark dataset from a competition on detecting cyber-physical attacks in a water distribution system. Data comes from a realistic simulation of the C-Town network, with SCADA readings — tank levels, flows, pressures, pump and valve states — over an extended period, containing **labelled attack episodes**.

**Why it is useful even if you do not care about cyber-security.** The detection problem is structurally identical to sensor fault detection and to process anomaly detection: multivariate, correlated, partly controlled, with rare labelled events and severe class imbalance. Whatever machinery you plan to deploy — PCA-based monitoring, autoencoders, sequence models — this is a cheap and honest place to test it.

**It is also sobering.** Published competition results showed that detection is hard, that false alarm rates matter enormously, and that simple well-tuned methods were competitive with complex ones. That is a useful calibration before you promise a utility a detection system.

### What the data contains

Multiple datasets: a training set without attacks (useful for the "train on clean data" requirement of residual monitoring), a training set with labelled attacks, and a test set. Hourly resolution, roughly 43 SCADA variables.

### Attack types represented

Manipulation of sensor readings, manipulation of actuator commands, and concealment where the attacker also falsifies the readings that would reveal the manipulation. **The concealment cases are the interesting ones**, because they defeat single-channel monitoring entirely and can only be caught by cross-channel physical consistency — which is precisely the [multivariate residual](#meth-multivariate-residual) argument.

### Companion benchmarks

For leak detection specifically, see [BattLeDIM and LeakDB](#data-leak-benchmarks), which address a different failure mode on similar network data.
