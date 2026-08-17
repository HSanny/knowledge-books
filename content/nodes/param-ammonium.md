---
id: param-ammonium
title: "Ammonium and Ammonia (NH4-N / NH3-N)"
type: parameter
chapter: parameters
order: 11
summary: "The primary toxicity and process-control variable in wastewater and RAS. Toxicity is governed by pH and temperature, not concentration alone."
confidence: established
sources: [ysi-orp, nsw-do, who-gdwq]
---

| | |
|---|---|
| **Units** | mg/L as N |
| **Typical sensors** | ion-selective electrode (ISE), gas-sensitive electrode, colorimetric analyser |
| **Accuracy** | ISE typically the greater of about 10 percent or 2 mg/L — modest, but adequate for control |
| **Drift** | high for ISEs; frequent calibration and matrix-matched standards are required |
| **Interference** | potassium is the classic ISE interferent; good instruments include a compensating K electrode |

### The critical nonlinearity

Total ammonia nitrogen exists as two species in equilibrium: ionised ammonium (NH4+) and un-ionised ammonia (NH3). **Only the un-ionised form is appreciably toxic to fish**, and the equilibrium is governed by pH and temperature:

- **pH is the dominant control.** The fraction of un-ionised ammonia rises roughly tenfold per pH unit over the environmentally relevant range.
- **Temperature amplifies it** more mildly.

The practical consequence is severe: **total ammonia can be constant while toxicity rises by an order of magnitude simply because pH rose.** In a pond with an active bloom, afternoon photosynthesis drives pH up, so the toxic fraction peaks in the afternoon while the concentration measurement looks unchanged.

**Never model ammonia toxicity from concentration alone. Compute the un-ionised fraction from concentration, pH, and temperature, and model that.** This is a straightforward deterministic transform and it is one of the clearest examples of the causal stance paying off directly.

### Process meaning

**Wastewater:** effluent ammonium is a permit parameter and the primary control target for aeration. Its rate of decline during aeration measures nitrification capacity directly.

**RAS:** ammonia is the first link in the nitrogen chain. A rise after a feed increase, followed by a lagged nitrite rise, is the canonical biofilter breakthrough signature. See [Biofilter Breakthrough](#cause-biofilter-breakthrough).

**Surface water:** elevated ammonium indicates fresh organic pollution — sewage, manure, or fertiliser — because it oxidises to nitrate within days in an aerobic stream. High ammonium therefore means the source is **recent or nearby**.

### Modelling notes

ISE calibration drift is fast enough that days-since-calibration is a genuinely useful model feature. Where a colorimetric analyser is available as a reference, treat it as a low-frequency ground truth and model the ISE offset against it.
