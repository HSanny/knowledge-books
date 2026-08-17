---
id: sens-ph-glass
title: "Glass pH Electrode"
type: sensor
chapter: sensors
order: 3
summary: "The classic combination electrode. Its reference junction is the weak point, and it fails in a way that passes bench checks."
confidence: established
sources: [usgs-tm1d3, usgs-wsc-ph]
---

**Principle.** A thin glass membrane develops a potential proportional to the hydrogen ion activity difference across it. That potential is measured against a reference electrode — usually Ag/AgCl in KCl — through a liquid junction.

**The measurement is a difference between two electrodes**, so a fault in *either* corrupts the reading, and the reference is by far the more fragile of the two.

### Failure modes

1. **Reference junction fouling or clogging.** Precipitates, sludge, oils, or protein block the junction. The result is a slow drift and a sluggish response. **This is the failure that passes bench calibration**, because in clean buffer the junction is partially flushed and behaves acceptably. Do not certify a pH sensor by buffer response alone.
2. **Glass membrane ageing.** The hydrated gel layer degrades, reducing slope. A calibration slope below about 90 percent of theoretical (roughly 59 mV per pH unit at 25 degC) means the electrode should be replaced. **Log the slope at each calibration** — its trend is one of the best available health indicators for any sensor in this book.
3. **Reference poisoning.** Sulphide and heavy metals react with the Ag/AgCl reference, producing a persistent offset. Common in wastewater and sediment service.
4. **Alkaline (sodium) error** at high pH in high-sodium water causes under-reading, generally above about pH 11.

### The in-situ diagnostic worth adopting

A fouled pH electrode still moves in buffer but loses responsiveness in service. The strongest in-situ test is **diel amplitude**: in a productive system, pH should swing with DO. If DO still cycles and pH has flattened, the electrode has failed even though it calibrates. See [Flatline / Loss of Variance](#sig-flatline).

### Practical

Store wet, never dry. Include days-since-calibration and last-calibration-slope as model features — for glass electrodes they carry real information.
