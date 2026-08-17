---
id: pit-aliasing
title: "Aliasing and Sampling Rate"
type: pitfall
chapter: pitfalls
order: 3
summary: "If the process is faster than your sampling, no model recovers it, and the aliased artifact looks like signal."
confidence: established
sources: []
---

**The failure.** Sampling a signal below the Nyquist rate does not merely lose the fast component — it **folds** that component down to a lower apparent frequency, creating a spurious slow pattern that is entirely artificial and looks completely plausible.

**The clearest case in water.** Pressure transients complete in under a second. Standard SCADA logs every 1-15 minutes. The transient is either absent or captured as one anomalous sample. Analysing transients from interval-logged pressure is not a modelling problem — it is an instrumentation problem, and the honest answer to the request is a hardware recommendation. See [Pressure Transient](#sig-pressure-transient).

### Where it bites less obviously

- **Instantaneous versus averaged logging.** A logger reporting an instantaneous reading every 15 minutes and one reporting a 15-minute average produce very different series from the same water. The instantaneous version aliases; the averaged version low-pass filters. **This configuration is rarely documented and frequently changes mid-record.**
- **Wiper cycles** at a period close to a harmonic of your sampling interval produce a slow beat pattern that looks like a real multi-hour cycle.
- **Tidal signals sampled hourly** alias with the 12.42-hour M2 constituent to produce a slow spurious modulation.
- **Daily grab samples** taken at a consistent time of day capture one phase of the diel cycle and alias the rest into apparent long-term trend. A decade of 09:00 samples describes 09:00, not the river.

### Diagnosis

Plot the power spectrum of each channel. Look for peaks at frequencies with no physical interpretation, and for energy piling up near the Nyquist frequency — both indicate aliasing. Also compare against known deterministic periods: solar day, tidal constituents, wiper interval, control cycle.

### The rule

**Decide the fastest process you need to represent, then sample at least five to ten times faster than that.** Anti-alias filtering before decimation is standard signal-processing practice and is almost never applied in water telemetry, largely because the decimation happens invisibly inside a historian.

If the data you have cannot represent the phenomenon you were asked about, say so. It is a much better answer than a model that appears to work.
