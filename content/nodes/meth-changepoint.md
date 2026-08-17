---
id: meth-changepoint
title: "Change-Point and Breakpoint Detection"
type: method
chapter: methods
order: 4
summary: "Find where the regime changed. Well-matched to steps, and to the ORP breakpoints that drive real energy savings."
confidence: established
sources: [ysi-orp]
---

**The problem it solves.** Locating times at which the statistical properties of a series changed — the mean, the variance, or the slope. This maps directly onto [step changes](#sig-step-change), calibration events, regime shifts, and the ORP breakpoints in treatment control.

### Methods worth knowing

**CUSUM.** Accumulates deviations from a reference and signals when the accumulation exceeds a threshold. Simple, online, well understood, and effective for detecting small persistent shifts — which is exactly the drift-detection problem. Its parameters (reference value and decision interval) map onto "smallest shift worth detecting" and "acceptable false alarm rate", which makes them easy to set from operational requirements.

**Bayesian online change-point detection.** Maintains a distribution over run length since the last change. Gives probabilistic output and handles multiple change points naturally. Good when you want a confidence rather than a binary flag.

**PELT and binary segmentation.** Offline, optimal or near-optimal partitioning of a series into segments. Best for retrospective work — auditing a historical record for undocumented instrument changes, for example, which is one of the most useful applications in this domain.

**Derivative-based breakpoint detection.** For the ORP knee and valley, the change is in the **slope**, not the level. Smooth with a Savitzky-Golay filter — which estimates a smoothed derivative in one step — then detect extrema or zero crossings in the derivative. This is the standard approach in practice and works well provided the smoothing window is matched to the process timescale.

### The high-value application

Detecting the **nitrate knee** (denitrification complete) and the **ammonia valley** (nitrification complete) in real time lets a plant stop aerating or mixing as soon as the reaction finishes rather than running a fixed timer. The payoff is measured directly in blower energy, which is typically the largest single electricity consumer at a treatment plant.

The practical difficulties are real: ORP is noisy, the breakpoints are sometimes subtle or absent under low load, and the values are site-specific. Detection thresholds must be tuned per plant, and the system needs a fallback timer for cycles where no breakpoint is found.

### Practical cautions

Change-point methods will faithfully find your calibration events, sensor swaps, and unit changes. That is useful for auditing but it means **you must reconcile detections against the maintenance log** before interpreting any of them as process events. A detector that keeps rediscovering the service schedule is reporting metadata.
