---
id: ctx-river-stream
title: "Rivers and Streams"
type: context
chapter: contexts
order: 4
summary: "Advective systems. Flow is the master variable and travel time between stations is genuinely predictive."
confidence: typical
sources: [usgs-wsc-turbidity, usgs-tm1d5]
---

A river is a conveyor. Material enters, travels, and leaves; nothing accumulates for long. That advective character shapes every modelling choice.

**Flow is the master variable.** Discharge explains more variance in turbidity, conductivity, and nutrient concentration than any of those parameters' own lags. Ingest stage or discharge first.

**Two opposite concentration-flow patterns coexist.** Parameters sourced from *surface runoff* — turbidity, suspended sediment, particulate phosphorus — are **enriched** by high flow: they rise with discharge. Parameters sourced from *groundwater baseflow* — specific conductance, hardness, chloride in unsalted catchments — are **diluted** by high flow: they fall as discharge rises. Knowing which class a parameter belongs to at your site is worth more than a large model.

**Travel time is a free feature.** If you monitor an upstream station, the lagged upstream signal at the correct travel time is often the single strongest predictor downstream. Travel time is itself flow-dependent — faster at high discharge — so a flow-conditioned lag beats a fixed lag.

**Hysteresis is real.** The rising limb of a storm typically carries more sediment than the falling limb at identical discharge, because the readily mobilised supply is exhausted early. See [Hysteresis Loop](#sig-hysteresis).
