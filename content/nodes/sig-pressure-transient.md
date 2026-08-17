---
id: sig-pressure-transient
title: "Pressure Transient / Water Hammer"
type: signature
chapter: signatures
order: 3
summary: "A sharp pressure excursion followed by rapidly damped oscillation, complete in under a second. Real, and usually invisible in your data."
confidence: established
sources: [thingslog-transients, battledim]
---

**Shape.** An abrupt pressure rise or fall, followed by an oscillation that decays over a few cycles and is typically over within a second or two. Amplitude can be several times normal operating pressure.

**This is a genuine physical event, not an artifact** — one of the few cases in this book where a sharp spike should be believed.

```figure
name: sig-transient
caption: Water hammer: a sharp excursion followed by rapidly damped oscillation, complete in under a second. Note the low-pressure phase — that is the intrusion pathway that makes this a water-quality problem and not just a mechanical one.
```

### Mechanism

A rapid change in flow velocity converts kinetic energy into a pressure wave. For an instantaneous stoppage, the Joukowsky relation gives the head rise as the wave speed times the velocity change, divided by gravitational acceleration. With a typical metallic-pipe wave speed near 1200 m/s, arresting a 1 m/s flow produces on the order of 120 m of head rise — enough to exceed pipe pressure ratings and to drive fatigue failure over repeated events.

The wave reflects from boundaries and travels back and forth, which is what produces the oscillation. **The oscillation period is set by the pipe length and wave speed**, so the period itself carries information about which section of the network is involved.

### Ranked causes

1. **Pump trip on power failure** — the most common and most damaging, because the stoppage is uncontrolled and often produces column separation and rejoining.
2. **Rapid valve closure**, especially automated or motorised valves closing faster than the critical time.
3. **Check valve slam** — the valve closes on reverse flow after a pump stop.
4. **Pump start against a closed or slow-opening valve.**
5. **Air pocket collapse** — an entrained air pocket compressing and then rejoining violently; often the most severe of all.
6. **Hydrant operation or rapid demand change.**

### Why you probably cannot see it

Transients complete in well under a second. At the standard SCADA logging interval of 1-15 minutes, a transient is either entirely absent or aliased into one spurious sample. **You cannot analyse transients with interval-logged data, regardless of model.** Capturing them requires dedicated high-rate transient loggers at 100 Hz or faster, time-synchronised across sites so that arrival-time differences can localise the source.

If the goal is transient analysis and the available data is 15-minute SCADA, the correct answer is a hardware recommendation, not a model. See [Aliasing and Sampling Rate](#pit-aliasing).

### Consequences worth predicting

Repeated transients cause fatigue cracking, joint leakage, and — through low-pressure phases — **intrusion risk**, where contaminated groundwater is drawn in through defects during the negative half-cycle. That intrusion pathway is why transient monitoring is a water-quality concern and not purely a mechanical one.
