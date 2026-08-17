---
id: sig-spike
title: "Spike / Impulse"
type: signature
chapter: signatures
order: 2
summary: "A single sample or a very few samples far from the local level, with immediate return. Usually not real."
confidence: typical
sources: [usgs-tm1d3]
---

**Shape.** One to a handful of samples deviate sharply, then the series returns to where it was. No persistent change.

### Prior: most isolated spikes are artifacts

```figure
name: sig-spike
caption: Isolated samples far from the local level, with immediate return. Usually an artifact — but flag rather than delete, because real transients look like this too.
```

For most water-quality parameters, real physical processes have inertia. Water bodies do not change dissolved oxygen by 4 mg/L for 30 seconds and then change back. So the default hypothesis for an isolated spike is instrumentation.

**But the exceptions matter enormously**, and blanket spike removal is one of the most damaging preprocessing habits in this field. Real, genuinely short-lived events include pressure transients, bubble-driven physical events, brief slug discharges, and passing debris. **A filter that deletes all spikes deletes the events you built the system to detect.** Flag, do not delete — see [Deleting the Events You Wanted](#pit-overfiltering).

### Cause by parameter

| Parameter | Direction | Most likely cause |
|---|---|---|
| Dissolved oxygen (optical) | up | **Air bubble on the sensing face** — the classic |
| Turbidity | up | Bubble, wiper pass, or a passing particle/debris |
| Turbidity | up, repeating exactly on a fixed interval | **Wiper cycle artifact** |
| pH | either | Electrical noise, ground loop, or a loose connector |
| Conductivity | down | Air entrapment in the cell |
| Pressure | up then damped oscillation | **Real: water hammer**, see [Pressure Transient](#sig-pressure-transient) |
| Level, ultrasonic | up | Foam or a false echo |
| Any channel | either, and identical timing across channels | **Power event or telemetry corruption** — check all channels together |

### The single best discriminator

**Does the spike appear on multiple sensors at the same timestamp?**

- **One channel only** — sensor or local artifact.
- **All channels simultaneously** — a shared cause: power, logger, telemetry, or grounding. Note this is an *instrument* conclusion, not an environmental one.
- **A physically coherent subset** — for example DO up while turbidity is also up and temperature is flat: consistent with entrained air affecting both optical sensors. This is the interesting case and it is genuinely informative.

### Practical handling

Use a robust local outlier statistic — median absolute deviation over a rolling window, or a Hampel filter — rather than a global z-score, which will be dominated by real event periods. Set the window to the physical response time of the parameter, and **write the flag to a separate quality channel** rather than modifying the value.
