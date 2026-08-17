---
id: std-swtr
title: "US Surface Water Treatment Rules"
type: standard
chapter: standards
order: 1
summary: "Turbidity limits that make filtered-water turbidity a high-resolution performance signal rather than a clarity measurement."
confidence: established
sources: [epa-swtr, epa-swtr-turbidity-gm, epa-npdwr]
---

**What it covers.** A family of EPA rules governing treatment of surface water and groundwater under the direct influence of surface water, aimed at controlling pathogens — particularly *Giardia*, *Cryptosporidium*, and viruses — through filtration and disinfection requirements.

### The turbidity provisions

For systems using conventional or direct filtration, combined filter effluent turbidity must be:

- **at or below 0.3 NTU in at least 95 percent of measurements** taken each month, and
- **never above 1 NTU**.

Continuous monitoring of individual filter effluent is required, with specified follow-up when triggers are exceeded.

### Why this matters beyond compliance

At these levels, **turbidity is not measuring water clarity — it is measuring filter integrity**. A rise from 0.05 to 0.15 NTU is invisible to the eye and utterly unremarkable in a river, but at a treatment plant it is a meaningful indication of filter performance change. The regulatory framing turns turbidity into a high-resolution process signal.

Two operational patterns are worth knowing because they are the classic modelling targets:

- **Filter ripening** — a turbidity peak immediately after a filter returns to service, before the filter bed matures. Managed by filter-to-waste.
- **Breakthrough** — a gradual turbidity rise late in a filter run as accumulated solids begin to pass. Predicting breakthrough gives an optimal backwash time, and that is a genuinely valuable and well-posed forecasting problem.

### Use as label definitions

These thresholds are **regulatory definitions of failure**, which makes them natural classification targets and natural sanity bounds on model outputs. A model predicting filtered-water turbidity that outputs 5 NTU under normal operation is not making a plausible prediction; the regulatory range is a useful prior constraint.

**Verify current requirements against the EPA rule text before relying on any figure here for compliance purposes.** Regulations are amended, and this book is not a compliance document.
