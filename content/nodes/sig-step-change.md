---
id: sig-step-change
title: "Sudden Step Change"
type: signature
chapter: signatures
order: 1
summary: "An abrupt shift to a new level that persists. The most common signature and the most commonly misdiagnosed."
confidence: typical
sources: [usgs-tm1d3, thingslog-transients]
---

**Shape.** The series moves to a new level within one or a few samples and **stays there**. No return to the previous baseline.

This is where most diagnostic sessions start, and it is the signature with the highest ratio of instrument causes to environmental causes.

```figure
name: sig-step
caption: A step moves to a new level and stays there. No return to baseline — that is what separates it from a spike or a recession.
```

### The decision procedure

Ask these in order. The first three usually settle it.

**1. Did other channels move at the same instant?**

- **Yes, multiple channels** — almost certainly a real event. Water of different character arrived, or the system changed state.
- **No, this channel alone** — strongly suggests the sensor. Real water changes rarely move exactly one parameter.

**2. Is there a maintenance or operations record at that timestamp?**
Calibration, cleaning, sensor swap, firmware update, datum change, unit change, valve or pump operation. **Check this before anything else** — it resolves a large fraction of steps immediately and costs nothing.

**3. Is the step physically plausible in magnitude and direction?**
A pH step of 2 units in a buffered stream is not plausible. A conductivity doubling in an estuary on a flood tide is entirely plausible. Compare against the parameter's own historical distribution of first differences.

### Ranked causes by class

| Class | Cause | Distinguishing evidence |
|---|---|---|
| Instrument | **Calibration event** | timestamp matches service log; step size resembles the previous drift accumulated |
| Instrument | **Cleaning** | step in the direction that undoes fouling drift; see [Sawtooth](#sig-sawtooth) |
| Instrument | **Sensor replacement or reconfiguration** | metadata change; different noise floor after the step |
| Instrument | **Datum, unit, or range change** | ratio between old and new levels is a suspiciously round number |
| Environment | **Slug discharge / batch release** | conductivity plus pH plus temperature move together and later return |
| Environment | **Salinity intrusion, tidal** | periodic, correlated with tidal phase |
| Environment | **Mixing/turnover** | temperature profile collapses; DO drops; see [Turnover](#cause-turnover) |
| Hydraulic | **Valve operation, pump start/stop** | pressure and flow move together; visible at multiple gauges |
| Hydraulic | **Burst or main break** | pressure down and flow up simultaneously |

### The strongest single tell

```figure
name: sig-step-variance
caption: The most useful discriminator. A real environmental change alters the level while preserving the measurement's noise structure; a sensor swap or reconfiguration usually alters both.
```

**Compare the noise character before and after the step.** A real environmental change alters the level while preserving the measurement's noise structure. A sensor change, reconfiguration, or replacement usually alters **both level and noise character**. A step where the variance also changes is an instrument step until proven otherwise.
