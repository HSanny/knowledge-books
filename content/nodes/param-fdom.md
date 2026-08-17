---
id: param-fdom
title: "fDOM / CDOM (Dissolved Organic Matter)"
type: parameter
chapter: parameters
order: 15
summary: "An optical proxy for dissolved organic carbon. Valuable as a source tracer and essential as a nitrate-sensor correction channel."
confidence: typical
sources: [snyder-2018, usgs-ofr2016-1014]
---

| | |
|---|---|
| **Units** | QSU (quinine sulphate units) or RFU; often converted to estimated DOC in mg/L |
| **Sensor** | fluorometer, UV excitation near 365 nm, emission near 480 nm |
| **Key corrections** | temperature (significant), turbidity, and inner-filter effect at high concentration |

### What it tells you

Fluorescent dissolved organic matter is largely terrestrially derived humic material. It rises when water has been in contact with soils, wetlands, peat, and leaf litter, which makes it a **source tracer**: an fDOM rise indicates a shift from groundwater-dominated to surface- and soil-dominated flow paths.

In storm events fDOM and turbidity often rise together but with **different timing** — fDOM frequently peaks earlier or later than turbidity depending on whether the dominant source is shallow soil water or channel-bed sediment. That timing difference is a genuinely informative feature about runoff pathways.

fDOM is also a practical proxy for **disinfection by-product precursors** in drinking-water source monitoring, since organic carbon reacts with chlorine to form trihalomethanes and haloacetic acids.

### The temperature correction that catches people out

fDOM fluorescence is strongly and **negatively** temperature dependent — roughly a one percent decrease per degC is a commonly cited figure. An uncorrected fDOM record therefore contains a large spurious signal that is an inverted image of the temperature record, including a full diel cycle. If your fDOM series has a clean daily cycle that mirrors temperature, the correction is missing. Apply it before modelling anything.

### Its most valuable role

fDOM is the **correction channel for UV nitrate sensors**. CDOM absorbs in the same deep-UV region that nitrate does, so an independent fDOM measurement is the practical way to bound and correct that interference. If you deploy UV nitrate, deploy fDOM alongside it. See [Nitrate](#param-nitrate).
