---
id: param-ph
title: "pH"
type: parameter
chapter: parameters
order: 3
summary: "A logarithmic measure of acidity that behaves like a fast proxy for the carbonate system, biological activity, and chemical dosing."
confidence: established
sources: [usgs-wsc-ph, usgs-tm1d3]
---

| | |
|---|---|
| **Units** | pH units (dimensionless, logarithmic) |
| **Typical sensor** | glass combination electrode; increasingly ISFET in harsh service |
| **Accuracy** | about plus/minus 0.1-0.2 pH units in field deployment |
| **Drift** | moderate to high; reference junction fouling and glass ageing are the usual culprits |
| **Response time** | seconds in clean water; much slower as the junction fouls |

### Interpretation

pH is logarithmic: one unit is a tenfold change in hydrogen ion activity. Reporting a "mean pH" by arithmetic averaging is technically wrong and, in swinging systems, materially misleading — average the hydrogen ion activity instead if you need a mean at all.

In most natural waters pH is governed by the **carbonate system**, which makes it an indirect but fast readout of dissolved CO2. That coupling is the key to reading pH:

- **Photosynthesis consumes CO2, so pH rises.** In productive water, pH follows the same diel curve as DO, peaking in the afternoon. A tight in-phase pH-DO diel pair is the fingerprint of a photosynthesis-driven system.
- **Respiration produces CO2, so pH falls** overnight, reaching its minimum near dawn alongside the DO minimum.
- **Alkalinity buffers the swing.** Low-alkalinity (soft) water swings widely; high-alkalinity water barely moves. The *amplitude* of the diel pH cycle is therefore an indirect readout of buffering capacity.

### Context-specific meaning

**Wastewater:** nitrification consumes alkalinity (roughly 7.1 mg of alkalinity as CaCO3 per mg of ammonia-nitrogen oxidised), so a sustained downward pH trend in an aerobic zone is an early warning that nitrification will stall. Denitrification returns about half of that alkalinity.

**RAS:** pH tracks accumulated CO2 closely and is often a more practical CO2 indicator than a CO2 probe.

**Industrial effluent:** cleaning-in-place discharges swing pH several units within minutes; a sharp, large, short-lived pH excursion with a matching conductivity pulse is a slug discharge, not a sensor fault.

### The classic failure

A pH electrode with a fouled reference junction drifts slowly and continues to respond to calibration buffers, so bench checks look fine. **Diagnose it in situ against the expected diel amplitude**: if DO still swings and pH has gone flat, the electrode is the problem, not the biology.
