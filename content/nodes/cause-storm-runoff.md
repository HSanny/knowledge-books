---
id: cause-storm-runoff
title: "Storm Runoff Event"
type: cause
chapter: causes
order: 1
summary: "The dominant event in surface water. Multi-parameter, ordered, and highly repeatable once you know your catchment."
confidence: established
sources: [usgs-wsc-turbidity, usgs-tm1d5, snyder-2018]
---

Rain falls, runs off the land, and delivers water of a different character to the channel. Everything about the signal follows from that.

### Multi-parameter fingerprint

| Parameter | Direction | Timing relative to discharge peak |
|---|---|---|
| **Discharge / level** | up sharply | reference |
| **Turbidity** | up, often 10-1000x | usually **before** the flow peak (clockwise hysteresis) |
| **Specific conductance** | **down** — dilution by low-ion rainwater | roughly with or just before the flow peak |
| **fDOM** | up — soil and organic matter flushed | timing varies; often before turbidity if shallow soil water dominates |
| **Nitrate** | up in agricultural catchments, down where dilution dominates | catchment-dependent, worth determining locally |
| **Temperature** | steps toward the rain temperature | fast, at the leading edge |
| **Dissolved oxygen** | usually up (turbulence, cooler water) then may fall during recession as organic load is respired | biphasic |
| **pH** | usually down slightly — rain is mildly acidic and dilutes buffering | with the flow rise |

**The conductivity-down / turbidity-up pair is the signature.** Together they distinguish a storm from almost everything else: an industrial slug raises both, a saline intrusion raises conductivity, and fouling raises turbidity alone.

```figure
name: storm-fingerprint
caption: Dilution and mobilisation move in opposite directions. That pairing is what separates a storm from an industrial slug, which raises both.
```

### Ordering and timing

The **first flush** — the leading edge carrying accumulated surface material — is typically the dirtiest water of the event, and its intensity depends on the **antecedent dry period**. The first storm after three dry weeks is far dirtier than the third storm in a wet week at the same discharge. Antecedent dry days is a cheap, powerful feature.

Turbidity generally peaks before discharge because the readily mobilised supply exhausts early. See [Hysteresis Loop](#sig-hysteresis).

### Why models under-perform on storms

Storms are a small fraction of the record and contain most of the variance and most of the flux. Consequences to design around:

- **Class and mass imbalance.** Weight the loss towards event periods, or train an event-specific model.
- **Sensors degrade during storms** — turbidity may clip, UV nitrate accuracy collapses in turbid water, and telemetry fails. Uncertainty must be modelled as **heteroscedastic**, largest exactly at the peak.
- **Data gaps cluster in storms**, so naive gap-filling systematically flattens the events. See [Data Gap / Dropout](#sig-dropout).

### Prediction

Rainfall (ideally radar), antecedent wetness, and upstream stage are the inputs. A storm model without a rainfall input is trying to predict a response with no knowledge of the forcing.
