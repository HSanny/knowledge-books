---
id: meth-feature-engineering
title: "Time-Series Feature Engineering for Water"
type: method
chapter: methods
order: 11
summary: "The concrete feature set. Most of the gain in water modelling comes from here rather than from architecture."
confidence: typical
sources: []
---

A practical checklist. In this domain, features reliably outperform architecture.

### Temporal encoding

- **Sine and cosine of time-of-day** so hour 23 and hour 0 are adjacent.
- **Sine and cosine of day-of-year** for seasonality.
- **Solar elevation angle** — better than time-of-day because it handles seasonal day-length automatically, and it is the physically relevant driver of photosynthesis and heating.
- **Day of week and holiday flags** for anything human-driven: influent load, demand, industrial discharge.
- **Tidal harmonics** (M2 at 12.42 h, S2 at 12.00 h, K1, O1) plus the spring-neap envelope for coastal sites.

### Lags and windows

- Lags at physically meaningful intervals — the diel period, the tidal period, the hydraulic residence time, the upstream travel time.
- Rolling mean, min, max, standard deviation, and range over multiple windows. **The rolling range over 24 hours is the diel amplitude**, which is one of the most informative derived features in this book.
- Rate of change over several timescales.
- **Time since** the last event, the last service visit, the last calibration, the last rainfall.

### Event-state features

Essential for representing [hysteresis](#sig-hysteresis):

- Sign and magnitude of `d(driver)/dt`.
- Hours since event onset.
- Ratio of the current value to the event peak so far.
- Cumulative event volume or load to date.
- **Antecedent dry period** — how much material has accumulated since the last flush.

### Physical transforms

- **DO percent saturation** from DO, temperature, salinity, barometric pressure.
- **Un-ionised ammonia fraction** from total ammonia, pH, temperature.
- **Load** = concentration times flow.
- **Specific conductance** from raw conductivity and temperature.
- Ratios that encode composition: **phycocyanin to chlorophyll**, nitrate to fDOM.

### Instrument-state features

- Days since cleaning; days since calibration; last calibration slope and offset; sensor cap age; wiper cycle count; a missingness indicator; the QA quality rating as a sample weight.

### Exogenous drivers

- Rainfall (intensity, duration, antecedent totals), air temperature, wind speed and direction, solar radiation, cloud cover, barometric pressure.
- Upstream stage or discharge, lagged by flow-dependent travel time.
- Operational data: pump status, blower power, valve positions, setpoints, dosing rates, feed schedule, production schedule.

**The operational and instrument-state groups are the ones most often omitted and most often decisive.**
