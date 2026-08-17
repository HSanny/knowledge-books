---
id: meth-drift-correction
title: "Fouling and Drift Correction"
type: method
chapter: methods
order: 3
summary: "The standard procedure for turning a fouled record into a usable one, with an honest uncertainty band."
confidence: established
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

**When to apply.** Before any modelling, on any record from a deployed sensor with a service history. This is not optional preprocessing — it is the difference between modelling the water and modelling the maintenance schedule.

### The two corrections

The established approach separates two distinct effects measured at each service visit:

**Fouling correction.** Read the sensor as found (dirty), clean it, read it again in the same water. The difference is the fouling error at that moment. Distribute that correction backwards across the preceding interval, since fouling accumulated gradually.

**Calibration drift correction.** After cleaning, read the sensor in a known standard. The difference from the standard is the calibration drift. Distribute that correction backwards across the interval too.

Both corrections are typically distributed **in proportion to elapsed time** across the interval, which assumes linear accumulation. For fouling this is an approximation — biofilm growth is closer to exponential — and where the fouling error is large, a non-linear distribution weighted towards the end of the interval is more defensible.

### The uncertainty that comes with it

The correction magnitude at each visit tells you how wrong the data was just before that visit. That gives an **uncertainty band that grows within each service interval and resets at each visit**. Carrying that band forward is the honest treatment, and it has a direct modelling consequence: observations just before a service visit deserve **lower weight** than observations just after.

Most pipelines discard this information and treat all observations as equally reliable, which is both wrong and easily fixed.

### Data rating

Agency practice assigns qualitative ratings — excellent, good, fair, poor — based on the combined magnitude of the corrections applied, with parameter-specific thresholds. The scheme's details are less important than the practice: **carry a per-observation quality score through to the model as a sample weight.**

### What to record at every service visit

At minimum: timestamp, as-found reading, post-cleaning reading, standard value, post-calibration reading, electrode slope where applicable, sensor serial number, and any parts replaced. This is a small amount of data that unlocks all of the above, and it is very commonly recorded on paper and never digitised.
