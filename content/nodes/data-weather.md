---
id: data-weather
title: "Weather and Climate Reanalysis Data"
type: dataset
chapter: datasets
order: 8
summary: "The exogenous drivers. Most water models are under-specified without them, and they are free."
confidence: established
sources: []
---

Water responds to weather. A water-quality model without meteorological inputs is trying to predict a system's output while ignoring its forcing, and it is the most common structural omission in this field.

### The variables that earn their place

| Variable | Why |
|---|---|
| **Precipitation** | drives runoff, dilution, turbidity, CSOs, infiltration |
| **Air temperature** | drives water temperature, which drives everything else |
| **Solar radiation / cloud cover** | drives photosynthesis and heating; the difference between a safe and a dangerous night in a pond |
| **Wind speed and direction** | drives reaeration, mixing, stratification breakdown, resuspension, bloom accumulation |
| **Barometric pressure** | needed for DO saturation, and for level sensor compensation |
| **Humidity** | affects evaporation and pond heat budget |

### Sources

- **National weather services** publish station observations and gridded products free in most countries.
- **ERA5** (ECMWF reanalysis) provides hourly global gridded data from 1940 onward, and is the standard choice for consistent long-record covariates. Free with registration.
- **Radar rainfall** products give the spatial detail that gauges miss — essential for urban drainage and small catchments, where a gauge a few kilometres away can miss a convective cell entirely.
- **Numerical weather forecasts** turn a nowcasting model into a forecasting one. If your model needs rainfall, a forecast of rainfall extends your horizon directly.

### Practical cautions

- **Reanalysis is not observation.** ERA5 precipitation in particular is a model product and can differ substantially from gauge measurements, especially for convective events. Validate against local gauges before relying on it.
- **Spatial mismatch.** A grid cell average is not point rainfall. For small catchments this matters a great deal.
- **Aggregate over the catchment, not at the outlet.** Rainfall over the contributing area, lagged by travel time, is the physically meaningful input.
- **Antecedent conditions are as important as current ones.** Cumulative rainfall over the preceding 1, 7, and 30 days, and days-since-last-rain, are consistently among the strongest features in runoff and water-quality models.
