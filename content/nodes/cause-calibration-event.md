---
id: cause-calibration-event
title: "Calibration and Maintenance Event"
type: cause
chapter: causes
order: 9
summary: "A human intervention that puts a discontinuity in the record. The most common cause of a step, and the easiest to rule out."
confidence: established
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

A technician visits, cleans the sensor, checks it against standards, adjusts it, and possibly replaces it. Every one of those actions can put a discontinuity in the data.

**Check the maintenance log first, always.** It costs nothing and resolves a large fraction of unexplained steps immediately. The frequency with which this step is skipped, and the amount of modelling effort subsequently wasted, is hard to overstate.

### What each action does to the record

| Action | Effect |
|---|---|
| **Cleaning** | step that undoes accumulated fouling drift — turbidity down, DO up, fluorescence up |
| **Calibration adjustment** | step of the size of the accumulated calibration drift, in either direction |
| **Sensor replacement** | step, plus a **change in noise character**, plus a possible change in response time |
| **Cap or membrane replacement** | step, plus restored response speed |
| **Repositioning or remounting** | step from a genuinely different measurement location; on level sensors, a datum shift |
| **Firmware or configuration change** | possible unit change, range change, or averaging change — often undocumented and silent |
| **Sensor removal for servicing** | a gap, often with spurious in-air readings at the edges |

### The in-air readings problem

Sensors pulled from the water continue to log. The resulting values — DO near saturation, conductivity near zero, turbidity erratic, level at the sensor's minimum — are physically impossible for the deployment and frequently survive into published datasets. **Screen for physically impossible combinations** rather than for individual out-of-range values, since each channel taken alone may look plausible.

### Modelling consequences

- **Never train across an uncorrected calibration step.** A model will treat it as a real transition and learn a nonexistent dynamic.
- **Carry days-since-calibration and days-since-cleaning as features.** They are legitimate and informative, and they let the model separate the instrument component from the environmental one.
- **Log the calibration values themselves** — the pre-adjustment reading in each standard, and the resulting slope and offset. The pre-adjustment error quantifies exactly how wrong the preceding interval was, and the trend in electrode slope is one of the best sensor-health indicators available.
- **A calibration event is not an anomaly to be detected.** It is metadata. Anomaly detectors that flag calibration steps are reporting a fact you already had in a spreadsheet.
