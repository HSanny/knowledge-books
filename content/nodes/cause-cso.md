---
id: cause-cso
title: "Combined Sewer Overflow and Wet-Weather Flow"
type: cause
chapter: causes
order: 6
summary: "Rain enters the sewer, and the plant or network discharges dilute but heavily loaded water. Concentration and load move in opposite directions."
confidence: typical
sources: [epa-npdwr]
---

In a combined system, stormwater and sanitary sewage share pipes. Beyond a threshold rainfall the system's capacity is exceeded and untreated or partially treated flow discharges to the receiving water.

### The counterintuitive concentration behaviour

At the treatment plant, wet weather **dilutes** influent strength: ammonium, COD, and conductivity all fall while flow rises. This is the opposite of the river case, where turbidity rises with flow, and it catches people out constantly.

**But the load rises**, because flow rises by more than concentration falls. If you are modelling treatment performance, model concentration. If you are modelling environmental impact, model load. Confusing the two produces conclusions that are exactly backwards.

### Multi-parameter fingerprint at the plant

| Parameter | Direction |
|---|---|
| **Influent flow** | up sharply, with a lag after rainfall set by catchment travel time |
| **Influent conductivity** | **down** — dilution |
| **Influent ammonium, COD** | **down** in concentration, **up** in load |
| **Influent temperature** | steps toward rain temperature — a useful, fast, unambiguous wet-weather indicator |
| **Influent TSS** | often **up** initially — the first flush resuspends deposited sewer sediment |
| **Grit and debris** | up |

### The first flush

Solids that settle in sewers during dry weather are scoured out by the initial rise. The result is a **short, sharp TSS and organic peak at the leading edge**, before the dilution effect takes over. This inverted-then-diluted pattern is the sewer's signature and distinguishes it from simple dilution.

### Downstream effect on the receiving water

An overflow delivers a slug of oxygen-demanding organic material, ammonium, and bacteria. In the receiving water this produces a **delayed DO sag** — oxygen falls not at the moment of discharge but hours to a day later and some distance downstream, as the material is respired. The lag between discharge and DO minimum is set by travel time and reaction rate, and it is the reason the DO sag often appears causally disconnected from any local event.

### Prediction

Rainfall intensity and duration, antecedent conditions (which set how much sediment is available to scour and how saturated the ground is), and network state are the inputs. Overflow onset is a hard threshold, which makes it a classification problem with severe class imbalance — evaluate with precision-recall.
