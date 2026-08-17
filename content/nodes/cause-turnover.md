---
id: cause-turnover
title: "Stratification Breakdown and Turnover"
type: cause
chapter: causes
order: 2
summary: "A lake or pond inverts and the accumulated anoxic bottom water reaches the surface. Fast, severe, and largely predictable."
confidence: established
sources: [gsa-do-dynamics, usgs-habs]
---

During warm periods a water body stratifies into a warm buoyant surface layer over a cold dense bottom layer. The bottom layer, cut off from the atmosphere and from light, goes anoxic and accumulates reduced compounds. **Turnover is the moment that isolation ends.**

### The build-up, which is the predictable part

While stratified, the hypolimnion accumulates: oxygen demand from decomposing organic matter, dissolved iron and manganese released from reducing sediment, ammonium, phosphorus released from sediment under low redox, and hydrogen sulphide. The longer and more complete the stratification, the more is stored and the more severe the eventual mixing.

### Triggers

Surface cooling — a cold front, an autumn cooling trend, or a cold rain event — reduces the density difference. A strong wind event supplies mixing energy. **A cold rain on a warm night is a classic pond turnover trigger**, and one of the few genuinely forecastable fish-kill scenarios.

### Multi-parameter fingerprint

| Parameter | What happens |
|---|---|
| **Temperature profile** | the defining evidence: surface and bottom temperatures **converge**, and the thermocline disappears |
| **Surface DO** | **falls sharply** — often within hours — as oxygen-depleted water is mixed up |
| **Bottom DO** | rises briefly as surface water is mixed down |
| **Turbidity** | rises — resuspended sediment and precipitating iron and manganese |
| **Conductivity** | rises at the surface — the hypolimnion is more ionic |
| **ORP** | falls sharply at the surface |
| **pH** | falls — CO2-rich bottom water |
| **Ammonium, phosphorus, Fe, Mn** | rise at the surface |
| **H2S** | may appear — acutely toxic and additionally oxygen-consuming |

**Without a temperature profile you cannot confirm turnover.** Multi-depth temperature is inexpensive and is the highest-value instrumentation addition for any stratifying water body.

```figure
name: turnover-fingerprint
caption: Everything moves at once, within hours. Without a multi-depth temperature profile you cannot confirm the mechanism — and multi-depth temperature is the cheapest instrumentation upgrade available.
```

### Why it kills fish

Two mechanisms compound. The oxygen crash is abrupt and system-wide, with no refuge at any depth. Simultaneously, sulphide and ammonia arrive at toxic concentrations. In a pond it can go from normal to a total loss within hours.

### Prediction

Track the **stratification strength** (surface-minus-bottom temperature difference) as an explicit state variable, and combine it with weather forecasts for cooling and wind. Turnover risk rises as stratification strength weakens under a cooling or windy forecast. Modelling this as a state-plus-trigger problem works far better than treating the DO crash as an unexplained anomaly.
