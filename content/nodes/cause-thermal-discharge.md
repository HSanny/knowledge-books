---
id: cause-thermal-discharge
title: "Thermal Discharge"
type: cause
chapter: causes
order: 17
summary: "Warm water enters. Temperature steps, DO falls for two compounding reasons, and the pattern follows an industrial schedule."
confidence: established
sources: [usgs-wsc-temperature]
---

Cooling water from a power station, industrial process water, or treated effluent enters a receiving water at elevated temperature.

### Fingerprint

| Parameter | Signal |
|---|---|
| **Temperature** | steps up; magnitude depends on the mixing ratio |
| **DO in mg/L** | **falls** — two independent, compounding mechanisms |
| **DO percent saturation** | may be roughly unchanged if the discharge is well aerated |
| **Conductivity** | may step if the discharge differs ionically; often it does not |
| **Timing** | follows the industrial schedule, not the weather |

### The two compounding DO mechanisms

1. **Reduced solubility.** Warmer water holds less oxygen. Purely physical, fully predictable from temperature.
2. **Increased biological demand.** Metabolic rates roughly double per 10 degC rise, so consumption accelerates.

These compound rather than offset, which is why thermal discharge is ecologically significant even at modest temperature increments.

**The mg/L versus percent-saturation distinction is exactly the diagnostic here.** If DO in mg/L falls but percent saturation is unchanged, the entire effect is solubility, and the water is not biologically stressed relative to equilibrium. If percent saturation also falls, there is a genuine additional oxygen demand — the discharge is carrying organic load as well as heat. See [Percent Saturation Transform](#meth-saturation-transform).

### Distinguishing it from other temperature signals

- **Diel warming** is smooth, sinusoidal, and peaks in the afternoon. A thermal discharge steps.
- **A warm rain event** raises temperature but also changes conductivity (dilution) and turbidity. A thermal discharge often changes neither.
- **A sensor moving across a thermocline** produces a temperature step too, but usually with a matching conductivity step and often correlated with wind.

### Modelling notes

Thermal discharge is one of the more tractable prediction problems in surface water because the driver is an **industrial schedule** rather than weather: plant load, and therefore cooling water flow, follows electricity demand, which itself follows time of day, day of week, and temperature. Where plant operating data is available, receiving-water temperature downstream is highly predictable, and the residual from that prediction is a sensitive detector for unreported discharge changes.
