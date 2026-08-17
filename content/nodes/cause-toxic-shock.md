---
id: cause-toxic-shock
title: "Toxic Shock and Nitrification Inhibition"
type: cause
chapter: causes
order: 14
summary: "An inhibitory substance suppresses the biology. The pulse is brief; the recovery takes days."
confidence: typical
sources: [ysi-orp]
---

An inhibitory compound reaches the biological process — heavy metals, solvents, cyanide, high ammonia, extreme pH, disinfectants, or a strong industrial discharge. Nitrifying bacteria are notably more sensitive than the general heterotrophic population, so **nitrification fails first**, and that differential sensitivity is what makes the signature readable.

### Timeline, which is the key to recognising it

| Phase | Duration | What you see |
|---|---|---|
| **Pulse** | minutes to hours | conductivity, pH, or ORP excursion; possibly nothing at all if the compound is not ionic |
| **Onset** | hours | **ammonium begins to rise**; nitrate production falls; DO **rises** because the biology is not consuming it |
| **Trough** | hours to days | ammonium peaks; effluent quality breaches; nitrite may accumulate |
| **Recovery** | days to weeks | slow return as the nitrifier population regrows |

### The counterintuitive DO signal

**Dissolved oxygen rises during a toxic event**, because the biology has stopped consuming it while aeration continues at the same rate. Under DO-based aeration control, the controller then reduces blower output, so **blower power falls** — and if the controller is well tuned the DO itself may barely move while the power drops.

That makes **blower power, or the ratio of oxygen supplied to load received, a more sensitive toxic-shock indicator than DO itself.** It is a good general lesson: under closed-loop control, the controller's effort is often the better signal, because a good controller hides the disturbance in the controlled variable and exposes it in the manipulated one. See [Learning the Controller](#pit-controller-confound).

### Detection approach

Because the pulse may be chemically invisible and the consequence is delayed by hours, single-parameter thresholds perform poorly. What works better:

- **Respirometry** — direct measurement of oxygen uptake rate is the most sensitive indicator and responds within minutes.
- **The oxygen-uptake-to-load ratio** derived from blower power and influent load, which approximates respirometry from data you already have.
- **Multivariate residual monitoring** — a model of expected DO, ammonium, and nitrate given influent and control state, with alarms on the joint residual rather than on any single channel.

### Recovery is the expensive part

The pulse lasts hours; the loss of nitrification lasts days to weeks, because nitrifier growth rates are slow. **Recovery time, not event magnitude, is the quantity operators most want predicted**, and it depends on how much of the population survived — which is why an accurate estimate of inhibition severity during the event has value well beyond the event itself.
