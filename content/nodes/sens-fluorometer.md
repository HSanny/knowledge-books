---
id: sens-fluorometer
title: "Fluorometer (Chlorophyll, Phycocyanin, fDOM)"
type: sensor
chapter: sensors
order: 8
summary: "One optical architecture, three pigment channels, and a shared set of artifacts that mimic real biology."
confidence: typical
sources: [usgs-habs, snyder-2018]
---

**Principle.** An LED excites the sample at a wavelength specific to the target fluorophore; a detector measures emission at a longer wavelength through an optical filter. Fluorescence intensity is taken as proportional to the fluorophore's concentration.

**Channel assignments.** Chlorophyll-a: blue excitation near 470 nm, red emission near 685 nm. Phycocyanin: orange excitation near 590 nm. Phycoerythrin: green excitation near 525 nm. fDOM: UV excitation near 365 nm, blue emission near 480 nm.

### The shared artifact set

These are the reasons a fluorescence record can look convincingly biological while being entirely instrumental:

1. **Non-photochemical quenching.** Live algal cells down-regulate fluorescence in bright light, producing a **mid-day dip** in chlorophyll that is not a biomass decline. Night-time values are the more reliable biomass estimate.
2. **Temperature dependence.** fDOM fluorescence falls roughly one percent per degC. Uncorrected, this writes an inverted copy of the temperature diel cycle into the fDOM record.
3. **Turbidity interference.** Particles both attenuate excitation light and scatter emission. The net effect is usually suppression, but it is not monotonic.
4. **Inner-filter effect.** At high fluorophore concentration, the sample absorbs its own emission, so response becomes sublinear and can even reverse. The sensor under-reports the most intense blooms.
5. **Ambient light.** Sunlight leaking into the optical path adds a daytime-only positive bias.
6. **Window fouling.** Reduces signal, so **fouling drives fluorescence down** — opposite in sign to turbidity fouling, which is a useful joint check.

### The calibration caveat

Conversion from raw fluorescence to micrograms per litre uses a calibration against a standard (often rhodamine or a pigment extract) that does not represent your community's actual fluorescence yield per unit pigment. For within-site modelling, **prefer raw RFU** — the calibration adds error without adding information.

### Practical

Log solar radiation or at least solar elevation. Without it, quenching and ambient-light artifacts are inseparable from real diel biology.
