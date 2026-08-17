---
id: sens-pressure-transducer
title: "Pressure Transducer"
type: sensor
chapter: sensors
order: 10
summary: "Mechanically simple and electrically stable. Zero offset drift and barometric handling are where records go wrong."
confidence: established
sources: [thingslog-transients]
---

**Principle.** Water pressure deflects a diaphragm; a piezoresistive or strain-gauge bridge converts deflection to a voltage. Fast, linear, and stable.

### The three reference conventions, and the errors they cause

- **Absolute (sealed gauge)** measures total pressure including the atmosphere. To obtain water depth you must **subtract barometric pressure** from a separate barometer.
- **Vented gauge** carries a vent tube to atmosphere and self-compensates.
- **Sealed gauge referenced to a fixed pressure** self-compensates only approximately.

**The classic error:** an absolute transducer with missing or mismatched barometric compensation. The resulting level record contains a spurious signal that tracks **weather systems** — a passing low-pressure system reads as a rise of order 0.3 m. Because storms bring both low pressure and real water level rise, this artifact **correlates with the thing you are predicting**, which makes it dangerously plausible. Always confirm the compensation scheme before modelling.

### Other failure modes

- **Zero offset drift.** The characteristic long-term failure. The record is displaced by a constant while all dynamics remain correct. Detect it against a known reference condition — an empty tank, a known static level, a manual dip.
- **Vent tube blockage or moisture ingress.** A blocked vent turns a vented gauge into a de facto absolute gauge, reintroducing the barometric artifact mid-record. Desiccant capsules exist for this reason and are frequently neglected.
- **Blocked impulse line** in pipe installations. The reading freezes or damps, which shows up as a loss of high-frequency variance while the mean stays plausible. See [Flatline / Loss of Variance](#sig-flatline).
- **Diaphragm damage** from freezing or overpressure, usually producing an obvious step or a dead channel.

### Sampling rate is the binding design decision

The transducer responds in sub-milliseconds; the logger decides what you can see. Standard SCADA at 1-15 minutes captures demand patterns and sustained events, and captures **nothing** of transients. Transient analysis is a separate instrument class at 100 Hz and above. See [Aliasing and Sampling Rate](#pit-aliasing).
