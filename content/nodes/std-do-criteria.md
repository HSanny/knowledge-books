---
id: std-do-criteria
title: "Dissolved Oxygen Criteria and Thresholds"
type: standard
chapter: standards
order: 6
summary: "The numbers people ask for. All are context- and species-dependent; treat them as priors, not constants."
confidence: typical
sources: [gsa-do-ponds, gsa-do-respiration, nsw-do, usgs-wsc-do]
---

Dissolved oxygen thresholds are the most frequently requested numbers in this domain and the most frequently misapplied. **They are species-, life-stage-, temperature-, and duration-dependent.** Presented here as orientation, with the sources so you can check the basis before using any of them.

### Aquaculture production guidance

Pond aquaculture literature places practical minimum-DO targets **above about 3 mg/L**. Reported findings include:

- Auburn University catfish work: survival, production, and feed conversion improved when **average minimum daily concentrations stayed above roughly 3.5 mg/L**.
- Appetite and growth declined as minimum daily concentrations **approached 2 mg/L**.
- A shrimp mariculture study reported improved survival, production, and feed conversion as DO rose from **2.32 to 3.89 mg/L**.

**Confidence: `typical`.** These are production-optimisation findings for specific species under specific conditions, not physiological constants. Cold-water salmonids require considerably more oxygen than warm-water pond species.

### Environmental criteria

National and state water-quality criteria for DO are typically expressed as **duration-weighted values** — a 7-day mean minimum and an instantaneous minimum, with different values for warm-water and cold-water fisheries and for early life stages. The structure matters more than any single number: **criteria are written as duration-and-magnitude pairs because harm depends on exposure time, not just concentration.**

This is worth mirroring in a model. "DO below 3 mg/L" is a weaker target than "DO below 3 mg/L for more than four consecutive hours", and the latter is closer to what actually harms fish.

### Saturation context

At 26 degC in fresh water, roughly **50 percent saturation is about 4 mg/L** and **36 percent is about 2.9 mg/L**. This is why percent saturation and mg/L must be tracked separately: the same percentage means very different concentrations at different temperatures. See [Percent Saturation Transform](#meth-saturation-transform).

### The recommendation

**Establish your own thresholds from your own stock and your own mortality and growth records.** Use the published numbers as priors for where to look, and as sanity checks on what you find. Anyone offering a single universal DO threshold is oversimplifying.
