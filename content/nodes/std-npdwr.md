---
id: std-npdwr
title: "US National Primary Drinking Water Regulations"
type: standard
chapter: standards
order: 2
summary: "MCLs and treatment techniques. Useful as label definitions and as plausibility bounds."
confidence: established
sources: [epa-npdwr]
---

**What it is.** Legally enforceable US standards limiting contaminant levels in public drinking water, expressed as Maximum Contaminant Levels (MCLs), Maximum Residual Disinfectant Levels (MRDLs), or Treatment Techniques where measurement is impractical.

### Structure worth understanding

- **MCLG (goal)** — the level with no known or expected health risk, non-enforceable, often zero for carcinogens.
- **MCL** — the enforceable limit, set as close to the MCLG as feasible given treatment technology and cost.
- **MRDL** — the limit for disinfectants themselves. Chlorine's MRDL is **4.0 mg/L as a running annual average**.
- **Treatment Technique** — a required process rather than a numeric limit, used where measurement is impractical. The Lead and Copper Rule and the Surface Water Treatment Rules work this way.

### Categories

Microorganisms, disinfectants, disinfection by-products, inorganic chemicals, organic chemicals, and radionuclides. The disinfection by-product limits are relevant to sensor modelling because **fDOM and UV absorbance are practical continuous proxies for by-product precursors** — see [fDOM / CDOM](#param-fdom).

### How to use these in modelling

**As label definitions.** A compliance breach is a well-defined, legally meaningful event and therefore a defensible classification target with an unambiguous label.

**As plausibility bounds.** Model outputs far outside the regulated range in treated water indicate a problem with the model or its inputs.

**As the basis for asymmetric loss.** A predicted breach and a predicted compliance carry wildly different consequences, and averaging periods matter: an MCL expressed as a running annual average is a different forecasting target from an instantaneous limit. Model the quantity the regulation actually defines. See [Asymmetric Loss for Threshold Events](#meth-asymmetric-loss).

**Regulations change and vary by jurisdiction.** Treat the figures here as orientation and verify against the current rule text before any compliance use.
