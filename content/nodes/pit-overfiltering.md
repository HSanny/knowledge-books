---
id: pit-overfiltering
title: "Deleting the Events You Wanted"
type: pitfall
chapter: pitfalls
order: 5
summary: "Outlier removal preferentially deletes real extremes, because real extremes are outliers."
confidence: typical
sources: []
---

**The failure.** Standard preprocessing removes outliers. In water data, the outliers *are* the events. A storm peak, a slug discharge, a bloom crash, and a burst are all statistical outliers relative to the quiet 95 percent of the record — and they are the entire reason the monitoring exists.

**Compounding it,** automated QA rules in operational systems often reject out-of-range values before the data ever reaches you. So the extremes may already have been removed upstream, silently, and the record you receive looks well-behaved because its most informative moments were deleted by a range check written years ago.

### The specific damage

- **Global z-score filters** are computed over a distribution dominated by quiet periods, so anything interesting exceeds the threshold.
- **Fixed range limits** truncate real extremes, producing the same censoring problem as [clipping](#sig-clipping) but invisibly.
- **Aggressive smoothing** removes the sharp leading edges that carry the timing information used to distinguish causes.
- **Rate-of-change limits** reject exactly the fast events — pressure transients, slug arrivals — that are physically real.

### The right approach

1. **Flag, never delete.** Write quality flags to a separate channel and keep the original value. Deletion is irreversible; flagging is not.
2. **Filter on physical plausibility, not statistical rarity.** DO above about 20 mg/L in a warm pond is physically implausible; DO of 15 mg/L in a supersaturated bloom afternoon is unusual but real. The first is a valid rejection rule, the second is not.
3. **Use multivariate plausibility.** A value that is extreme in one channel but consistent with the others is probably real. A value that is extreme in one channel and inconsistent with all of them is probably an artifact. This is far more discriminating than any single-channel rule.
4. **Use robust local statistics,** such as a Hampel filter over a window matched to the parameter's physical response time, rather than global thresholds.
5. **Audit what your filter removed.** Plot the rejected points against time. If rejections cluster during storms or process upsets, the filter is removing signal. This audit takes minutes and is skipped almost universally.

### The framing that helps

Ask "is this value physically possible given everything else I observed at that moment", not "is this value unusual". The first question is answerable from mechanism; the second is answerable only from a distribution that your events themselves define.
