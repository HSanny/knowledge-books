---
id: sig-sawtooth
title: "Sawtooth / Maintenance Reset"
type: signature
chapter: signatures
order: 5
summary: "A repeated pattern of gradual drift punctuated by abrupt returns to baseline. Diagnostic of instrument drift, and dated by the service log."
confidence: established
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

**Shape.** Gradual drift in one direction, then an abrupt jump back towards the original level, repeating at roughly the service interval.

### This is close to a proof

```figure
name: sig-sawtooth
caption: Drift that resets on the technician's calendar. Environmental processes do not do this, which is why overlaying the maintenance log is the cheapest diagnosis available.
```

Environmental processes do not reset on a schedule that matches a technician's calendar. When drift resets at each site visit, the drift is instrumental. This makes the sawtooth the **most reliable single diagnosis in the whole book**, and the first pattern to look for when opening any long record.

Overlay the maintenance log on the time series before doing anything else. If the drift segments align with the intervals between visits, the attribution is settled.

### Two nested scales

**Coarse sawtooth** at the service interval — weeks to months — driven by fouling accumulation between cleanings and by calibration corrections applied at each visit.

**Fine sawtooth** at the wiper interval — 15 minutes to a few hours — on wiped optical sensors, from the small clean-versus-fouled discontinuity at each pass. Superimposed on the coarse pattern.

### What it tells you beyond the diagnosis

**The slope of each segment is the fouling rate**, and it is a genuinely useful derived quantity:

- Its **seasonal variation** maps biological productivity — fouling is faster in warm, productive periods, which is also when data quality matters most.
- A **step increase in fouling rate** with no seasonal explanation often means the wiper has failed or the copper guard is spent.
- The **magnitude of each reset** estimates the accumulated error just before service, which bounds the uncertainty of the data at the end of each interval. Data quality is therefore **not constant** across a record; it is worst just before each visit.

### Correction

The established procedure applies a correction distributed across the interval — the fouling correction is derived from the difference between the pre-cleaning and post-cleaning readings, and the calibration drift correction from the pre- and post-calibration readings, with each distributed over the affected period. Applied properly, the corrected record has the sawtooth removed and carries an uncertainty band that widens towards each service visit.

**Do not simply difference the series to remove the drift.** Differencing destroys the level information you need and turns the resets into large spurious spikes.
