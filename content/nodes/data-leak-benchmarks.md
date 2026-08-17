---
id: data-leak-benchmarks
title: "BattLeDIM and LeakDB — Leak Detection Benchmarks"
type: dataset
chapter: datasets
order: 7
summary: "Labelled leak scenarios on simulated networks. The standard reference problems for leakage diagnosis."
confidence: established
sources: [battledim, leakdb]
---

**BattLeDIM** — the Battle of the Leakage Detection and Isolation Methods. A realistic simulated water distribution network (L-Town) with a full year of SCADA data — pressures, flows, and demands — containing **labelled leak events** of varying size and onset behaviour, including both abrupt bursts and slowly incipient leaks. Published openly with the network model.

**LeakDB** — a large benchmark of simulated leakage scenarios, designed to give a statistically meaningful test set rather than a handful of cases. Hundreds of scenarios with varying leak locations, sizes, and network conditions.

### Why both matter

Leak detection is a problem where methods are easy to overfit to a single network. A method that localises well on one topology with one sensor layout may fail entirely on another. **A benchmark with many scenarios is the only way to make a credible generalisation claim.**

### What they let you test

- **Detection** — is there a leak.
- **Localisation** — where is it. This is much harder and is fundamentally limited by sensor placement.
- **Quantification** — how large.
- **Incipient versus abrupt onset.** BattLeDIM specifically includes slowly developing leaks, which are the realistic and difficult case and are missed entirely by step-detection methods.

### The honest lesson from these benchmarks

**Sensor coverage sets the ceiling.** In a sparsely instrumented network, no method localises to a pipe. Published results consistently show that method choice matters less than instrumentation density and placement. If a utility wants better localisation, the answer is usually more pressure sensors in the right places, and that answer is more useful to them than a better algorithm.

### Caveat

These are **simulated** data. Real networks have sensor noise, drift, communication failures, unmodelled demands, and undocumented network changes that simulations understate. Good benchmark performance is necessary but far from sufficient.
