---
id: param-nitrite
title: "Nitrite (NO2-N)"
type: parameter
chapter: parameters
order: 12
summary: "Usually near zero. When it is not, something is wrong, which makes it a low-information channel with very high alert value."
confidence: typical
sources: [nsw-do]
---

| | |
|---|---|
| **Units** | mg/L as N |
| **Typical sensors** | colorimetric analyser; test kit in aquaculture practice; some multi-parameter UV instruments |
| **Baseline** | usually near zero in a healthy system |

### Why it matters out of proportion to its magnitude

Nitrite is an **intermediate**. In the two-step nitrification chain, ammonia is oxidised to nitrite by one bacterial group and nitrite to nitrate by a second. In a balanced system the second step keeps pace and nitrite never accumulates.

Nitrite accumulation therefore means the two steps have become **decoupled**, which is diagnostic rather than merely descriptive. Common decoupling causes: a rapid load increase, a temperature drop, a disinfectant or antibiotic exposure that hits the second group harder, low dissolved oxygen, or a newly commissioned biofilter that has not yet matured.

### The order of events is the diagnosis

In [Biofilter Breakthrough](#cause-biofilter-breakthrough), ammonia rises **first**, then nitrite rises with a lag of hours to days as the second stage falls behind. That ordering is the signature. If ammonia and nitrite rise simultaneously, suspect a dilution change, a shared measurement problem, or a direct nitrite input instead.

### Toxicity

Nitrite is toxic to fish through methaemoglobinaemia ("brown blood disease"), where it oxidises haemoglobin so it can no longer transport oxygen. The effect interacts with dissolved oxygen: a nitrite-stressed fish is far more vulnerable to a low-DO night, so nitrite and DO risk are not independent hazards and should not be modelled as if they were.

Chloride competitively inhibits nitrite uptake across the gill, which is why salt addition is a standard mitigation in freshwater aquaculture — a useful reminder that the chloride/conductivity channel carries information about nitrite risk even though it says nothing about nitrite concentration.

### Modelling notes

Because nitrite is near zero most of the time and spikes rarely, it is a poor regression target and a reasonable **anomaly detection** target. Class imbalance will be extreme; evaluate with precision-recall rather than accuracy or ROC-AUC.
