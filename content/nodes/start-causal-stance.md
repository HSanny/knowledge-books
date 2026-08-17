---
id: start-causal-stance
title: "The Causal Stance"
type: guide
chapter: start
order: 3
summary: "Why this book is indexed by cause rather than by parameter, and what that buys you when tuning a model."
confidence: typical
---

A correlation-only model of water data will work until the day the plant changes its operating regime, and then it will fail silently. This is not a hypothetical failure mode; it is the normal life cycle of water-utility ML projects.

The reason is that water sensor data is dense with **confounders that are themselves operational decisions**. Chlorine dose responds to turbidity. Aeration responds to dissolved oxygen. Pump scheduling responds to tank level, which responds to demand, which responds to temperature — which also independently drives dissolved oxygen. A model that learns `aeration_power to DO` has learned the controller's policy, not the water's physics, and it will invert the moment the setpoint changes.

### What the causal stance means in practice

**Ask what intervened, not what correlated.** For each strong feature, ask whether it is upstream of the target physically, or merely downstream of a shared controller. Features that are controller outputs deserve suspicion.

**Encode known mechanisms as structure, not as data to be discovered.** Henry's law fixes the oxygen-solubility-versus-temperature relationship exactly; see [Temperature–DO Solubility Coupling](#param-do). Do not spend model capacity relearning it from noisy data — compute percent saturation and let the model work on the residual, which is where the biology lives. This single transformation typically does more for DO forecasting than any architecture change.

**Treat events as regimes, not as outliers.** A storm is not a set of anomalous points to be clipped; it is a different dynamical regime with its own parameter relationships. Hysteresis in the turbidity–discharge relationship — the rising limb carries more sediment than the falling limb at the same flow — is a genuine physical loop, and a model without an event-phase feature cannot represent it. See [Hysteresis Loop](#sig-hysteresis).

**Keep instrument state as an explicit variable.** Days-since-calibration, days-since-cleaning, and wiper-cycle-count are legitimate model inputs. They let the model separate the instrument component from the environmental component instead of blending them.

The nodes in the [Causes & Events](#chapter-causes) chapter each list a *multi-parameter fingerprint*. That fingerprint is the testable content: if the cause is real, those other channels moved too, in that order, on that timescale. If they did not, look for a sensor explanation first.
