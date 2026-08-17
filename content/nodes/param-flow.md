---
id: param-flow
title: "Flow / Discharge"
type: parameter
chapter: parameters
order: 9
summary: "The master variable in every flowing system. If you can only add one channel to a water quality model, add this one."
confidence: established
sources: [usgs-api-legacy, usgs-tm1d5]
---

| | |
|---|---|
| **Units** | m3/s, L/s, MGD, cfs |
| **Typical sensors** | electromagnetic (full pipe), ultrasonic transit-time or Doppler, area-velocity (open channel), weir/flume plus level, acoustic Doppler index-velocity |
| **Accuracy** | 1-2 percent for good full-pipe EM; often 5-15 percent or worse for open-channel and stage-derived discharge |
| **Drift** | usually stems from the **rating**, not the sensor |

### Why it dominates water quality

In advective systems, concentration is the ratio of mass flux to water flux. Change either and concentration moves. Discharge typically explains more variance in turbidity, conductivity, and nutrient concentration than those parameters' own history does, which makes flow the highest-value single feature you can add to almost any surface-water or effluent model.

### The two concentration-discharge regimes

- **Enrichment (mobilisation-limited):** concentration rises with flow. Typical of turbidity, suspended sediment, particulate phosphorus, and anything washed off the land surface.
- **Dilution (source-limited):** concentration falls with flow. Typical of specific conductance, chloride, and anything supplied at a roughly constant rate from groundwater or a point discharge.

Identifying which regime a parameter is in at your site, and whether it switches seasonally, is a small piece of analysis with an outsized payoff.

### Load versus concentration

Regulatory and ecological questions are frequently about **load** — concentration times flow — while sensors report concentration. Because load is a product, its error is dominated by whichever factor is measured worse, which in open channels is almost always the flow. A very precise nutrient sensor on a poorly rated channel produces a load estimate that is precise about the wrong thing.

### Practical notes

Electromagnetic meters require a full pipe and a conductive fluid; a partially empty pipe reads nonsense rather than reading low. Doppler meters need particles to reflect from and can behave erratically in very clean water. Open-channel ratings shift after floods and should be treated as a time-varying calibration rather than a constant.
