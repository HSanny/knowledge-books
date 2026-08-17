---
id: sig-noise-burst
title: "Noise Burst / Variance Change"
type: signature
chapter: signatures
order: 9
summary: "The mean holds but the scatter changes. Usually electrical or mechanical, occasionally a genuine regime change."
confidence: typical
sources: [usgs-tm1d3]
---

**Shape.** The level stays approximately where it was, but the sample-to-sample variability increases sharply — or, less commonly, decreases.

### Increased noise: mostly instrumental

```figure
name: sig-noise
caption: The mean holds while the scatter changes. Threshold alarms never fire on this, which is why a rolling standard deviation belongs alongside every channel.
```

- **Water ingress into a connector or cable** — the classic. Often intermittent at first, worsening with time, and frequently correlated with rainfall or with submergence at high water, which makes it look deceptively environmental.
- **Ground loop or electrical interference** — commonly appears when new equipment is energised nearby, so check for a coincident site change. Often shows a mains-frequency component if the sampling rate is high enough to reveal it.
- **Loose electrode or fouled reference** on potentiometric sensors (pH, ORP), where a partially blocked junction produces an unstable, noisy potential.
- **Low battery or unstable supply voltage** — usually accompanied by other channels degrading and by a slow decline over the deployment.
- **Air entrainment** — bubbles crossing an optical path or a conductivity cell produce bursts of scatter rather than a level change.

### Increased noise: occasionally real

- **Turbulent mixing** genuinely increases short-term variability, for example when a stratified system begins to mix or when flow increases past a critical point.
- **Bloom surface accumulation** produces highly variable fluorescence as patches drift past the sensor. Here the variance itself is the signal.
- **Slug discharges arriving as an incompletely mixed plume** produce genuinely erratic conductivity and pH.

### Decreased noise: nearly always a fault

A sudden reduction in variability is the leading edge of [Flatline / Loss of Variance](#sig-flatline) — a fouling membrane, a blocking impulse line, or a logger applying more aggressive averaging. Treat a variance drop as a fault indication, not as an improvement in data quality. It is very often mistaken for the latter.

### Detection

Track a rolling standard deviation, interquartile range, or lag-1 differencing scale alongside every channel, and alarm on **changes in it**. This is cheap, catches both flatlines and noise bursts, and is the single most under-implemented data-quality check in operational water monitoring.
