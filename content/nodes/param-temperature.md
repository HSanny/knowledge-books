---
id: param-temperature
title: "Water Temperature"
type: parameter
chapter: parameters
order: 1
summary: "The master forcing variable. It sets solubility, reaction rates, and metabolic demand, so it belongs in essentially every model."
confidence: established
sources: [usgs-wsc-temperature, usgs-tm1d3, usgs-a6-do]
---

| | |
|---|---|
| **Units** | degrees Celsius |
| **Typical sensor** | thermistor or platinum RTD, usually integrated into the sonde |
| **Accuracy** | commonly plus/minus 0.1-0.2 degC for field-grade sondes |
| **Drift** | very low; temperature is the most stable channel on a sonde |
| **Response time** | seconds to a minute depending on housing mass |

### Why it dominates

Temperature is not one variable among many. It is the input to most of the other relationships in this book:

- **Gas solubility.** Oxygen solubility falls as temperature rises — roughly 14.6 mg/L at 0 degC down to about 8.3 mg/L at 25 degC in fresh water at sea level. This is fixed physical chemistry, not a statistical association.
- **Metabolic rate.** Biological oxygen demand roughly doubles for each 10 degC rise over normal environmental ranges. Warmer water simultaneously holds less oxygen and is consumed faster — the two effects compound rather than cancel.
- **Conductivity.** Electrolytic conductivity rises about 2 percent per degC, which is why the reported parameter is *specific* conductance, standardised to 25 degC. See [Specific Conductance](#param-conductivity).
- **pH and chemical equilibria.** Dissociation constants are temperature-dependent, so pH electrodes require temperature compensation.
- **Density and stratification.** Fresh water is densest near 4 degC, and the nonlinearity of the density-temperature curve is what makes summer stratification so stable and autumn turnover so abrupt.

### As a signal in its own right

Because temperature is stable, well-measured, and physically constrained, it is an excellent **reference channel for diagnosing other sensors**. If DO drifts while temperature is steady and the diel temperature cycle is intact, suspect the DO sensor rather than the environment.

Temperature also has diagnostic value directly: an abrupt step in stream temperature can indicate a thermal discharge, a groundwater inflow, or — in a lake profile — that the sensor has moved across the thermocline because the mooring shifted.

### Modelling notes

Always include temperature. Prefer including it **as a physical transform** rather than a raw feature where a known relationship exists: compute DO percent saturation from temperature, salinity and barometric pressure, and let the model work on the residual. See [Percent Saturation Transform](#meth-saturation-transform).
