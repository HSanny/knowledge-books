---
id: start-how-to-read
title: "How to Read This Book"
type: guide
chapter: start
order: 1
summary: "A map of the map. Read this first."
confidence: established
---

This book is organised around one question: **the number moved — why?**

Most water-quality references are organised by parameter ("here is a chapter on pH"). That layout is fine for study and useless at 03:00 when turbidity jumped 40 NTU and you need to know whether that is a storm, a pump start, or a wiper failure. So this book carries two spines at once:

**The book spine** (left sidebar) is the study path. Contexts, then parameters, then sensors, then signatures, then causes, then the modelling chapters. Read it top to bottom once.

**The graph spine** (graph view, top right) is the lookup path. Every node is linked to its neighbours with a *typed* relation — `causes`, `indicates`, `confounds`, `precedes`. When you land on a signature like [Sudden Step Change](#sig-step-change), the Connections panel gives you the ranked candidate causes, and each cause tells you what *else* should have moved if that cause is real. That cross-check is the whole point.

### The three-layer model

```figure
name: three-layer
caption: The three layers. A model trained on layer 3 while you reason about layer 1 will learn the maintenance schedule rather than the water.
```

Everything here decomposes into three layers, and confusing them is the single most common modelling error in this domain:

1. **Physical state** — what the water is actually doing. Dissolved oxygen really is 3.1 mg/L.
2. **Sensor response** — what the instrument reports about that state, filtered through drift, fouling, lag, and calibration. The optode reads 3.6 mg/L because it is four weeks past service.
3. **Data record** — what lands in your database, filtered through telemetry gaps, unit changes, QA flags, and backfilled corrections.

A model trained on layer 3 while you reason about layer 1 will learn the maintenance schedule. See [Learning the Maintenance Schedule](#pit-maintenance-leak).

### Reading a node

Every node carries a **confidence badge**. `Established` means physical law, regulation, or a well-replicated published result. `Typical` means a commonly reported range that will still vary by site and instrument. `Heuristic` means a practitioner rule of thumb — a useful Bayesian prior, not evidence. When you fine-tune a model against this book, treat `heuristic` claims as hypotheses to test on your own data, never as labels.
