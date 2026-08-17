---
id: pit-nonstationarity
title: "Non-Stationarity and Concept Drift"
type: pitfall
chapter: pitfalls
order: 9
summary: "The system changes. Catchments urbanise, plants re-tune, climate shifts, and the model quietly expires."
confidence: typical
sources: []
---

**The failure.** A model is trained, validated, deployed, and slowly becomes wrong. Not through any bug — the world changed and the model did not.

### Sources of drift specific to water

- **Land use change.** Urbanisation increases impervious area, which makes storm response flashier and changes the entire concentration-discharge structure.
- **Climate trends.** Warming water shifts solubility, biology, stratification timing, and bloom seasonality. Changing rainfall intensity alters event structure.
- **Operational changes.** A plant re-tunes a controller, changes a setpoint, commissions a new unit, or changes its sludge age. Every one of these invalidates learned relationships. See [Learning the Controller](#pit-controller-confound).
- **Instrumentation changes.** New sensors, new methods, new processing. See [Unit and Method Changes](#pit-unit-drift).
- **Regulatory changes** that alter what is discharged upstream.
- **Ecological regime shifts** — an invasive species, a new dominant algal community, a change in the benthic community. These can be abrupt and permanent.

### Detection in deployment

Monitor the **residual distribution**, not just point accuracy. Drift usually shows first as a change in the shape or spread of residuals, and often as a growing bias, before overall error visibly worsens.

Monitor the **input distributions** too. Covariate shift is detectable without any labels at all, which matters because in water applications labels often arrive weeks later, if ever.

Track error **conditioned on regime** — by season, by flow band, by event versus baseline. Aggregate error can look stable while performance in the regimes you actually care about degrades badly.

### Design responses

- **Periodic retraining on a rolling window**, with the window length chosen from how fast the system actually changes, not from convenience.
- **Explicit regime features** — season, land use era, operating configuration — so the model can condition rather than average.
- **Physically grounded features** that are more stable than statistical ones. A model built on percent saturation and mass balances degrades more gracefully than one built on raw correlations, because the physics does not drift.
- **A stated expiry.** Commit to a re-validation date at deployment time. Models without one are re-validated only after they fail publicly, which is the most expensive possible schedule.
