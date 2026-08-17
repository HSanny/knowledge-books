---
id: sig-clipping
title: "Clipping / Range Saturation"
type: signature
chapter: signatures
order: 10
summary: "The series flattens against a hard ceiling or floor. Data loss that occurs precisely during the extreme events you care about."
confidence: established
sources: [usgs-tm1d5]
---

**Shape.** The trace rises (or falls) and then flattens against a constant value, often a suspiciously round number, before resuming when conditions relax.

### Why it is especially damaging

```figure
name: sig-clipping
caption: Censoring at exactly the moment of interest. Training on a clipped record teaches a model to under-predict every peak, and the bias is structural rather than random.
```

Clipping happens **at the extremes**, which is where the events of interest live. A turbidity sensor that saturates at 1000 NTU records nothing about the storm peak; a level sensor whose range ends below the flood crest records nothing about the flood. The consequence is that your training data is systematically **censored exactly where the target signal is largest**, and a model fitted to it will confidently under-predict extremes. This is a structural bias, not a random error.

### Sources of the ceiling

- **Sensor measurement range.** Physical limit of the instrument.
- **Analogue loop scaling.** A 4-20 mA loop is scaled to an engineering range at configuration time. Anything above the configured maximum reads as the maximum. **The scaling is a configuration choice that is often forgotten and rarely documented.**
- **Database or datatype limits**, including fixed-precision columns and legacy field widths.
- **Optical multiple scattering** in nephelometric turbidity: at extreme concentration the reading plateaus and can even **decrease** with further increases in particles. Here the sensor under-reports at the peak without ever hitting a nominal maximum — a soft ceiling that is far harder to spot.
- **Blanking distance** on ultrasonic level sensors, which produces a ceiling at high water — again, at the worst possible moment.

### Detection

Look for **repeated identical maxima** in the histogram of each channel. A genuine physical distribution rarely produces dozens of bit-identical extreme values. A spike in the histogram at a round number is close to proof of clipping.

Also check whether the maximum is a round number in the *engineering* units (1000 NTU, 15.00 m) or a round number in **raw counts** — the latter points at the ADC or loop scaling rather than the sensor.

### Handling

Treat clipped values as **censored observations, not measurements**. The honest statistical statement is "at least 1000 NTU", and censored-regression or survival-analysis methods handle this correctly. At minimum, mask clipped periods rather than training on them, and never compute event loads or peak statistics from a clipped record without flagging the result.
