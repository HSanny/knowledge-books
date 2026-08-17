---
id: ctx-sewer-network
title: "Sewer Networks"
type: context
chapter: contexts
order: 8
summary: "Level, flow, and H2S. Prediction targets are blockages, infiltration, and overflows rather than concentrations."
confidence: typical
sources: [ysi-orp]
---

Collection systems are instrumented sparsely and for different reasons than treatment plants. The questions are hydraulic and structural.

**Level is the primary signal.** Ultrasonic or pressure level sensors in manholes and interceptors give depth, from which flow is inferred through a hydraulic relationship. The prediction targets are:

- **Blockage** — a slow, sustained upward drift in dry-weather level at one location with no corresponding rise upstream or downstream, and no rainfall. The distinguishing feature from an inflow event is the *absence* of a network-wide response.
- **Infiltration and inflow** — dry-weather baseflow that rises seasonally with groundwater, or a level response to rainfall that is far larger than the catchment's sanitary load can explain.
- **Overflow** — level reaching a weir crest. Usually a hard threshold, which makes it a classification target with severe class imbalance.

**Hydrogen sulphide is the corrosion and odour signal.** Long detention times under anaerobic conditions generate sulphide, which oxidises to sulphuric acid on crown surfaces and destroys concrete. H2S correlates with temperature, detention time, and low ORP.

**Rainfall is the dominant exogenous input.** Radar rainfall or gauge data, with antecedent-wetness state, is essential. Without it, level forecasting in a combined system is not a well-posed problem.
