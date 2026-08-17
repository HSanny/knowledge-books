---
id: sens-antifouling
title: "Anti-Fouling Systems: Wipers, Copper, and UV"
type: sensor
chapter: sensors
order: 13
summary: "The countermeasure that makes long deployments possible, and that stamps its own periodic signature into every record."
confidence: typical
sources: [usgs-tm1d3]
---

Fouling is the dominant limit on unattended water-quality deployment, and every countermeasure leaves a fingerprint in the data.

### Mechanical wipers

A brush or blade sweeps the optical window on a fixed schedule, commonly every 15 minutes to every few hours.

**What it does to your data:**

- **A repeatable spike at the wiper interval.** The wiper crosses the optical path and momentarily blocks or scatters. Filterable — but only if you know the interval.
- **A small step at each pass.** Readings just after a wipe differ from just before, because the window was dirtier before. In a fouling-heavy site this produces a fine-grained sawtooth superimposed on the coarse maintenance sawtooth.
- **Failure is silent.** A wiper that jams or wears out stops cleaning, and the record simply begins to drift. There is no error flag on most instruments. **A rising drift rate combined with a disappearance of the periodic wiper artifact is the detection signature** — the artifact you were filtering out is also your proof the wiper works.

**Log wiper timestamps and cycle counts as data channels.** This is the single cheapest data-quality improvement available on a fouling-prone deployment, and it is almost never done.

### Copper anti-fouling

Copper alloy guards, tape, and sensor faces inhibit biological settlement. Effective and passive, with no data artifact — but the copper is consumed, so protection **decays over the deployment** and the fouling rate is therefore non-constant in a predictable direction. Copper is also unacceptable in some ecological and aquaculture settings on toxicity grounds.

### UV anti-fouling

Periodic UV illumination of the optical window suppresses biofilm. Effective, power-hungry, and can itself perturb fluorescence measurements taken shortly after a cycle.

### The modelling consequence

Anti-fouling changes fouling from an unbounded drift into a **bounded periodic process**, which is precisely what makes it modellable. Days-since-service, wiper cycle count, and copper age are the state variables that let a model separate instrument drift from environmental change instead of confusing the two.
