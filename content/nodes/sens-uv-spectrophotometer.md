---
id: sens-uv-spectrophotometer
title: "In-Situ UV Spectrophotometer"
type: sensor
chapter: sensors
order: 7
summary: "Reagent-free nutrient and organics measurement. Excellent physics, degraded by exactly the conditions you care about."
confidence: established
sources: [usgs-ofr2016-1014, snyder-2018, seabird-suna]
---

**Principle.** A deuterium or xenon lamp shines UV light through a fixed optical path in the sample; a spectrometer measures absorbance across a band, typically 190-400 nm. Concentrations are derived by fitting known absorbance spectra.

**What it can measure.** Nitrate (strong absorbance near 200-220 nm), nitrite, bromide, and bulk organic surrogates such as SAC254 which proxies for COD, TOC and DOC.

**Why it changed the field.** No reagents, no wet chemistry, no consumables to run out — so continuous unattended nutrient monitoring at minute resolution became possible, which is what revealed how much nutrient flux occurs during short storm events that weekly grab sampling had entirely missed.

### The interference problem

Everything else that absorbs or scatters in the UV band competes with the target:

- **CDOM** absorbs broadly across the UV and overlaps the nitrate band directly. This is the dominant interference in most fresh waters.
- **Turbidity** scatters light out of the beam, which the instrument records as apparent absorbance.
- **Bromide** interferes strongly in brackish and marine water.

Multi-wavelength fitting separates these reasonably well at moderate concentrations. It degrades as turbidity rises — **and turbidity peaks during the storm events when nutrient flux matters most.** Plan for accuracy to be worst exactly when the data is most valuable, and model that heteroscedasticity explicitly rather than assuming constant error.

### Practical constraints

- **Power.** Lamp and spectrometer draw far more than a sonde. This usually sets the deployment interval and often forces sub-hourly rather than sub-minute sampling.
- **Path length is a range trade-off.** A long path gives sensitivity at low concentration but saturates early; a short path does the reverse. Choose for your expected range, and note that a path-length change mid-record is a silent step change.
- **Fouling of two windows.** Both optical surfaces foul, and fouling here produces a *broadband* absorbance offset that the fitting routine may partially absorb into the CDOM term, corrupting the nitrate estimate in a non-obvious way.

### Modelling notes

Deploy turbidity and fDOM alongside, always. Use them both as covariates and as validity gates: flag nitrate values recorded above a site-specific turbidity threshold rather than silently training on them.
