---
id: pit-station-transfer
title: "Assuming a Model Transfers Between Sites"
type: pitfall
chapter: pitfalls
order: 8
summary: "Water relationships are site-specific. A model fitted at one station is a hypothesis, not a tool, at the next."
confidence: typical
sources: [usgs-tm1d5]
---

**The failure.** A model trained on one monitoring station is deployed at another and performs badly. The usual response is to blame data quality or add capacity. The actual reason is that many of the relationships this book describes are **genuinely site-specific**, and no amount of modelling recovers a parameter you did not fit locally.

### What does not transfer

- **Turbidity-to-suspended-solids relationships.** These depend on local particle size, mineralogy, and shape. The published procedure for building them is explicitly per-site, for exactly this reason.
- **ORP absolute values.** Mixed potential plus reference electrode differences make cross-site comparison unsound. Only within-site changes transfer.
- **Concentration-discharge relationships.** Whether a parameter is enriched or diluted by flow depends on catchment sources and land use, and can differ between adjacent catchments.
- **Conductivity-to-TDS factors.** Depend entirely on ionic composition.
- **Diel amplitudes.** Depend on productivity, depth, and buffering.
- **Rating curves.** Depend on channel geometry, which changes even at the same site after a flood.
- **ORP breakpoint values in treatment plants.** The operator literature is explicit that these must be established empirically per plant.

### What does transfer

- **Physical laws.** Gas solubility, the un-ionised ammonia fraction, Joukowsky head rise. Encode these, do not fit them.
- **Signal signature to cause mappings.** The reasoning in the [Signatures](#chapter-signatures) chapter is general even when the numbers are not.
- **Sensor failure modes and their directions.** Fouling drives turbidity up and optical DO down everywhere.
- **Qualitative event fingerprints.** Storms dilute conductivity and raise turbidity in most catchments, even though the magnitudes differ enormously.

### Practical approach

**Transfer structure, fit parameters locally.** Use a shared model architecture and shared physical transforms across sites, but allow site-specific coefficients — a hierarchical or mixed-effects formulation does this naturally and borrows strength across sites without forcing them to agree.

**Validate by leave-one-site-out** if you intend to claim transferability. Random splits pooled across sites will hide the problem entirely, because every site is represented in training.

**Be explicit about the claim.** "This model works at this station" and "this method works at stations like this" are very different statements, and only the second requires leave-one-site-out evidence.
