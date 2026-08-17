---
id: cause-bloom-crash
title: "Algal Bloom Crash"
type: cause
chapter: causes
order: 4
summary: "Production stops while respiration continues. The single most dangerous transition in pond aquaculture."
confidence: established
sources: [gsa-do-dynamics, gsa-do-ponds]
---

A dense bloom dies — from nutrient exhaustion, self-shading, a viral or fungal event, a sudden temperature change, an algicide application, or simply several overcast days. Oxygen **production** stops immediately. Oxygen **consumption** does not: the dead biomass now decomposes, adding a large new demand on top of the existing respiration.

The system flips from producing oxygen to consuming it, at high biomass, within hours.

### Multi-parameter fingerprint

| Parameter | Signal |
|---|---|
| **DO diel amplitude** | **collapses** — this is the leading indicator, visible before the mean falls |
| **DO afternoon peak** | falls sharply; no more supersaturation |
| **DO dawn minimum** | falls further and faster — the dangerous quantity |
| **Chlorophyll fluorescence** | may fall, but can **rise briefly** as damaged cells fluoresce differently before falling — do not rely on it alone |
| **pH** | diel swing collapses; mean pH falls as CO2 accumulates |
| **Turbidity** | often rises as cells lyse into detritus, even as living biomass falls |
| **Ammonium** | rises from decomposition |
| **ORP** | falls |
| **Water colour** | visibly changes, often to brown or grey — an operator observation worth logging as data |

### The counterintuitive point that matters operationally

```figure
name: bloom-crash
caption: Amplitude collapses before the mean does. An alarm on amplitude fires earlier and more reliably than an alarm on the DO level itself.
```

**A falling DO amplitude at high biomass is an emergency, not an improvement.** The intuitive read of a shrinking swing is that the system is stabilising. The correct read is that photosynthesis has stopped while the respiratory load remains. An alarm on *amplitude collapse* fires earlier and more reliably than an alarm on the DO level itself.

### Timescale

Onset is hours. In a heavily stocked pond the oxygen inventory can be exhausted overnight. The practical response — start every aerator, stop feeding, exchange water — needs a few hours of warning, so a 4-8 hour forecast horizon on the dawn DO minimum is both sufficient and achievable.

### Predictors worth carrying

Bloom density and its trend (from chlorophyll and from the DO amplitude itself), consecutive overcast days, days since the last significant wind mixing, an abrupt temperature change, and any algicide or chemical treatment event. Treatment events in particular should be recorded as a data channel — an operator-applied algicide is a known, logged, deliberate crash trigger and it is routinely absent from the dataset.
