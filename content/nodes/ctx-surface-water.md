---
id: ctx-surface-water
title: "Surface Water — Rivers, Lakes, and Reservoirs"
type: context
chapter: contexts
order: 1
summary: "Open natural systems driven by weather and hydrology. Highest variance, least control, strongest seasonality."
confidence: typical
sources: [usgs-tm1d3, gsa-do-ponds, ysi-orp]
---

Surface water is the **uncontrolled** end of the spectrum. Nothing regulates the system except weather, hydrology, and biology, which makes it the hardest context to forecast and the easiest one to misread as sensor failure.

### Defining characteristics

- **Hydrology dominates.** Discharge is the master variable. Most water-quality parameters in a stream are better predicted from flow and its recent history than from their own lags alone.
- **Strong seasonality plus strong diel cycling.** Both must be in the model. Temperature drives solubility, biology drives production, and the two interact.
- **Event-driven extremes.** A single storm can move turbidity by two to three orders of magnitude within hours; low-flow river turbidity is typically under 10 NTU, while storm peaks routinely reach hundreds. Your loss function must not be dominated by the 99 percent of quiet time.
- **Harsh deployment.** Sensors sit in debris, biofouling, ice, and vandalism range. Data gaps are the norm, not an anomaly.

### Sub-contexts that behave differently

**Rivers and streams** are advective — a pollutant slug arrives, passes, and leaves. The signal is a travelling pulse, and travel time between stations is a genuinely predictive feature.

**Lakes and reservoirs** are storage systems — they stratify, accumulate, and then release. See [Stratification and Turnover](#cause-turnover). The signal is a slow accumulation punctuated by mixing events.

**Estuaries and tidal reaches** are dominated by a semi-diurnal or diurnal tidal signal that will swamp everything else in a naive model. Conductivity in these systems is a tidal proxy first and a water-quality parameter second. See [Salinity Intrusion](#cause-salinity-intrusion).

### Modelling implication

Always ingest discharge or stage alongside water quality, and always ingest precipitation. A surface-water model without a hydrological driver is predicting the output of a system while ignoring its input.
