---
id: sens-ultrasonic-level
title: "Ultrasonic and Radar Level Sensors"
type: sensor
chapter: sensors
order: 11
summary: "Non-contact level. Ultrasonic is cheap and fooled by air, foam, and steam; radar is not."
confidence: typical
sources: [usgs-api-legacy]
---

**Ultrasonic principle.** A transducer emits a pulse and times its return from the water surface. Distance is time of flight times the speed of sound, halved.

**The vulnerability is that sound speed depends on the air.** It changes about 0.17 percent per degC, plus humidity and composition effects. Instruments include a temperature sensor to compensate, but that sensor measures air at the transducer, not along the whole path. In a manhole or a wet well with a strong vertical temperature gradient, compensation is systematically wrong.

### Ultrasonic failure modes

- **Foam** absorbs and scatters the pulse. In sewers and aeration basins, foam typically produces a **spuriously high level** because the echo returns from the foam surface, not the water. Foam events coincide with process upsets, so this artifact clusters exactly when data quality matters.
- **Steam and condensation** on the transducer face attenuate the signal, giving dropouts or erratic readings.
- **Turbulence** breaks up the reflecting surface and returns weak or scattered echoes.
- **The blanking distance.** Every ultrasonic sensor has a minimum range within which it cannot measure. If water rises into the blanking zone, the reading becomes nonsense or holds its last value — and this happens at **peak level**, the most consequential moment.
- **False echoes** from ladders, brackets, pipes, and manhole steps, which are usually fixed in time and therefore identifiable as an implausibly constant floor or ceiling in the data.

### Radar

Radar (guided-wave or free-space) uses microwaves, which are essentially unaffected by air temperature, humidity, foam density, and steam. It is the current preference for difficult service and is increasingly cost-competitive. It still has a blanking distance and can still see false echoes from structures.

### Practical

Record the manufacturer's echo-quality or signal-strength diagnostic if the instrument exposes it. It is the single most useful data-quality channel available for these sensors, and it is almost always discarded at the SCADA layer.
