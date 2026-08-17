---
id: sens-ise
title: "Ion-Selective Electrode (ISE)"
type: sensor
chapter: sensors
order: 9
summary: "Cheap, fast, direct measurement of ammonium, nitrate, chloride. Drifts fast and is interfered with by its chemical neighbours."
confidence: typical
sources: [ysi-orp]
---

**Principle.** A membrane selectively permeable to one ion develops a potential that varies logarithmically with that ion's activity, measured against a reference electrode. Nernstian response is about 59 mV per decade of activity at 25 degC for a monovalent ion.

### The two structural weaknesses

**Logarithmic response.** Absolute accuracy is limited because a small voltage error becomes a large concentration error. A 2 mV offset is roughly an 8 percent concentration error, and 2 mV is easy to accumulate. ISEs are consequently good at **tracking change** and mediocre at **absolute concentration**.

**Selectivity is relative, not absolute.** Every ISE responds to interfering ions to some degree:

- **Ammonium ISE** is interfered with by **potassium**, which is chemically similar and often present at comparable concentration. Good instruments include a separate potassium electrode purely to compensate. In a wastewater matrix with variable potassium, an uncompensated ammonium ISE is unreliable.
- **Nitrate ISE** is interfered with by chloride and bicarbonate, which makes it poorly suited to brackish or high-alkalinity water.
- **Chloride ISE** is interfered with by bromide, iodide, and sulphide.

### Drift

ISE drift is fast by the standards of this book — meaningful within days to weeks, not months. Consequences:

- **Days-since-calibration is a strong model feature** for ISE channels specifically.
- **Matrix-matched calibration matters.** Calibrating in clean standards and deploying in wastewater introduces a systematic offset because the ionic background differs.
- Where a colorimetric analyser is co-located, treat it as low-frequency ground truth and model the ISE offset against it. A simple drift-correction model on that basis often recovers more accuracy than any change to the downstream model.

### Where they earn their place

Despite all of the above, ISEs are the right choice for **control**, where relative change and fast response matter more than absolute accuracy, and where the alternative is a reagent-consuming analyser with a service burden. Know which job you are asking the sensor to do.
