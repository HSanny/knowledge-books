---
id: param-h2s
title: "Hydrogen Sulphide (H2S)"
type: parameter
chapter: parameters
order: 19
summary: "The signature of anaerobic conditions. A corrosion, odour, and safety variable in sewers, and a mortality risk after pond turnover."
confidence: typical
sources: [ysi-orp, wet-orp-operator]
---

| | |
|---|---|
| **Units** | mg/L dissolved; ppm in headspace gas |
| **Sensors** | electrochemical gas sensor (headspace), ion-selective electrode or colorimetric (dissolved) |
| **Proxy** | very low ORP, typically below about -250 mV, indicates sulphate reduction is occurring |

### Where it comes from

Under anaerobic conditions with sulphate available, sulphate-reducing bacteria produce hydrogen sulphide. The prerequisites are: no oxygen, no nitrate, sulphate present, organic carbon present, and enough detention time. In sewers this means long force mains, low slopes, and warm weather.

### Three distinct problems

**Corrosion.** H2S partitions into the sewer headspace, where other bacteria oxidise it to sulphuric acid on the crown of the pipe. This destroys concrete and is the dominant structural failure mechanism in gravity sewers. The corrosion happens *above* the waterline, not in the flow.

**Odour and safety.** H2S is detectable by smell at very low concentrations but **paralyses the sense of smell at higher ones**, which is exactly why it is lethal in confined spaces. This is a genuine safety matter, not merely a nuisance parameter.

**Aquatic toxicity.** In ponds, sulphide accumulates in anoxic sediment. A [turnover event](#cause-turnover) mixes it into the water column, where it is acutely toxic to fish and simultaneously consumes oxygen. The combination of a sudden DO crash and sulphide exposure is what makes turnover kills so severe.

### pH dependence

As with ammonia, the toxic and volatile species is the un-ionised form (H2S), and its fraction rises sharply as pH falls. At pH 6 most dissolved sulphide is H2S; at pH 8 most is bisulphide and far less volatile and toxic. **Model the un-ionised fraction, not total sulphide.**

### Modelling notes

Direct sulphide instrumentation is uncommon and unreliable in service. In practice, ORP, temperature, and detention time (from flow and network geometry) are the practical predictors, and a well-specified model on those three often outperforms a poorly maintained direct sensor.
