---
id: cause-groundwater-inflow
title: "Groundwater Inflow and Infiltration"
type: cause
chapter: causes
order: 20
summary: "Water of a different chemical and thermal signature enters. Slow, seasonal, and identified by its stability rather than its magnitude."
confidence: typical
sources: [usgs-wsc-conductivity]
---

Groundwater enters a stream through the bed and banks, or enters a sewer through defects. In both cases it arrives with a distinctive signature that comes from where it has been rather than from any event.

### The groundwater signature

Groundwater differs from surface water in consistent ways, and it is the **stability** that identifies it more than any particular value:

| Property | Groundwater relative to surface water |
|---|---|
| **Temperature** | **stable** — close to mean annual air temperature, so cooler in summer and warmer in winter |
| **Conductivity** | usually **higher** — longer contact with minerals |
| **Dissolved oxygen** | usually **lower**, sometimes near zero |
| **Turbidity** | very low |
| **Variability** | very low across all channels |

**Temperature is the best tracer.** A stream reach with a stable temperature while adjacent reaches swing diurnally is receiving groundwater. Thermal profiling along a stream is a standard and effective technique for locating groundwater discharge zones, precisely because the contrast is largest at midday in summer and again at night in winter.

### In sewers: infiltration and inflow

Groundwater entering through cracks and joints is **infiltration** — continuous, seasonal, and rising with the water table. **Inflow** is the more rapid entry of stormwater through illicit connections and manhole covers.

Distinguishing them matters because the remedies differ:

- **Infiltration** shows as an elevated dry-weather baseflow that varies seasonally with groundwater level, accompanied by **diluted** influent strength and a **stable, cool** influent temperature.
- **Inflow** shows as a rapid flow response to rainfall, far larger than the sanitary catchment can explain, with a temperature step toward rain temperature.

**Influent temperature is an underused and excellent diagnostic here** — it is cheap, robust, drift-free, and it distinguishes the two mechanisms immediately.

### In surface water

Groundwater discharge sustains baseflow and provides thermal refugia that are ecologically important for cold-water fish. In a low-flow period, stream chemistry converges on groundwater chemistry, which is why baseflow conductivity is a good estimate of the local groundwater signature and a useful endmember for hydrograph separation.

### Modelling notes

Because groundwater is stable and surface runoff is variable, a two-endmember mixing model using conductivity or temperature can estimate the groundwater fraction of flow continuously. That fraction is a genuinely useful state variable — it explains a large part of the residual variance in concentration-discharge relationships, and it is computable from channels you already have.
