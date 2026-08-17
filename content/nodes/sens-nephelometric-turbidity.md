---
id: sens-nephelometric-turbidity
title: "Nephelometric Turbidity Sensor"
type: sensor
chapter: sensors
order: 5
summary: "Simple optics with the worst fouling profile of the common channels. Its wiper both saves and corrupts the record."
confidence: established
sources: [iso-7027, epa-method-180-1, usgs-tm1d5]
---

**Principle.** A light source illuminates the sample and a detector at 90 degrees to the beam measures scattered light. More particles means more scatter means higher reported turbidity.

**Source wavelength defines the unit and the number.** White/tungsten per EPA 180.1 gives NTU; 860 nm infrared per ISO 7027 gives FNU. The infrared method is far less affected by sample colour, which is why it is preferred for coloured natural waters — and why the two methods disagree on exactly those waters. See [Turbidity](#param-turbidity).

### Failure modes, ranked

1. **Optical window fouling.** Biofilm and mineral deposit scatter light, so **fouling drives readings up**. The characteristic record is a slow, accelerating rise punctuated by vertical drops at each site visit — a sawtooth. This is the most common artifact in long turbidity series. See [Sawtooth / Maintenance Reset](#sig-sawtooth).
2. **Bubbles.** Air bubbles scatter strongly and produce sharp upward spikes. Common downstream of weirs, in aerated basins, and in pumped lines.
3. **Ambient light intrusion.** In shallow clear water, sunlight reaching the detector produces a **daytime-only positive bias**, which looks exactly like a real diel cycle and is not one.
4. **Wiper artifacts.** A wiper pass momentarily disturbs the optical path, producing a repeatable spike at exactly the wiper interval. Easy to filter *if* you know the interval; a silent corruptor if you do not. Wiper cycles also leave a small step in the record at each pass — the cleaned-versus-fouled discontinuity.
5. **Very high turbidity saturation.** At extreme concentrations, multiple scattering causes the reading to plateau or even *decrease*. The sensor under-reports precisely at storm peaks. Check the range specification against your expected peaks.

### Practical

Log the wiper cycle timestamps as a data channel. They are needed both to filter the artifact and to build the fouling-correction model, and they are almost never recorded when they should be.
