---
id: param-conductivity
title: "Specific Conductance (EC)"
type: parameter
chapter: parameters
order: 4
summary: "A cheap, robust, near-drift-free proxy for total dissolved ions. The best tracer channel you have."
confidence: established
sources: [usgs-wsc-conductivity, usgs-tm1d3]
---

| | |
|---|---|
| **Units** | microsiemens per centimetre (uS/cm) at 25 degC; sometimes mS/cm |
| **Typical sensor** | 4-electrode or inductive (toroidal) cell |
| **Accuracy** | commonly plus/minus 0.5-1 percent of reading |
| **Drift** | low, especially for inductive cells; among the most trustworthy channels on a sonde |
| **Response time** | near-instantaneous |

### Why it is the workhorse

Specific conductance measures the water's ability to carry current, which is proportional to dissolved ionic content. It is fast, cheap, robust, and — critically — **conservative**: ions are not created or destroyed by biology on short timescales, so EC behaves as a near-ideal tracer of *water mass* rather than of *water chemistry*.

That makes it the best available answer to the question "is this the same water as before, or different water?" — which is the question underlying most event detection.

**Always report specific conductance, not raw conductivity.** Raw conductivity rises roughly 2 percent per degC, so an uncompensated channel will show a large spurious diel cycle that simply mirrors temperature. If your EC series has a suspiciously temperature-shaped daily cycle, check the compensation setting before modelling anything.

### What moves it

| Direction | Cause | Context |
|---|---|---|
| Down, sharply | Rainfall/runoff dilution | rivers, ponds |
| Up, sharply | Saline intrusion, tide | estuary, coastal |
| Up, sharply | Road salt, industrial slug, wastewater discharge | rivers, effluent |
| Up, slowly | Evaporative concentration | ponds, arid-region reservoirs |
| Down, slowly | Snowmelt or seasonal baseflow shift | temperate catchments |
| Step, no other change | **Sensor or cell-constant fault** | any |

### Diagnostic uses

**Salinity** in estuarine and marine work is computed from conductivity, temperature and pressure; conductivity is the primary measurement, salinity the derived one. See [Salinity](#param-salinity).

**TDS estimation.** A common field practice multiplies specific conductance by a site-specific factor (often in the 0.55-0.7 range) to estimate total dissolved solids. Treat the factor as `heuristic` and site-calibrated; it depends entirely on ionic composition.

**Sensor cross-check.** Because EC drifts so little, an EC channel that stays put while another channel drifts is strong evidence that the *other* sensor is the problem. This is the backbone of [Cross-Parameter Consistency Check](#meth-cross-parameter-check).
