---
id: param-pressure
title: "Pressure"
type: parameter
chapter: parameters
order: 7
summary: "A whole-network variable that propagates at acoustic speed. Its diagnostic power lives almost entirely in the sampling rate you chose."
confidence: established
sources: [thingslog-transients, batadal, battledim]
---

| | |
|---|---|
| **Units** | bar, psi, kPa, or metres of head |
| **Typical sensor** | piezoresistive or strain-gauge transducer |
| **Accuracy** | commonly 0.1-0.5 percent of full scale |
| **Drift** | low, but **zero offset drift is the characteristic failure** |
| **Response time** | sub-millisecond for the transducer; the logger is the bottleneck |

### The property that makes pressure different

Every other parameter in this book is **local** — it describes the water at the sensor. Pressure is **global**: in a connected, filled, pressurised system, a disturbance anywhere propagates everywhere at the pressure wave speed, roughly 1000-1400 m/s in metallic pipe, slower in plastic.

Two consequences follow directly, and they are the basis of most pressure diagnostics:

1. **Real hydraulic events appear at multiple sensors nearly simultaneously.** A change seen at exactly one gauge, with neighbours flat, is much more likely to be a local sensor fault or a local valve than a network event.
2. **The small arrival-time differences between gauges encode location.** This is how transient-based leak and burst localisation works, and it requires time-synchronised high-rate logging.

### Reading a sudden jump

```figure
name: pressure-grid
caption: The four sign combinations. The flow channel, not the pressure trace, is what tells them apart — and a change at only one gauge points at the sensor.
```

This is the question that most often brings people to a pressure record. The candidate set, ranked by how commonly each is the answer:

| What you see | Most likely cause | Corroborating evidence |
|---|---|---|
| Sharp spike then rapid damped oscillation, over in under a second | **Water hammer** from pump trip or fast valve closure | seen at multiple gauges; pump status change; oscillation period relates to pipe length and wave speed |
| Step **up**, sustained, flow unchanged or down | Downstream valve closed, or a zone was isolated | valve/SCADA log; downstream pressure fell at the same instant |
| Step **up**, sustained, flow up | Pump started, or a booster came online, or PRV setpoint changed | pump run status; power draw |
| Step **down**, sustained, flow **up** | **Burst or main break**, or a large offtake opened | flow rise magnitude; night-flow baseline shift; turbidity rise from disturbed sediment |
| Step **down**, sustained, flow unchanged | Partially closed valve upstream, blockage, or **sensor zero shift** | neighbours flat implies sensor |
| Slow smooth diurnal rise and fall | Normal demand pattern (inverse to demand) | shape repeats daily |
| Drift to a constant with no noise at all | **Sensor failure or blocked impulse line** | see [Flatline](#sig-flatline) |

The decisive discriminator is almost always **the flow channel and the neighbouring gauges**, not the pressure trace alone.

### Water hammer specifically

A rapid change in velocity converts kinetic energy into a pressure wave. The classical Joukowsky relation gives the head rise for instantaneous closure as the wave speed times the velocity change divided by gravitational acceleration — which for a 1 m/s velocity change at 1200 m/s wave speed is on the order of 120 m of head, easily enough to exceed pipe rating. Common triggers: pump trip on power failure, rapid valve operation, check valve slam, and air pocket collapse.

### The sampling-rate trap

A transient lasts well under a second. Standard SCADA logging at 1-15 minutes **cannot see it** — at best it aliases into one anomalous sample that looks like noise. High-rate transient loggers (100 Hz and above) are a different instrument class. If your task is transient analysis and your data is 15-minute, the task is not solvable with that data, no matter the model. See [Aliasing and Sampling Rate](#pit-aliasing).
