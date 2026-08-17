---
id: meth-cross-parameter-check
title: "Cross-Parameter Consistency Check"
type: method
chapter: methods
order: 2
summary: "The core diagnostic of the whole book: real water changes move coupled parameters together; sensor faults do not."
confidence: typical
sources: []
---

**The principle.** Water is a physically coupled system. A genuine change in the water moves several parameters in physically consistent ways. A sensor fault moves one channel and leaves the rest alone. That asymmetry is the single most powerful diagnostic available, and it requires no model at all.

### The reference channels

Some channels are more trustworthy than others and make good references:

- **Temperature** — very stable, physically constrained, rarely fails silently.
- **Specific conductance (inductive)** — very low drift, conservative tracer.
- **Level and pressure** — stable, though watch for datum and barometric issues.

The optical and potentiometric channels — turbidity, DO, pH, ORP, fluorescence — are the ones that drift and foul. **Judge them against the stable channels.**

### The consistency rules worth encoding

| If you see | And | Then |
|---|---|---|
| Turbidity rises | conductivity unchanged, no flow change | resuspension or **fouling** — not an inflow event |
| Turbidity rises | conductivity **falls**, flow rises | **storm runoff** — dilution plus mobilisation |
| Turbidity rises | conductivity **rises**, temperature steps | **slug discharge** — new water of different character |
| DO falls | temperature rises, percent saturation flat | pure **solubility** — not a biological event |
| DO falls | percent saturation also falls | genuine **oxygen demand** |
| DO amplitude collapses | pH amplitude collapses too, biomass high | **bloom crash** |
| DO amplitude collapses | pH still swinging | **DO sensor fault** |
| pH flat | DO still swinging | **pH electrode fault** |
| One channel steps | all others flat | **instrument** — step is not environmental |
| All channels step together | identical timestamp | **power, logger, or telemetry** event |

### Implementing it

The manual version is a rule table like the one above, and it is worth having even if you also build a model — it is auditable and operators trust it.

The statistical version is **multivariate residual monitoring**: fit a model of each channel given the others (principal components, an autoencoder, or a per-channel regression), then monitor the residuals. A fault in one sensor produces a large residual in that channel while the others reconstruct normally, which both **detects and localises** the fault. A real environmental event produces a coordinated shift that the model largely absorbs, or produces residuals across many channels at once.

This is the same machinery used in the BATADAL-style detection literature, and it is the natural formalisation of the table above. See [Multivariate Residual Monitoring](#meth-multivariate-residual).
