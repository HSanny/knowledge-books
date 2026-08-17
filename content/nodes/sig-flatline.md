---
id: sig-flatline
title: "Flatline / Loss of Variance"
type: signature
chapter: signatures
order: 6
summary: "The value stops changing, or its natural variability disappears. Almost always a fault, and easily missed by threshold alarms."
confidence: established
sources: [usgs-tm1d3]
---

**Shape.** Either a literally constant value, or — more insidiously — a series that still moves but has lost its normal noise and cycling.

### Why it evades detection

Threshold alarms check whether a value is out of range. A flatlined sensor is usually reporting a **perfectly plausible in-range value**, so no alarm fires. A sensor stuck at 7.8 mg/L DO will pass every range check indefinitely while telling you nothing. Detection requires monitoring **variance**, not level.

The practical check: a rolling standard deviation, or the count of distinct values in a window. Both are trivial to compute and neither is typically implemented.

### The two forms

```figure
name: sig-flatline
caption: The dangerous form is the lower panel: pH has lost its diel amplitude while DO still cycles. The electrode is dead in service and will still pass a bench buffer check.
```

**Hard flatline** — bit-identical repeated values. Causes: the logger is holding the last good value after losing communication with the sensor; a frozen analogue-to-digital converter; a controller configured to hold on fault; a completely dead sensor.

**Soft flatline / loss of variance** — the series still moves but its amplitude has collapsed. This is the more dangerous form because it is invisible to both threshold and repeated-value checks, and it corresponds to a **real and common physical degradation**:

- A pH electrode with a fouled reference junction responds sluggishly and loses diel amplitude.
- A membrane DO sensor with a fouled or thickened membrane damps out.
- A pressure transducer on a blocked impulse line reports a damped, smoothed version of reality.
- An ultrasonic level sensor averaging over a longer window to cope with a poor echo.

### The best diagnostic: expected amplitude

Most water parameters have a **characteristic diel amplitude** at a given site and season. When that amplitude collapses while the amplitude of a coupled parameter is preserved, the sensor has failed.

The canonical example: **DO still swings, pH has flattened**. Photosynthesis is clearly still running, since DO is cycling, so pH must be cycling too. It is not. The pH electrode is dead in service even though it will still respond to buffers on the bench.

### Modelling notes

A flatlined segment is worse than a gap. A gap is honest; a flatline is confidently wrong and will be treated by a model as strong evidence of stability. **Detect and mask flatlines before training**, and prefer explicit missingness to fabricated stability.
