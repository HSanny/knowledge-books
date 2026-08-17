---
id: cause-biofouling
title: "Biofouling"
type: cause
chapter: causes
order: 8
summary: "Biological growth on sensor surfaces. The single largest source of error in long deployments, and it has a known sign per sensor."
confidence: established
sources: [usgs-tm1d3]
---

Bacteria settle within hours, form a biofilm within days, and are followed by algae and eventually macrofouling. Every wetted sensor surface is affected. This is not an occasional problem — it is the normal condition of deployed instruments and the reason the correction procedures in this book exist.

### The signs are known, which makes fouling diagnosable

| Sensor | Fouling drives the reading | Mechanism |
|---|---|---|
| **Turbidity (nephelometric)** | **up** | biofilm scatters light |
| **Optical DO** | **down** | biofilm consumes oxygen at the sensing face |
| **Fluorometers** | **down** | window attenuates excitation and emission |
| **UV spectrophotometer** | biased, often up in apparent absorbance | broadband absorbance offset |
| **pH** | sluggish, loss of amplitude | reference junction blocked |
| **Conductivity (contacting)** | usually down | effective cell geometry altered |
| **Conductivity (inductive)** | negligible | no electrode contact |

**Turbidity up while DO drifts down, with no hydrological or biological explanation, is the joint fouling fingerprint.** The opposite signs are what make the pair so useful together.

### Rate drivers

Fouling accelerates with **temperature**, **nutrient availability**, **light** (photic zone surfaces foul far faster than dark ones), and **low flow**. It is far faster in marine and estuarine water than in fresh. Practically: fouling is fastest in warm, productive, shallow, slow water — which describes most of the sites where continuous monitoring is most wanted.

Consequently the **fouling rate is seasonal**, and data quality is therefore not constant across a record. A fixed service interval delivers good data in winter and poor data in summer.

### Detection without a site visit

- **Slow drift in a known direction** with other channels steady. See [Slow Drift](#sig-drift).
- **The reset at service.** Conclusive. See [Sawtooth / Maintenance Reset](#sig-sawtooth).
- **Loss of diel amplitude** on affected channels while a coupled channel keeps cycling.
- **Rising drift rate** with the loss of the periodic wiper artifact — the wiper has failed.

### Correction and modelling

The established approach corrects each service interval using the difference between pre-cleaning and post-cleaning readings, distributed across the interval. Beyond that, carry **days-since-cleaning, days-since-calibration, and water temperature** as explicit model features so the model can represent the fouling process rather than confusing it with the environment. Also carry an **uncertainty that grows within each interval** — data just before a service visit is genuinely worse than data just after, and pretending otherwise misstates every downstream confidence interval.
