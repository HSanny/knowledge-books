---
id: sig-diel-cycle
title: "Diel (24-Hour) Cycle"
type: signature
chapter: signatures
order: 7
summary: "The daily rhythm. Its presence, amplitude, and phase are three separate and highly informative measurements."
confidence: established
sources: [gsa-do-dynamics, usgs-wsc-do]
---

**Shape.** A repeating 24-hour oscillation. Present in almost every productive water body and in every human-influenced system.

Do not treat this as a nuisance to remove. **Three properties of the diel cycle are independently informative**, and reading them is one of the highest-value skills in water data.

```figure
name: sig-diel
caption: Three separate measurements live in one curve: whether it cycles at all, how large the swing is, and when it peaks. DO and pH should be in phase.
```

### 1. Presence

If a channel *should* cycle and does not, suspect the sensor — see [Flatline / Loss of Variance](#sig-flatline). If a channel should *not* cycle and does, suspect an artifact: uncompensated temperature effects on conductivity or fDOM, ambient light on optical sensors, or barometric contamination of a level record.

### 2. Amplitude

**DO amplitude measures productivity.** A large swing means high photosynthesis by day and high respiration by night, which means high algal biomass. In an aquaculture pond, a growing DO amplitude is the leading indicator of bloom development and therefore of overnight crash risk. The afternoon peak looks reassuring and is the wrong thing to watch.

**pH amplitude measures productivity divided by buffering.** A large pH swing means either a strong bloom or low alkalinity, and distinguishing them requires an alkalinity measurement.

**A collapsing DO amplitude with high biomass is an alarm**, not a reassurance: it means photosynthesis has stopped while respiration continues. This is the [Algal Bloom Crash](#cause-bloom-crash) signature.

### 3. Phase

**DO and pH should be in phase** in a photosynthesis-driven system — both peak in the afternoon, both bottom near dawn. They are coupled through CO2. If they drift out of phase, one of the sensors is lagging or fouled.

**DO peaks after solar noon**, typically mid-to-late afternoon, because it integrates production over the day. A DO peak exactly at solar noon suggests the signal is being driven by something instantaneous — temperature-driven solubility or an optical artifact — rather than by biology.

**Temperature peaks after solar noon too**, with a lag set by thermal mass. In a shallow pond that lag is short; in a deep reservoir the surface lag is hours and the deeper water may not cycle at all.

### Encoding it for models

Use sine and cosine terms of time-of-day rather than a raw hour index, so that hour 23 and hour 0 are adjacent. Add solar elevation, which handles seasonal day-length variation automatically, and include cloud cover, which is what makes one day's amplitude differ from the next. In tidal systems add the lunar constituents separately — see [Estuaries and Tidal Reaches](#ctx-estuary).
