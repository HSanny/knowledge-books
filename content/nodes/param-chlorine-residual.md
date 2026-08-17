---
id: param-chlorine-residual
title: "Chlorine Residual"
type: parameter
chapter: parameters
order: 18
summary: "A disinfection safety margin that is consumed by whatever it meets, which makes its decay an indirect contamination signal."
confidence: established
sources: [epa-npdwr, epa-swtr, who-gdwq]
---

| | |
|---|---|
| **Units** | mg/L as Cl2; reported as free, combined, or total |
| **Sensors** | amperometric probe (most common online), colorimetric DPD analyser (reference) |
| **Regulatory anchor** | US maximum residual disinfectant level for chlorine is 4.0 mg/L as a running annual average; a detectable residual must be maintained in distribution |

### Why it is an information-rich channel

Chlorine is a strong oxidant that is **consumed by everything it reacts with**: organic matter, ammonia, iron and manganese, biofilm, and pipe material. Its residual therefore decays continuously through a distribution system, and the decay rate integrates the water's oxidant demand along the whole path.

That makes an **unexpectedly fast decay** an indirect indicator of contamination or of biofilm growth, and it is one of the primary detection channels in water-security research. The BATADAL benchmark and related work use exactly this class of multi-parameter deviation to detect intrusion and attack scenarios.

### Reading the signal

| Observation | Likely cause |
|---|---|
| Gradual seasonal decline in residual at a fixed point | warmer water, faster decay kinetics, more biofilm |
| Sudden localised loss of residual | intrusion, main break, cross-connection, or a stagnant zone reconnected |
| Loss of residual with a turbidity rise | disturbed sediment or biofilm sloughing, often after a hydraulic event |
| Residual falls, free chlorine falls faster than total | ammonia present, converting free to combined chlorine |
| Residual reads zero with no other change | probe membrane or electrolyte failure; check against DPD |

### Breakpoint chlorination

In the presence of ammonia, added chlorine first forms chloramines (combined chlorine), which rises until the ammonia is consumed, then **falls** as chloramines are destroyed, then free chlorine finally appears. The dose-response curve is therefore non-monotonic. Any model of chlorine dose that assumes more dose means more residual will behave badly across the breakpoint, and this is a good example of why mechanism must be encoded rather than learned.

### Modelling notes

Hydraulic residence time is the dominant predictor of residual at any point, and it varies with demand. Without a hydraulic model or at least a demand proxy, residual prediction in a network is poorly posed.
