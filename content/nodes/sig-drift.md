---
id: sig-drift
title: "Slow Drift"
type: signature
chapter: signatures
order: 4
summary: "A gradual monotonic trend over days to weeks. The hardest signature to attribute, and the one most often mis-learned by models."
confidence: typical
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

**Shape.** A slow, monotonic or near-monotonic change over days to weeks, without abrupt transitions. Often exponential in appearance rather than linear.

### Why it is hard

```figure
name: sig-drift
caption: The same shape from two different processes. Nothing in the affected channel alone distinguishes them — the stable reference channel does.
```

A slow environmental trend and a slow instrument drift have the **same shape**. Nothing in the affected channel alone distinguishes them. Attribution requires outside information, and there are exactly three sources of it.

### The three discriminators

**1. Cross-channel coherence.** Real environmental change moves physically coupled parameters together. If turbidity drifts up over three weeks while conductivity, temperature and DO are unremarkable, and there has been no hydrological change, the turbidity sensor is fouling. If turbidity, conductivity and nitrate all trend together with a matching flow trend, it is the catchment. This is the primary tool — see [Cross-Parameter Consistency Check](#meth-cross-parameter-check).

**2. The reset at service.** Instrument drift **resets when the sensor is cleaned or calibrated**; environmental trends do not. This is nearly conclusive. If the drift disappears at every site visit and resumes afterwards, it is the instrument. The resulting pattern is [Sawtooth / Maintenance Reset](#sig-sawtooth), and finding it in a long record is the cheapest possible fouling diagnosis.

**3. Known drift signs.** Different sensors drift in characteristic directions when fouled, which is useful when only one channel is available:

| Sensor | Fouling drives reading |
|---|---|
| Turbidity (nephelometric) | **up** — biofilm scatters light |
| Optical DO | **down** — biofilm consumes oxygen at the face |
| Fluorometers | **down** — window attenuates signal |
| pH | either, usually sluggish response rather than a clean trend |
| Conductivity (inductive) | negligible |

Note that turbidity and DO foul in **opposite directions**. A record with turbidity trending up while DO trends down, with no hydrological or biological explanation, is the classic joint fouling fingerprint.

### Genuine environmental drift

Real slow trends do exist and matter: seasonal warming, snowmelt-driven conductivity decline, bloom development, sludge age changes in a treatment plant, progressive salinity intrusion in a dry season. The point is not that drift is always instrumental — it is that **you must earn the environmental interpretation** with corroborating channels.

### Modelling consequence

If drift is not corrected, a model will learn the fouling cycle and encode the maintenance schedule as if it were physics. Correction via the standard fouling-and-drift procedure — distributing the observed correction across the service interval — is the established practice, and days-since-service should additionally be carried as an explicit feature. See [Learning the Maintenance Schedule](#pit-maintenance-leak).
