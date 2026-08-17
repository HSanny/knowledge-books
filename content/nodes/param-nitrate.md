---
id: param-nitrate
title: "Nitrate (NO3-N)"
type: parameter
chapter: parameters
order: 10
summary: "Now measurable in situ at high frequency by UV absorbance, which changed nutrient science. Optically confounded by turbidity and CDOM."
confidence: established
sources: [usgs-ofr2016-1014, snyder-2018, seabird-suna]
---

| | |
|---|---|
| **Units** | mg/L as N (note: mg/L as NO3 is a different number by a factor of about 4.43) |
| **Typical sensors** | in-situ UV spectrophotometer (SUNA, OPUS, ProPS class); ion-selective electrode for lower-cost service |
| **Accuracy** | roughly 2 microMolar or 10 percent for good UV instruments in clean water; considerably worse in turbid or coloured water |
| **Drift** | low intrinsic drift, but **optical path fouling dominates** |
| **Power** | high — often the constraint on deployment interval |

### How UV nitrate works, and why that matters

Nitrate absorbs strongly in the deep ultraviolet, near 200-220 nm. An in-situ spectrophotometer measures absorbance across a UV band and solves for nitrate concentration.

The complication is that **nitrate is not the only thing absorbing there**. Coloured dissolved organic matter (CDOM) absorbs broadly across the UV, bromide interferes in saline water, and suspended particles scatter light out of the beam, which the instrument sees as apparent absorbance. USGS work specifically characterises the effect of suspended sediment and colour on UV nitrate measurements, and independent stream evaluations report that turbidity and organic matter are the practical accuracy limits in real deployments.

Modern instruments fit multiple wavelengths to separate the nitrate spectrum from the broad CDOM and scattering background, which works well until turbidity is high — and turbidity is highest exactly during the storm events when nitrate flux matters most. **The measurement degrades precisely when you most need it.** Build that into your uncertainty model rather than discovering it later.

### Behaviour

- **Agricultural catchments:** concentration typically rises with flow (mobilisation from soil), with strong seasonality tracking fertiliser application and hydrological connectivity.
- **Wastewater aerobic zones:** nitrate rises as nitrification proceeds; a stalled rise indicates a nitrification problem, often traceable to alkalinity or temperature.
- **Anoxic zones:** nitrate falls to near zero at the denitrification endpoint, which is the ORP "nitrate knee". See [Oxidation-Reduction Potential](#param-orp).
- **RAS:** nitrate accumulates steadily as the terminal product of the nitrogen chain and is removed by water exchange or denitrification.

### Modelling notes

Always co-model turbidity and fDOM alongside nitrate. Their inclusion is not merely helpful — they are the confounders of the measurement itself, so a residual model of nitrate error against turbidity and fDOM often recovers real accuracy. Watch the units: mg/L-N versus mg/L-NO3 mismatches are a common and silent factor-of-4.43 error in aggregated datasets.
