---
id: cause-industrial-slug
title: "Industrial Slug Load"
type: cause
chapter: causes
order: 7
summary: "A batch discharge arriving as a sharp pulse. Looks like a sensor fault; distinguished by multi-parameter coherence and by returning."
confidence: typical
sources: [ysi-orp]
---

A tank is emptied, a batch is dumped, or a cleaning cycle discharges. The result is a near-rectangular pulse of concentrated material with sharp edges, unrelated to weather.

### Why it is confusable with a sensor fault

It produces a [step change](#sig-step-change) with no hydrological explanation, and steps without hydrological explanations are usually instruments. Three discriminators resolve it:

1. **Multiple parameters move together.** A slug is real water of different character, so conductivity, pH, temperature, and organic surrogates move in a physically coherent set. A sensor fault moves one channel.
2. **It returns to baseline.** A slug passes. A sensor step persists. Extending the observation window usually settles the question.
3. **The shape has a plateau.** A batch discharge at roughly constant rate gives a flat top with sharp edges, distinct from the asymmetric [ramp and recession](#sig-ramp-recession) of a natural event.

### Multi-parameter fingerprint

| Parameter | Typical behaviour |
|---|---|
| **Conductivity** | sharp rise (most industrial effluent is ion-rich); occasionally a sharp fall for a clean-water or condensate release |
| **pH** | can swing several units in either direction — caustic or acid cleaning-in-place is the usual cause |
| **Temperature** | often rises — process water is warm |
| **COD / SAC254** | rises sharply |
| **ORP** | can swing strongly depending on the material |
| **DO** | falls if the material is oxygen-demanding, with a lag as it is respired |
| **Toxicity indicators** | respirometry or nitrification rate falls if the material is inhibitory |

### The consequence at the plant

A toxic or inhibitory slug can suppress nitrification for **days**, far longer than the pulse itself. The characteristic delayed signature is: pulse passes, then ammonium begins to rise over the following hours as nitrifiers fail to keep up, and nitrate production falls. See [Toxic Shock and Nitrification Inhibition](#cause-toxic-shock).

### Prediction and attribution

Production schedules are the strongest available feature and are often obtainable. Shift boundaries, weekly cleaning cycles, and campaign changeovers produce highly repeatable timing. Where multiple contributors discharge to one sewer, the **combination** of conductivity, pH, and temperature step magnitudes often forms a recognisable fingerprint per source, which turns slug attribution into a tractable classification problem.
