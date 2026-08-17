---
id: sig-ramp-recession
title: "Ramp and Recession"
type: signature
chapter: signatures
order: 12
summary: "A fast rise followed by a slow decay. The universal shape of a pulse passing through a system with storage."
confidence: established
sources: [usgs-wsc-turbidity, usgs-tm1d5]
---

**Shape.** A relatively rapid rise to a peak, then a slower, usually approximately exponential decay back towards baseline. Asymmetric — the fall takes longer than the rise.

This is the most common *event* shape in water data, and its asymmetry is physically meaningful rather than incidental.

### Why it is asymmetric

```figure
name: sig-ramp
caption: Fast rise driven by an input, slow recession governed by drainage through storage. The recession constant is a real physical property of the system, stable enough to be diagnostic.
```

The rise is driven by an **input**, which is fast: rain falls, a valve opens, a tank discharges. The fall is governed by **depletion and dilution through storage**, which is slow: the catchment drains, the plume disperses, the reactor washes out. Input and relaxation are different processes with different time constants, so the shape is asymmetric.

### What the recession constant tells you

Fitting an exponential decay to the falling limb gives a time constant that is a genuine physical property of the system, and it is stable enough to be diagnostic:

- **In a catchment**, the recession constant reflects storage and drainage characteristics — geology, soil depth, groundwater contribution. A **change in the recession constant** between comparable events is a real signal about the catchment's state, not noise.
- **In a reactor or tank**, the recession approximates the hydraulic residence time, so the recession constant estimates it directly from operational data — often more reliably than a nameplate figure.
- **In a distribution network**, chlorine residual decay along a path follows this form, and the decay constant integrates the pipe's oxidant demand.

### The event-phase feature set

Because the rising and falling limbs behave differently — see [Hysteresis Loop](#sig-hysteresis) — a model needs to know which limb it is on. The minimal useful set:

- `d(driver)/dt` sign and magnitude
- hours since event onset
- ratio of current value to the event peak so far
- cumulative event volume or load to date

### Distinguishing it from a step

A [step change](#sig-step-change) does **not** return to baseline; a ramp-recession does. If you are unsure, extend the window. Many apparent steps resolve into slow recessions once you look at a long enough span, and many apparent recessions turn out to be steps with a slow sensor. The timescale of the parameter's own physical response is the guide.
