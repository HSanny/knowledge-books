---
id: param-orp
title: "Oxidation-Reduction Potential (ORP)"
type: parameter
chapter: parameters
order: 6
summary: "A mixed-potential redox readout. Poor as an absolute number, excellent as a regime indicator and an early-warning channel."
confidence: typical
sources: [ysi-orp, frwa-orp, wet-orp-operator]
---

| | |
|---|---|
| **Units** | millivolts (mV), referenced to a specific reference electrode |
| **Typical sensor** | platinum or gold band electrode with Ag/AgCl reference |
| **Accuracy** | poor in absolute terms; **repeatability is what matters** |
| **Drift** | moderate to high; reference junction dependent |
| **Response time** | seconds to minutes; slow to settle in poorly poised solutions |

### The essential caveat

ORP is a **mixed potential** — it reflects the aggregate of every redox couple present, weighted in a way you cannot decompose. Two plants running identically can report ORP values tens of millivolts apart, and values from different reference electrode types are not directly comparable at all unless converted to the standard hydrogen scale.

Consequently: **never model absolute ORP across sites. Model changes, slopes, and inflections within a site.** The information is in the derivative and in the breakpoints, not in the level.

### Where it earns its place

In biological nutrient removal, ORP identifies which microbial regime is actually running, because each successive electron acceptor is consumed in order and each transition shows up as a change in slope:

| Regime | Electron acceptor | Approximate ORP band |
|---|---|---|
| Aerobic (nitrification) | oxygen | roughly +50 to +250 mV |
| Anoxic (denitrification) | nitrate | roughly -50 to +50 mV |
| Anaerobic (bio-P release, fermentation) | sulphate/CO2 | roughly -100 to -250 mV |
| Sulphide generation | sulphate | below about -250 mV |

Those bands are **`typical` and site-specific**, and the published operator literature is explicit that they should be established empirically at each plant. Treat them as a starting prior, then fit your own.

### The two named breakpoints

```figure
name: orp-breakpoints
caption: The information is in the inflections, not the level. Absolute ORP does not transfer between plants; the breakpoints do, and each one is worth real blower energy.
```

Operators watch for two inflections in the ORP curve during batch or cyclic operation:

- **The "nitrate knee" or nitrate breakpoint** — a distinct downward inflection when nitrate is exhausted during an anoxic phase. Continuing to mix past this point wastes energy and pushes the reactor towards sulphide generation.
- **The "ammonia valley" or ammonia breakpoint** — an inflection during aeration when nitrification completes. Continuing to aerate past it wastes blower energy.

Detecting these inflections in real time is a classic, well-posed, high-value modelling problem: it is change-point detection on a smoothed derivative, and the payoff is measured directly in kilowatt-hours.

### Modelling notes

Smooth before differentiating — raw ORP is noisy and naive differencing produces unusable derivatives. Savitzky-Golay filtering is the conventional choice because it estimates the derivative and smooths in a single step.
