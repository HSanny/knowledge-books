---
id: param-co2
title: "Dissolved Carbon Dioxide"
type: parameter
chapter: parameters
order: 20
summary: "The constraint people forget in oxygen-injected systems. Good oxygen does not imply good gas exchange."
confidence: typical
sources: [nsw-do]
---

| | |
|---|---|
| **Units** | mg/L, or partial pressure |
| **Sensors** | non-dispersive infrared with a gas-permeable membrane; often inferred from pH and alkalinity instead |

### Why it deserves its own node

In intensive aquaculture — particularly RAS and any system using pure-oxygen injection — **oxygen supply and carbon dioxide removal are separate unit operations**. Oxygen is added by injection; CO2 is removed only by gas stripping or aeration.

This decoupling produces the counterintuitive and dangerous situation where dissolved oxygen is comfortably high while dissolved CO2 accumulates to harmful levels. Fish experience respiratory acidosis and reduced blood oxygen affinity, so they suffer oxygen stress **at high measured DO**. An operator watching only the DO channel sees nothing wrong.

The rule to carry: **oxygen being fine does not mean gas exchange is fine.** If the only aeration is oxygen injection, CO2 must be monitored or inferred independently.

### The pH link

CO2 dissolves to form carbonic acid, so accumulating CO2 drives pH down. In a system with known and stable alkalinity, **pH is a practical continuous proxy for CO2**, and a steadily declining pH in a RAS with adequate DO is a strong CO2 indicator. This is often more reliable in service than a membrane CO2 probe, which fouls and drifts.

The confound: in RAS, nitrification *also* consumes alkalinity and drives pH down. Distinguishing the two requires alkalinity measurement or a nitrogen mass balance, and mistaking one for the other leads to the wrong intervention — degassing versus alkalinity dosing.

### In natural waters

CO2 is the other half of the photosynthesis-respiration couple that drives the diel pH cycle. Supersaturated CO2 in a stream generally indicates net heterotrophy — the system respires more than it photosynthesises, typically because it is fuelled by terrestrial organic carbon.
