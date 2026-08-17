---
id: pit-unit-drift
title: "Unit, Method, and Instrument Changes Mid-Record"
type: pitfall
chapter: pitfalls
order: 4
summary: "Long records are stitched from different instruments and methods. The joins look like environmental trends."
confidence: established
sources: [iso-7027, epa-method-180-1, usgs-tm1d5]
---

**The failure.** A multi-year record is rarely one instrument measuring one way. Over its life, sensors are replaced, methods change, units change, calibration standards are updated, and processing pipelines are revised. Each change is a step in the record with no environmental meaning, and long records accumulate several.

### The known offenders

| Change | Effect |
|---|---|
| **Turbidity NTU to FNU** | different light sources; the same water gives different numbers, especially in coloured water |
| **Clark cell to optical DO** | the membrane sensor's flow dependence made it read low; the transition produces an apparent step increase |
| **Nitrate as N versus as NO3** | a factor of about 4.43 |
| **Conductivity raw versus specific** | the compensated version loses a large spurious temperature cycle |
| **Stage datum change** | offsets the entire level record |
| **Rating curve revision** | rescales the derived discharge record, sometimes retroactively |
| **Averaging interval change** | changes the variance without changing the mean |
| **Detection limit change** | changes how non-detects were substituted, altering the low end of the distribution |

### Why aggregated open data is especially exposed

National portals aggregate from many agencies with different practices. A pooled dataset can contain NTU and FNU, mg/L-N and mg/L-NO3, and multiple analytical methods in the same column. **The method fields exist in the schema; they are routinely dropped during ingestion** because they are inconvenient. See [Water Quality Portal](#data-wqp).

### Detection

- **Discontinuities in variance**, not just in mean. A method change usually alters the noise character.
- **Ratio tests against a stable companion channel.** If the ratio of turbidity to a co-located sensor steps, the step is instrumental.
- **Distribution shifts by year.** Plot the annual distribution of each parameter. A sudden shift in shape rather than location is a strong instrument signal.
- **Suspiciously round ratios** between pre- and post-step levels — 4.43, 2, 10 — point straight at units.

### Practice

Read the metadata before the data. Carry method, unit, instrument model, and processing version as columns all the way through the pipeline, and treat any change in them as a **candidate breakpoint requiring justification before pooling**. Where a step cannot be reconciled, splitting the record into separate homogeneous series and modelling them separately is more honest than pretending it is one series.
