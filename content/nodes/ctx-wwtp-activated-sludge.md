---
id: ctx-wwtp-activated-sludge
title: "Activated Sludge Process Control"
type: context
chapter: contexts
order: 7
summary: "The core biological reactor. DO, ORP, ammonium, and nitrate form the working instrument set, all under active control."
confidence: typical
sources: [ysi-orp, frwa-orp, wet-orp-operator]
---

The activated sludge basin is a managed microbial ecosystem, and its instrument set is designed to tell an operator which microbial regime is currently running.

**The regime sequence.** Biological nutrient removal cycles water through zones or phases with different electron acceptors: **aerobic** (oxygen present, ammonia to nitrate via nitrification), **anoxic** (no oxygen, nitrate present, nitrate to nitrogen gas via denitrification), and **anaerobic** (neither, required for biological phosphorus removal). ORP is the parameter that distinguishes them — it reads the redox state of the mixed liquor and therefore reports which reaction is actually running. See [Oxidation-Reduction Potential](#param-orp).

**Characteristic instrument set.** Dissolved oxygen (control variable, typically held near 1.5-2.0 mg/L in aerobic zones), ORP (regime indicator), ammonium and nitrate (ion-selective or optical, the actual performance measures), MLSS/turbidity (biomass inventory), pH (alkalinity consumption during nitrification), and flow.

**Nitrification consumes alkalinity.** A falling pH trend in an aerobic zone is a classic early warning that alkalinity is being exhausted, which will stall nitrification. Predicting this before it happens is one of the highest-value modelling targets in the plant.

**Time constants.** Hydraulic response is minutes to hours; biological response is hours to days; sludge-age effects unfold over weeks. Match your lookback window to the mechanism you are trying to capture.
