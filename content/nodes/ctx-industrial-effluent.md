---
id: ctx-industrial-effluent
title: "Industrial Effluent"
type: context
chapter: contexts
order: 9
summary: "The highest-variance context. Batch discharges give step changes with no hydrological warning."
confidence: typical
sources: [epa-npdwr]
---

Industrial discharge monitoring differs from every other context in one respect: the driving process is a **production schedule**, not weather or biology.

**Discharges are batches.** A tank is emptied over minutes. The result is a near-rectangular pulse in conductivity, pH, temperature, or organic load, with sharp edges and a flat top. It looks exactly like a sensor step fault, and telling them apart is the central detection problem here. The discriminator: a real slug moves **multiple parameters simultaneously and returns to baseline**, while a sensor step moves one channel and stays.

**Production schedules are learnable and are the strongest feature you have.** Shift patterns, weekly cleaning cycles, and campaign changeovers produce highly repeatable signatures. If you can get the production log, use it.

**pH extremes and temperature are the acute risks.** Caustic or acid cleaning-in-place discharges can swing effluent pH several units within minutes; hot process water can raise receiving-water temperature enough to matter biologically on its own.

**Compliance is threshold-based.** Permits are written as concentration limits and load limits over averaging periods. That makes the useful modelling target "will the rolling average breach the limit", which is a quite different objective from point prediction. See [Asymmetric Loss for Threshold Events](#meth-asymmetric-loss).
