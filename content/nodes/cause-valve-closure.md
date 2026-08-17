---
id: cause-valve-closure
title: "Valve Operation"
type: cause
chapter: causes
order: 11
summary: "A boundary condition change. Sustained pressure and flow steps, plus a transient if it was fast."
confidence: established
sources: [thingslog-transients]
---

Closing or opening a valve changes the hydraulic boundary conditions of the network. The steady-state effect is a sustained step; the dynamic effect is a transient whose severity depends entirely on closure speed.

### Steady-state fingerprint

| Sensor position | Closing | Opening |
|---|---|---|
| **Upstream of the valve** | pressure **up**, flow down | pressure down, flow up |
| **Downstream of the valve** | pressure **down**, flow down | pressure up, flow up |

**The opposite-sign pressure response either side of the valve is the diagnostic.** It distinguishes a valve operation from a pump change, where pressure moves the same direction on both sides of the pump discharge, and from a burst, where pressure falls while flow rises.

### The transient component

Whether closure produces water hammer depends on closure time relative to the pipe's characteristic period (twice the pipe length divided by the wave speed). Closure slower than that period is hydraulically "slow" and produces modest pressure rise; closure faster is effectively instantaneous and produces the full Joukowsky head rise. **A motorised valve that closes in three seconds on a short pipe run is a fast closure**, which is why automated valves cause more transient damage than manual ones despite seeming gentler.

### Water quality consequences

Valve operations change **flow direction** in looped networks. Reversing flow through a pipe that has accumulated sediment produces a delayed, sometimes severe, turbidity and discoloration event — and it is the leading cause of customer discoloration complaints. The turbidity arrives at a sensor after the travel time from the disturbed section, so it may appear minutes to hours after the valve action with no obvious link.

Isolation of a zone also changes **residence time**, which changes chlorine residual and can allow a stagnant pocket to develop. When the zone is reconnected, that stagnant water is pushed into the wider system, producing a localised loss of residual and a turbidity rise.

### Practical

Valve position and SCADA operator actions belong in the dataset. Where they are unavailable, valve operations become an unexplained-step generator that no amount of modelling will resolve, and the honest response is to say so rather than to fit around it.
