---
id: sens-conductivity-cell
title: "Conductivity Cell (Contacting and Inductive)"
type: sensor
chapter: sensors
order: 4
summary: "The most trustworthy channel on a typical sonde, which is exactly what makes it the reference for diagnosing everything else."
confidence: established
sources: [usgs-tm1d3, usgs-wsc-conductivity]
---

**Two technologies.**

**Contacting (2- or 4-electrode).** An AC voltage is applied across electrodes and the resulting current measured. Four-electrode designs separate the current-carrying and voltage-sensing pairs, which largely eliminates polarisation and contact-resistance error. Good accuracy across a wide range; the electrodes can foul or corrode.

**Inductive / toroidal.** Two toroids couple through a loop of the water itself; no electrode contacts the sample. Immune to fouling-induced error and to corrosion, so it is preferred in wastewater and other dirty service. Poorer at very low conductivity, so less suited to clean fresh water.

### The cell constant

Every cell has a geometric constant relating measured conductance to conductivity. Calibration in a known standard determines it. A cell constant that has shifted produces a **multiplicative error** — the record is scaled, not offset — which is why a conductivity fault often looks like a change in the *amplitude* of variation rather than a level shift.

### Why it is the reference channel

Conductivity cells, especially inductive ones, drift very little. Combined with the fact that dissolved ions are conservative on short timescales, this makes the EC channel the closest thing to ground truth on a multiparameter sonde.

The practical consequence runs through this whole book: **when one channel moves and EC does not, suspect the moving sensor; when EC moves too, suspect the water.** See [Cross-Parameter Consistency Check](#meth-cross-parameter-check).

### Failure modes

- **Temperature compensation set wrong** — produces a spurious diel cycle mirroring temperature. Check this first on any suspicious EC record.
- **Air entrapment** in the cell bore reads low; common on redeployment.
- **Cable and connector water ingress** produces erratic readings, usually noisy rather than offset.
- **Proximity effects** on inductive sensors: mounting too close to a pipe wall changes the effective cell constant.
