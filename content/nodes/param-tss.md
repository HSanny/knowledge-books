---
id: param-tss
title: "Total Suspended Solids (TSS) and MLSS"
type: parameter
chapter: parameters
order: 16
summary: "A mass concentration that is almost always inferred from turbidity rather than measured continuously."
confidence: typical
sources: [usgs-tm1d5, usgs-wsc-turbidity]
---

| | |
|---|---|
| **Units** | mg/L; MLSS in activated sludge is typically 2000-4000 mg/L |
| **Measurement** | laboratory gravimetric (the reference method); continuously, via turbidity or optical/ultrasonic suspended-solids sensors |

### The surrogate relationship

There is no cheap direct continuous measurement of suspended mass, so operational practice infers it from turbidity through a regression. That regression is **site-specific, sometimes season-specific, and sometimes flow-specific**, because turbidity responds to particle size, shape, and refractive index while TSS responds only to mass. A shift from fine clay to coarse sand at the same mass concentration changes turbidity substantially.

The USGS publishes a full procedure for building and validating these surrogate relationships precisely because they cannot be assumed. Treat any published turbidity-to-TSS conversion factor as a starting point requiring local calibration, never as a constant.

### Distinct meanings by context

**Rivers:** TSS is sediment transport. Multiplied by discharge it gives sediment load, which is the quantity of interest for reservoir siltation, habitat, and contaminant transport.

**Wastewater aeration basins:** MLSS is the **biomass inventory** — it is a process control variable, not a pollutant. Together with flow it sets the food-to-microorganism ratio and sludge age.

**Final effluent:** TSS is a permit parameter and a direct measure of clarifier performance. A rise in effluent TSS with stable influent points at settleability problems such as filamentous bulking, which itself often shows up first as a change in the sludge blanket level.

### Modelling notes

If you are predicting TSS from turbidity, propagate the surrogate regression's uncertainty into your predictions. It is frequently larger than your model's own error, and reporting a tight prediction interval on top of a loose surrogate is a way of being confidently wrong.
