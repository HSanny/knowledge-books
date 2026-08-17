---
id: sens-optical-do
title: "Optical (Luminescent) DO Sensor"
type: sensor
chapter: sensors
order: 1
summary: "The modern default for dissolved oxygen. Stable, no flow dependence, but the sensing film ages and bubbles lie."
confidence: established
sources: [usgs-a6-do, usgs-tm1d3]
---

**Principle.** A luminescent dye film on the sensor cap is excited by a blue LED. Oxygen quenches the luminescence, so both the intensity and, more usefully, the **lifetime** of the emitted red light decrease as oxygen increases. Lifetime-based measurement is intrinsically more stable than intensity-based measurement because it is largely immune to LED ageing and window dirt.

**Advantages over the membrane electrode it replaced.** No oxygen is consumed, so there is **no flow dependence** — a Clark cell reads low in stagnant water because it depletes oxygen at its own membrane, and this caused decades of subtle errors. Optodes also need no electrolyte, tolerate hydrogen sulphide, and hold calibration far longer.

### Failure modes, in order of how often they bite

1. **Sensing cap ageing.** The dye photobleaches over months. Manufacturers specify a cap replacement interval (commonly annual); past it, readings drift low and no calibration fully recovers. **Cap age is a legitimate model feature.**
2. **Bubbles on the face.** A gas bubble against the sensing film reads near-atmospheric, so the sensor reports a **sudden high spike**. Characteristic in aerated basins, turbulent water, and supersaturated afternoon ponds. Brief, sharp, upward, and physically impossible given recent history — see [Spike / Impulse](#sig-spike).
3. **Biofouling.** A biofilm on the cap **consumes oxygen** at the sensing surface, so fouling drives readings **low**, typically as a slow drift that resets at cleaning. Note this is opposite in sign to turbidity fouling, which drives readings high. That opposite-sign pair is a useful joint diagnostic.
4. **Temperature compensation failure.** Optode response is temperature dependent and internally compensated; if the paired temperature reading is wrong, DO is wrong in a way that mimics an environmental signal.

### Calibration

Single-point water-saturated-air calibration is the standard field procedure and is usually sufficient. A zero check with sodium sulphite is worth doing when low-range accuracy matters, since span and zero errors are not distinguishable from a single point.
