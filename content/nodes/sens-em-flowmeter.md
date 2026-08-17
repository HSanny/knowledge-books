---
id: sens-em-flowmeter
title: "Electromagnetic and Ultrasonic Flow Meters"
type: sensor
chapter: sensors
order: 12
summary: "Full-pipe flow measurement with no moving parts. Both technologies fail quietly rather than obviously."
confidence: typical
sources: [usgs-api-legacy]
---

**Electromagnetic (magmeter) principle.** A magnetic field is applied across the pipe; conductive water moving through it induces a voltage proportional to velocity (Faraday induction). Electrodes at the pipe wall measure that voltage.

**Requirements that are easy to violate.**

- **The pipe must be full.** A partially full magmeter does not read low in a predictable way — it reads **wrong**, because the velocity profile and the field geometry assumptions both break. Installation on a downward-sloping run or at a high point is a common and persistent source of bad data.
- **The fluid must be conductive.** Fine for wastewater and most natural water; unsuitable for very pure water and hydrocarbons.
- **Straight pipe runs** upstream and downstream are needed for a developed velocity profile; typical guidance is five diameters upstream and two or three downstream. Meters installed just after a bend or valve carry a systematic error that no calibration removes.
- **Electrode fouling** with grease or scale attenuates the signal, usually producing a gradual under-read.

**Ultrasonic transit-time** measures the difference in travel time of pulses sent with and against the flow. Non-invasive clamp-on versions are attractive for retrofits but are sensitive to pipe wall condition, coupling quality, and entrained air. **Doppler** versions instead reflect off particles or bubbles and therefore need a dirty fluid; in clean water they behave erratically.

### The quiet failure

None of these meters typically fail to zero. They drift, under-read, or become noisy. The practical detection method is **mass balance**: compare a meter against the sum of its tributaries, or against tank level differentiated over time. A meter that disagrees with a closed mass balance by a growing margin is the one to service, and this check is far more sensitive than any single-channel anomaly detector.

### Modelling notes

Where flow feeds a load calculation, its error dominates the result. Treat flow uncertainty as the leading term and do not report load precision tighter than the flow meter supports.
