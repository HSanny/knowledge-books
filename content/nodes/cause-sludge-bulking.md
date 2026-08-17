---
id: cause-sludge-bulking
title: "Sludge Bulking and Settleability Failure"
type: cause
chapter: causes
order: 15
summary: "The biomass stops settling and leaves in the effluent. A slow-developing failure with days of warning if you watch the right channel."
confidence: typical
sources: []
---

Activated sludge works because biomass flocs settle and are returned. Bulking is the loss of that settleability, usually from filamentous bacteria overgrowth that prevents compact floc formation.

### Development timeline

This is a **slow** failure — days to weeks — which makes it one of the more forecastable events in a treatment plant, and one where prediction genuinely changes the outcome because the interventions (chlorination of return sludge, selector operation, sludge age adjustment) take days to work.

### Fingerprint, in order of appearance

| Stage | Signal |
|---|---|
| Early | **Sludge blanket level rises** in the clarifier — the earliest reliable indicator |
| Early | Sludge volume index rises (usually a manual measurement, but the trend is what matters) |
| Middle | Recycle and wasting rates increase as operators compensate |
| Middle | Clarifier effluent turbidity rises gradually |
| Late | **Effluent TSS rises** — the permit consequence |
| Late | Solids visibly carry over the weir |

**Sludge blanket level is the leading indicator and is continuously measurable** with an ultrasonic or optical blanket detector. Where it is instrumented, its trend gives days of warning. Where it is not, the first sign is often the effluent TSS excursion, by which point the options are limited.

### Causes worth encoding as features

- **Low food-to-microorganism ratio** (over-aeration relative to load) favours filaments.
- **Low DO** in the aeration basin favours filaments that thrive at low oxygen.
- **Nutrient deficiency** — nitrogen or phosphorus limitation relative to carbon, common with certain industrial wastes.
- **Septic influent** with high readily biodegradable substrate.
- **Low pH** favours fungal growth.
- **Temperature and seasonal shifts** — bulking has a well-known seasonality at many plants.

### Modelling notes

The target is a **slow-onset regime change**, not a point anomaly, which makes cumulative and trend features far more useful than instantaneous ones: multi-day rolling means of the F/M ratio, cumulative hours below a DO threshold, and sludge age. Point-in-time anomaly detection performs poorly here because no single sample is anomalous — it is the trajectory that is wrong.

A practical framing that works well: predict the sludge blanket level 24-72 hours ahead, and alarm on the forecast rather than the observation.
