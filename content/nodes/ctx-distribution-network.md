---
id: ctx-distribution-network
title: "Distribution Networks (adjacent context)"
type: context
chapter: contexts
order: 13
summary: "Not a primary focus of this book, but it is where pressure signal analysis lives, so the pressure signatures are anchored here."
confidence: typical
sources: [thingslog-transients, epa-swtr, batadal]
---

Pressurised drinking-water distribution is included as an **adjacent context** because it is where the pressure and flow signature literature is richest, and those signatures transfer directly to pumped mains in wastewater and RAS.

**Pressure is a whole-network variable.** Unlike a water-quality parameter, which is local, pressure propagates. A change anywhere in a connected network is felt everywhere at the acoustic wave speed — roughly 1000-1400 m/s in a metallic pipe. That means:

- Pressure events are **near-simultaneous across sensors**, and the millisecond-scale arrival-time differences between gauges are how transient sources are localised.
- A pressure change seen at **only one** sensor is far more likely to be a local sensor fault or a local valve than a network event.

**The main signature families.** Slow diurnal variation follows demand, inverted relative to demand (high demand, low pressure). A sustained step down with an accompanying flow increase suggests a burst or a large opened offtake. A sustained step down with flow *unchanged* suggests a partially closed valve or a sensor shift. A sharp, oscillating, rapidly damped transient is water hammer from a pump trip or fast valve operation. See [Pressure Transient / Water Hammer](#sig-pressure-transient).

**Sampling rate is the binding constraint.** Transients complete in well under a second. At the common 15-minute logging interval they are entirely invisible; capturing them requires high-rate transient loggers, typically 100 Hz or faster. This is the clearest real-world case of [Aliasing and Sampling Rate](#pit-aliasing).
