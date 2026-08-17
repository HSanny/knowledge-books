---
id: param-turbidity
title: "Turbidity"
type: parameter
chapter: parameters
order: 5
summary: "An optical measure of cloudiness. Extremely informative, method-dependent, and the fastest-fouling common channel."
confidence: established
sources: [usgs-wsc-turbidity, usgs-tm1d5, iso-7027, epa-method-180-1, epa-swtr-turbidity-gm]
---

| | |
|---|---|
| **Units** | NTU, FNU, FTU, NTRU — **not interchangeable**, see below |
| **Typical sensor** | nephelometric: light source plus a detector at 90 degrees to the beam |
| **Accuracy** | typically the greater of about 2 percent of reading or 0.3 NTU |
| **Drift** | high — the fastest-fouling optical channel in most deployments |
| **Response time** | near-instantaneous, but noisy at sub-second rates |

### Units are a real trap

Turbidity is **defined by its measurement method**, so the unit encodes the method:

- **NTU** — white/tungsten light source per EPA Method 180.1, detector at 90 degrees.
- **FNU** — 860 nm near-infrared source per ISO 7027, detector at 90 degrees.
- **FTU/NTRU and others** — further method variants.

The same water can return materially different numbers in NTU and FNU, particularly when it is coloured, because coloured water absorbs the white source more than the infrared one. **Merging NTU and FNU records into one training series without a site-specific conversion is a genuine data-quality bug**, and it is common in aggregated public datasets. See [Unit and Method Drift](#pit-unit-drift).

### What it actually measures

Turbidity is not suspended sediment concentration. It responds to particle **count, size, shape, refractive index, and colour**. Fine clay scatters far more per unit mass than sand. A bloom of small algae can raise turbidity dramatically at low mass concentration.

This is why a turbidity-to-suspended-sediment surrogate relationship must be **calibrated per site** against physical samples — the USGS publishes a full procedure for exactly this, because the regression is site-specific and often flow- or season-dependent rather than universal.

### Behaviour

**Storm response** is the signature event: low-flow rivers commonly sit below 10 NTU, with storm peaks routinely one to three orders of magnitude higher, rising ahead of the discharge peak and typically exhibiting hysteresis on the recession. See [Storm Runoff Event](#cause-storm-runoff).

**Regulatory anchor.** Under the US Surface Water Treatment Rules, combined filter effluent turbidity limits for conventional treatment are set at very low values (0.3 NTU in 95 percent of monthly measurements, never exceeding 1 NTU), which makes filtered-water turbidity a high-resolution performance signal rather than a water-clarity measurement.

### The dominant failure mode

Biofilm on the optical window scatters light, so **fouling drives turbidity up**, producing a slow exponential-looking rise that resets to baseline at each cleaning. That sawtooth is the single most common artifact in long turbidity records. See [Sawtooth / Maintenance Reset](#sig-sawtooth).
