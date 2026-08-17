---
id: std-orp-bands
title: "ORP Operating Bands in Biological Treatment"
type: standard
chapter: standards
order: 7
summary: "Widely cited redox bands for treatment regimes. Genuinely useful as priors, and explicitly site-specific."
confidence: typical
sources: [ysi-orp, frwa-orp, wet-orp-operator]
---

Practitioner literature for biological nutrient removal cites approximate ORP bands corresponding to each treatment regime. They are useful as starting priors and are **explicitly described in that literature as needing to be established empirically at each plant**.

### The commonly cited bands

| Regime | Electron acceptor | Approximate ORP |
|---|---|---|
| **Aerobic** (nitrification) | dissolved oxygen | roughly +50 to +250 mV |
| **Anoxic** (denitrification) | nitrate | roughly -50 to +50 mV |
| **Anaerobic** (bio-P release, fermentation) | sulphate, CO2 | roughly -100 to -250 mV |
| **Sulphide generation** | sulphate | below about -250 mV |

**Confidence: `typical`.** These vary between plants, between reference electrode types, and with wastewater composition. Absolute values are not comparable across sites — see [ORP Electrode](#sens-orp-electrode) for why.

### The breakpoints matter more than the bands

Operators track two inflections rather than absolute levels:

- **The nitrate knee** — a downward inflection when nitrate is exhausted during an anoxic phase. Mixing past it wastes energy and risks driving the reactor towards sulphide generation.
- **The ammonia valley** — an inflection during aeration when nitrification completes. Aerating past it wastes blower energy, which is typically the plant's largest electricity cost.

**Detecting these inflections in real time is one of the best-defined and highest-value modelling problems in wastewater**, and the payoff is measurable directly in kilowatt-hours. See [Change-Point and Breakpoint Detection](#meth-changepoint).

### How to establish your own bands

1. Log ORP alongside DO, ammonium, and nitrate through complete cycles.
2. Identify where nitrate reaches zero and where ammonia reaches zero from the direct measurements.
3. Read the corresponding ORP values and inflection shapes.
4. Repeat across load conditions, temperatures, and seasons.
5. Establish detection thresholds on the smoothed **derivative**, not on the level.

This takes a few weeks of data and converts a `typical` published prior into an `established` local fact — which is the pattern this entire book is meant to encourage.
