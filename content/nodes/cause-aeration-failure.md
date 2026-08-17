---
id: cause-aeration-failure
title: "Aeration or Oxygen Supply Failure"
type: cause
chapter: causes
order: 19
summary: "Mechanical failure of the oxygen supply. Fast, severe, and the most consequential failure in intensive systems."
confidence: established
sources: [gsa-do-ponds]
---

A blower, aerator, oxygen generator, or circulation pump stops. Oxygen input ceases while demand continues.

### The rate of decline is what matters

Time to a critical DO threshold is the oxygen inventory divided by the consumption rate. Both terms are knowable:

- **Inventory** — volume times current DO concentration.
- **Consumption rate** — dominated by biomass and temperature, and directly estimable from the **observed slope of DO during a previous outage or during any night-time period**.

This makes the calculation genuinely predictive rather than merely descriptive. In a densely stocked RAS, time to a critical threshold can be **well under an hour**. In a large pond it may be several hours. Compute it for your own system from your own overnight DO slopes — it is a small calculation with a large operational payoff, and it converts a vague alarm into a specific countdown.

### Fingerprint

| Parameter | Signal |
|---|---|
| **DO** | falls at a near-constant rate — the slope directly measures the system's oxygen demand |
| **DO diel cycle** | disappears if the system was aeration-dominated rather than photosynthesis-dominated |
| **CO2** | **rises**, since stripping has also stopped — often the more acute problem in RAS |
| **pH** | falls, tracking the CO2 rise |
| **Blower power / equipment status** | the direct evidence, and the reason to log it |
| **ORP** | falls as conditions turn reducing |

### The compounding CO2 problem

In systems where aeration provides both oxygen supply and CO2 stripping, a failure removes both simultaneously. Fish then face rising CO2 *and* falling oxygen, and the respiratory acidosis from CO2 reduces their blood's oxygen-carrying capacity — so the effective severity is worse than the DO number alone suggests. See [Dissolved Carbon Dioxide](#param-co2).

### Detection

**Equipment status and power monitoring beat water-quality monitoring here**, because they are instantaneous while DO decline takes time. A DO-based alarm has already spent part of the available response window before it fires.

The complementary approach that catches partial failures: monitor the **DO slope** continuously and alarm on an unexpectedly steep decline. This detects a fouled diffuser, a slipping belt, or a degraded blower — failures that leave the status bit reading "on" while delivering a fraction of the design oxygen. Comparing achieved oxygen transfer against expected transfer for the current power draw is the sharpest version of this test.
