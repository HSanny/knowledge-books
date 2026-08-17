---
id: ctx-aquaculture
title: "Aquaculture — Ponds, Cages, and Recirculating Systems"
type: context
chapter: contexts
order: 3
summary: "Dense biological load in a small volume. Short time constants, high stakes, and dissolved oxygen as the master variable."
confidence: typical
sources: [usgs-tm1d3, gsa-do-ponds, ysi-orp]
---

Aquaculture is the context where prediction has the most direct economic value and the least margin for error. A pond can go from comfortable to a total fish kill in a few pre-dawn hours.

### Defining characteristics

- **Dissolved oxygen is the master variable.** Everything else is secondary. Stocking density sets oxygen demand, and the system has very little buffer: a well-stocked pond can hold only a few hours of oxygen at night.
- **Enormous diel amplitude.** Phytoplankton produce oxygen by day and consume it by night, so DO peaks in mid-afternoon and reaches its minimum around dawn. In a dense pond the swing can span supersaturation in the afternoon to near-anoxia before sunrise. The **daily minimum, not the daily mean, is the quantity that matters**, and it is the natural forecasting target.
- **The failure mode is nonlinear.** Below roughly 3 mg/L, feeding and growth decline in pond species; sustained exposure at 2 mg/L and below produces measurable stress and mortality risk. Because harm is threshold-shaped, a symmetric loss like RMSE is the wrong objective — see [Asymmetric Loss for Threshold Events](#meth-asymmetric-loss).
- **Short horizons are enough.** A four-to-eight-hour ahead forecast of the dawn DO minimum is operationally sufficient, because that is the window in which an operator can start an aerator.

### Sub-contexts

**Earthen ponds** — phytoplankton-dominated, weather-sensitive, prone to bloom crashes and stratification/turnover events. See [Algal Bloom Crash](#cause-bloom-crash).

**Marine cages** — driven by tides, currents, and ambient conditions rather than pond dynamics. Harmful algal blooms and jellyfish arriving on a current are the acute risks.

**Recirculating aquaculture systems (RAS)** — engineered and heavily instrumented. Biofilter performance, ammonia and nitrite breakthrough, and carbon dioxide accumulation dominate. Time constants are minutes, not hours, and control failures propagate fast.

### Modelling implication

Cloud cover, wind, and air temperature are first-class inputs, because they set photosynthesis and reaeration. A calm, overcast, warm night is the classic fish-kill setup, and a model that lacks weather inputs will miss precisely the nights that matter.
