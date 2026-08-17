---
id: ctx-estuary
title: "Estuaries and Tidal Reaches"
type: context
chapter: contexts
order: 6
summary: "Tide dominates every channel. Conductivity here is a tidal phase proxy before it is a water quality parameter."
confidence: typical
sources: [usgs-wsc-conductivity, ndbc]
---

In a tidal reach the dominant periodicity is not the sun but the moon, and any model that does not know this will spend all its capacity rediscovering it.

**The tidal signal swamps everything.** Semi-diurnal tides (period about 12.42 h) or diurnal tides drive level, flow direction, and — critically — salinity at the monitoring point. Specific conductance at a fixed estuarine station is largely a measurement of *where the salt front currently is*, not of any change in water quality.

**Include tidal harmonics explicitly.** Sine and cosine terms at the principal constituents (M2 at 12.42 h, S2 at 12.00 h, K1 at 23.93 h, O1 at 25.82 h) plus the spring-neap envelope (about 14.77 days) are cheap deterministic features. Adding them frees the model to learn the residual, which is where the real water-quality signal lives.

**Flow reverses.** Upstream/downstream relationships invert with the tide, so a fixed-lag upstream feature is wrong half the time. Condition lags on flow direction.

**Density stratification is common.** A salt wedge means the bottom sensor and the surface sensor can be reading effectively different water bodies, with a sharp halocline between them and its own oxygen deficit below.
