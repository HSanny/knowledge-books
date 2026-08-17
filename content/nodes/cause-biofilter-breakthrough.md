---
id: cause-biofilter-breakthrough
title: "Biofilter Breakthrough"
type: cause
chapter: causes
order: 13
summary: "Nitrification capacity is exceeded. The ordered ammonia-then-nitrite rise is the diagnostic."
confidence: established
sources: [nsw-do]
---

Nitrification happens in two sequential steps performed by different bacterial groups: ammonia to nitrite, then nitrite to nitrate. Breakthrough is what happens when either step cannot keep pace with the load.

### The diagnostic ordering

```figure
name: biofilter
caption: Ammonia first, nitrite second, with a lag of hours to days. A simultaneous rise means something else — a dilution change, a shared measurement problem, or a direct nitrite input.
```

**Ammonia rises first. Nitrite rises second, with a lag of hours to days.**

That ordering is the signature and it follows directly from the mechanism: the first-stage bacteria are overloaded, ammonia accumulates, and the elevated ammonia feeds the second stage, which then also falls behind and lets nitrite accumulate. **Nitrate growth stalls** at the same time.

If ammonia and nitrite rise **simultaneously**, something else is happening — a dilution change, a shared measurement problem, or a direct nitrite input. If nitrite rises **alone**, suspect the second-stage bacteria specifically, which are more sensitive to low temperature, low DO, and some antibiotics and disinfectants.

### Triggers

- **Feed increase or new stocking** — load rises faster than biomass can grow. Nitrifiers double slowly, on the order of a day or more.
- **Temperature drop** — nitrification rate is strongly temperature dependent and falls sharply in cold water.
- **Low dissolved oxygen in the biofilter** — nitrification is aerobic and oxygen-limited before it is anything-else-limited.
- **pH decline** — nitrification slows sharply below about pH 6.5 - 7.0, and nitrification itself consumes alkalinity, so the process is self-limiting without dosing. This produces a slow, compounding failure that looks gradual until it is not.
- **Disinfectant or antibiotic treatment** — a therapeutic dose intended for the fish also hits the biofilter. **This is a logged, deliberate operator action and belongs in the dataset**; it converts an inexplicable event into a predictable one.
- **New or restarted biofilter** — the community has not matured. The classic "new tank syndrome" ammonia peak followed by a nitrite peak followed by stability.

### The pH interaction

As nitrification consumes alkalinity, pH falls, which slows nitrification further and raises ammonia — but **lower pH also reduces the un-ionised, toxic fraction of that ammonia**. The net toxicity outcome is genuinely ambiguous without computing the un-ionised fraction explicitly. See [Ammonium and Ammonia](#param-ammonium). This is a case where intuition reliably fails and the deterministic transform is essential.

### Prediction

Feed load (which is known in advance, since feeding is scheduled), temperature, pH, alkalinity, and DO are the inputs. Because feed is scheduled, biofilter load is one of the few genuinely **forecastable exogenous drivers** in this whole book — use it.
