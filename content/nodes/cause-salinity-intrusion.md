---
id: cause-salinity-intrusion
title: "Salinity Intrusion"
type: cause
chapter: causes
order: 5
summary: "Saline water advances into fresh water. Tidal, seasonal, or event-driven, and dominated by the tidal component."
confidence: established
sources: [usgs-wsc-conductivity, ndbc]
---

Salt water is denser than fresh water and moves in under it when the freshwater flow is insufficient to hold it back. The result is a moving salt front whose position at any time depends on tide, river flow, and wind.

### Three timescales, and separating them is the whole problem

**Tidal (hours).** Every flood tide advances the front, every ebb retreats it. At a fixed station this produces a large, regular conductivity oscillation at the tidal period. This component dominates the variance and should be modelled with explicit harmonic terms.

**Spring-neap (about 14.77 days).** Spring tides push the front further upstream than neaps. This modulates the amplitude of the tidal signal and is trivially predictable.

**Seasonal and drought (weeks to months).** Low river discharge lets the front migrate persistently upstream. **This is the component that matters for water supply and agriculture**, and it is the one you actually want to forecast. It is also the smallest, which is why removing the first two components first is essential rather than optional.

### Multi-parameter fingerprint

| Parameter | Signal |
|---|---|
| **Specific conductance** | rises, often by orders of magnitude; the primary indicator |
| **Chloride, sodium** | rise proportionally |
| **Temperature** | steps, since the intruding water has a different thermal history |
| **DO** | usually falls — higher salinity lowers solubility, and intruding bottom water is often already depleted |
| **Density stratification** | a salt wedge forms; surface and bottom sensors diverge |
| **pH** | rises slightly towards seawater values |

### Modelling approach

1. Fit and remove the deterministic tidal signal using the principal harmonic constituents.
2. Model the **residual** against upstream river discharge, wind stress (which can pile water up or push it out), and barometric pressure.
3. Because the relationship between freshwater flow and front position is strongly nonlinear and has memory — the front takes days to respond fully to a discharge change — include lagged and cumulative discharge terms.

### Why it is worth the effort

Intrusion threatens drinking water intakes, irrigation, and freshwater aquaculture, and the operational responses (switching intakes, timing abstraction to the ebb, closing barriers) all require hours to days of lead time. The tidal component gives that lead time for free once it is separated out.
