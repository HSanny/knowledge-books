---
id: cause-main-break
title: "Main Break, Burst, and Leak"
type: cause
chapter: causes
order: 12
summary: "Loss of containment. The pressure-down-with-flow-up pair is the signature; slow leaks hide in the night-flow baseline instead."
confidence: typical
sources: [battledim, leakdb, batadal]
---

Water escapes the pipe. The detection problem splits sharply into two regimes with quite different signatures.

### Sudden burst

| Parameter | Signal |
|---|---|
| **Pressure** | step **down**, sustained, seen at multiple gauges with magnitude decreasing with distance |
| **Flow** | step **up** into the affected zone |
| **Turbidity** | rises after a delay, from disturbed sediment and from the velocity change |
| **Chlorine residual** | may fall, from intrusion and from disturbed biofilm |
| **Transient** | often a sharp initial transient at the moment of pipe failure |

**Pressure down and flow up simultaneously is the burst signature**, and it is what separates a burst from a pump stop (both down), a valve closure (pressure up on one side), or a sensor fault (one channel only).

The **spatial gradient of the pressure drop across multiple gauges** is what localises it: the drop is largest nearest the break. This is the basis of most model-based localisation, and it requires a calibrated hydraulic model plus time-synchronised pressure sensors.

### Slow background leakage

Far more water is lost this way, and it produces **no event at all** — no step, no transient. It appears as a gradual increase in **minimum night flow**, the flow into a district metering area during the small hours when legitimate consumption is lowest.

Minimum night flow is the workhorse metric for leakage in practice. The complications are real: legitimate night users (industry, hospitals, irrigation), seasonal variation, and pressure dependence — leakage rate rises with pressure, which is why pressure management reduces leakage even without repairing anything.

### Benchmarks worth knowing

The **BattLeDIM** dataset provides a realistic simulated network with labelled leak events over a full year, and **LeakDB** provides a large scenario set for leak diagnosis. **BATADAL** covers attack detection rather than leaks but exercises the same multivariate detection machinery. These are the standard reference problems, and validating a method on them before deploying on a real network is cheap and informative.

### Modelling notes

Sensor coverage sets the ceiling. In a sparsely instrumented network, localisation beyond "somewhere in this zone" is not achievable regardless of method, and reporting finer resolution than the sensor geometry supports is a common overclaim.
