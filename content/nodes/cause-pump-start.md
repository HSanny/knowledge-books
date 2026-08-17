---
id: cause-pump-start
title: "Pump Start, Stop, and Trip"
type: cause
chapter: causes
order: 10
summary: "A controlled hydraulic change with a fast transient at its leading edge. Trivially explainable if you log pump status, mystifying if you do not."
confidence: established
sources: [thingslog-transients]
---

A pump changes state. Everything hydraulic responds immediately, and several water-quality channels respond shortly afterwards.

### Fingerprint by pump action

| Action | Pressure | Flow | Fast transient |
|---|---|---|---|
| **Start (soft/VSD ramp)** | rises smoothly over seconds | rises smoothly | minimal |
| **Start (direct on-line)** | step up | step up | possible spike, especially against a closed valve |
| **Controlled stop** | falls smoothly | falls smoothly | minimal |
| **Trip (power loss)** | **sharp drop, then damped oscillation** | collapses | **severe** — see [Pressure Transient](#sig-pressure-transient) |
| **Check valve slam after trip** | large secondary spike | reverse then zero | severe |

### Water-quality consequences that follow

Pump operations are a leading cause of **turbidity events in pipes and wells**. The velocity change scours deposited sediment and sloughs biofilm from pipe walls. The turbidity rise arrives **after** the hydraulic change, delayed by travel time from the disturbed section to the sensor, which is why it often appears causally disconnected. In wells, starting a pump can draw in fines and produce a turbidity pulse that decays over minutes.

In distribution, pump changes alter flow direction and residence time, which changes chlorine residual at downstream points — again with a travel-time lag.

### Why this node matters more for what it rules out

Most of the confusing hydraulic signatures in operational data are pump events. **Logging pump run status, speed, and power draw converts a large class of unexplained anomalies into explained ones at essentially zero cost.** If you are building a detection system on hydraulic data without pump status, expect most of your alarms to be pump operations, and expect operators to stop trusting the system quickly.

### Modelling notes

Pump status is a **controller output**, so beware of using it naively as a predictor of the things the controller responds to — that is the [controller confound](#pit-controller-confound) in its clearest form. Its legitimate use is as an **explanatory covariate** that removes known operational variance so the residual can be examined for genuine faults.

Power draw deserves special mention: it carries information about pump condition and about system head that the status bit does not, and a drifting power-versus-flow relationship is an early indicator of impeller wear or a developing blockage.
