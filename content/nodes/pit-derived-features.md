---
id: pit-derived-features
title: "Treating Derived Variables as Independent"
type: pitfall
chapter: pitfalls
order: 10
summary: "Salinity from conductivity, discharge from stage, TSS from turbidity. Feeding both in duplicates information and hides error."
confidence: established
sources: []
---

**The failure.** Many "parameters" in a water dataset are computed from others. Including both the source and the derivative as independent features duplicates information, distorts feature importance, and — most damagingly — hides the fact that all the error in the derived variable came from the source.

### Common derived variables

| Reported as | Actually computed from |
|---|---|
| **Salinity** | conductivity, temperature, pressure |
| **TDS** | conductivity times a site factor |
| **Discharge** | stage via a rating curve |
| **TSS** | turbidity via a site regression |
| **DO percent saturation** | DO, temperature, salinity, barometric pressure |
| **Specific conductance** | raw conductivity, temperature |
| **Un-ionised ammonia** | total ammonia, pH, temperature |
| **Flow in an open channel** | level via a structure equation |

### Three distinct harms

**1. Redundancy distorts attribution.** With conductivity and salinity both present, tree ensembles split importance arbitrarily between them and linear models become unstable. You conclude something about "salinity" that was really about conductivity.

**2. Error is understated.** A derived variable inherits the source's error plus the conversion's error. A TSS series derived from turbidity carries the surrogate regression's uncertainty, which is often larger than the modelling error you then report on top of it. Reporting a tight interval on a loose surrogate is a way of being precisely wrong.

**3. Faults propagate invisibly.** A fouled turbidity sensor corrupts derived TSS. A shifted rating corrupts every discharge-derived quantity, including loads computed years later. Diagnostics run on the derived variable cannot see the cause; diagnostics on the source can.

### Practice

- **Model from the raw measurements** where the derivation is a known deterministic function. Let the model see conductivity and temperature rather than salinity.
- **Except when the derivation encodes physics you want to exploit.** Percent saturation and un-ionised ammonia fraction are *good* derived features precisely because they impose a known mechanism and reduce what the model must learn. The distinction is whether the transform **adds information about mechanism** or merely **re-expresses the same numbers**.
- **Document the derivation chain** for every column. A dataset where nobody can say which columns are measured and which are computed is not ready for modelling.
- **Propagate uncertainty** through the chain, and report the total.
