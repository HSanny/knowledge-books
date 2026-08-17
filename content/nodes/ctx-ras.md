---
id: ctx-ras
title: "Recirculating Aquaculture Systems (RAS)"
type: context
chapter: contexts
order: 11
summary: "Engineered, densely instrumented, and fast. Biofilter breakthrough and CO2 accumulation dominate."
confidence: typical
sources: [nsw-do]
---

RAS is an industrial process with fish in it. Water is treated and returned continuously, so the entire inventory turns over in minutes to hours and any failure propagates system-wide fast.

**The nitrogen chain is the core process.** Fish excrete ammonia; nitrifying bacteria in the biofilter convert ammonia to nitrite, then nitrite to nitrate. Both intermediate species are toxic. The characteristic failure is **biofilter breakthrough**: after a feed increase, a new stocking, a temperature change, or a disinfectant exposure, ammonia rises first, then nitrite rises as the second-stage bacteria lag behind. That **ordered two-step signature is the diagnostic** — a simultaneous rise in both suggests a measurement or dilution problem instead.

```figure
name: nitrification
caption: The two-stage chain. Both intermediates are toxic, and the ordering of their rise is what identifies which stage has fallen behind.
```

**Carbon dioxide is the hidden constraint.** In high-density RAS with pure-oxygen injection, oxygen can be maintained comfortably while dissolved CO2 accumulates to harmful levels, because oxygen supply and CO2 stripping are separate unit operations. **Oxygen being fine does not mean gas exchange is fine.** pH tracks CO2 closely in these systems and is often the more practical early indicator.

**Alkalinity is consumed by nitrification.** Without dosing, pH declines steadily, and below roughly pH 6.5 nitrification slows sharply — which raises ammonia, which is itself less toxic at low pH, producing a genuinely confusing coupled system.

**Time constants are short.** A pump or blower failure can produce a lethal oxygen decline in well under an hour at commercial density. Useful forecast horizons here are tens of minutes.
