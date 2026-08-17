---
id: sens-orp-electrode
title: "ORP Electrode"
type: sensor
chapter: sensors
order: 6
summary: "A platinum band and a reference. Absolute values are nearly meaningless across sites; slopes within a site are gold."
confidence: typical
sources: [ysi-orp, wet-orp-operator]
---

**Principle.** An inert noble-metal electrode (platinum, sometimes gold) takes up the potential of the solution's redox couples, measured against a reference electrode.

### Why absolute values do not transfer

Three independent reasons, all of which apply simultaneously:

1. **Reference electrode offset.** Different reference systems give different readings for the same solution. Comparison requires conversion to the standard hydrogen electrode scale, and even then agreement is imperfect.
2. **Mixed potential.** The electrode reports an aggregate over all couples present, weighted by their exchange current densities. There is no way to decompose it.
3. **Poor poising.** In solutions with low concentrations of redox-active species, the potential is unstable and slow to settle, and the reading may drift for many minutes.

Together these mean cross-site or cross-instrument ORP modelling is not sound. **Within a site, with one electrode, changes and inflections are reliable and highly informative.**

### Failure modes

- **Platinum surface poisoning** by sulphide, oils, or organic films. Response becomes sluggish and offsets appear. Polishing the platinum band restores it, and the need for polishing is itself an operational signal.
- **Reference junction fouling**, exactly as with pH — same electrode architecture, same weakness.
- **Very slow drift** that is nearly impossible to distinguish from a real process trend. This is the reason to model derivatives rather than levels.

### Verification

The standard check uses a Zobell or quinhydrone solution with a known potential at a given temperature. Log the offset each time. A growing offset trend is the health indicator.

### Modelling notes

Smooth aggressively before differentiating. Savitzky-Golay filtering is conventional because it produces a smoothed derivative estimate in one step, which is what breakpoint detection needs. See [Change-Point Detection](#meth-changepoint).
