---
id: ctx-wastewater
title: "Wastewater — Treatment Plants, Sewers, and Effluent"
type: context
chapter: contexts
order: 2
summary: "Engineered biological reactors under active control. Lower variance, but the controller is a confounder in every dataset."
confidence: typical
sources: [usgs-tm1d3, gsa-do-ponds, ysi-orp]
---

Wastewater treatment is a **controlled biological process**, and that single fact changes how you must model it.

### Defining characteristics

- **A controller sits between cause and effect.** Aeration responds to dissolved oxygen, chemical dosing responds to load, and recycle rates respond to both. Any naive supervised model risks learning the control policy rather than the process. This is the dominant pitfall in this context — see [Learning the Controller](#pit-controller-confound).
- **Very strong diurnal load pattern.** Influent flow and strength follow human activity with remarkable regularity: a morning peak, an afternoon shoulder, a deep night minimum. Weekday/weekend structure is pronounced. Time-of-day and day-of-week features are extremely predictive and cheap.
- **Biology has memory measured in days.** The activated sludge community responds to a toxic shock over hours but recovers over days to weeks. Models with short lookback windows systematically underestimate recovery time.
- **Rain changes the system, not just the inputs.** In combined sewers, wet weather dilutes influent strength while raising flow, which is the opposite of the usual concentration–flow relationship in rivers. See [Combined Sewer Overflow](#cause-cso).

### Sub-contexts

**Activated sludge basins** — the core reactor. Dissolved oxygen, ORP, ammonium, nitrate, and MLSS are the working instrument set. See [Activated Sludge Process Control](#ctx-wwtp-activated-sludge).

**Sewer networks** — level, flow, and increasingly hydrogen sulphide and temperature. The prediction targets here are blockages, infiltration, and overflow.

**Industrial effluent** — the highest-variance sub-context. Batch discharges produce step changes with no hydrological warning. See [Industrial Slug Load](#cause-industrial-slug).

### Modelling implication

Log the controller. Setpoints, valve positions, blower speed, dosing rates, and any operator override must be in your feature set — not because you want to predict them, but because without them your model cannot tell an environmental change from a control action.
