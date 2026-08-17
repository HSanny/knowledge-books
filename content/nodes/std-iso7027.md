---
id: std-iso7027
title: "ISO 7027 and EPA Method 180.1 — Turbidity Methods"
type: standard
chapter: standards
order: 4
summary: "Two methods, two units, two different numbers from the same water. The source of a common silent data bug."
confidence: established
sources: [iso-7027, epa-method-180-1]
---

Turbidity is **defined by its measurement method**, so the method and the unit are inseparable. Two standards dominate, and mixing their outputs is a genuine and common data-quality error.

### EPA Method 180.1

- **White light** source (tungsten filament, colour temperature specified).
- Detector at **90 degrees** to the incident beam.
- Reports **NTU** (Nephelometric Turbidity Units).
- The basis of US regulatory turbidity measurement.

### ISO 7027

- **Near-infrared** source at **860 nm**.
- Detector at **90 degrees** for the nephelometric method.
- Reports **FNU** (Formazin Nephelometric Units).
- Widely used internationally and in field instruments.

### Why they disagree

**Colour.** Dissolved coloured material absorbs strongly in the visible range and weakly in the near-infrared. A tea-coloured, humic-rich water therefore absorbs much of the white light source before it can scatter, so **Method 180.1 reads lower than ISO 7027 on coloured water**. In clear water the two agree closely.

Since coloured water is exactly what you find in peaty, forested, and wetland-influenced catchments, the discrepancy is not a corner case — it is systematic across whole regions.

### The practical consequence

**Do not pool NTU and FNU into one column.** In aggregated datasets they frequently already are, because the unit field was dropped during ingestion. The result is a dataset with a method-dependent bias that correlates with catchment type — which is to say, a bias that looks exactly like a real environmental signal.

If pooling is unavoidable, derive a **site-specific conversion** from paired measurements, and treat it as site-specific: it depends on the local colour, and it is not a universal constant.

**Calibration is against formazin** in both methods, or against an approved alternative such as styrene-divinylbenzene beads. That shared calibration standard is why the two units agree in clear water and is also why people wrongly assume they are interchangeable everywhere.

See [Unit, Method, and Instrument Changes Mid-Record](#pit-unit-drift).
