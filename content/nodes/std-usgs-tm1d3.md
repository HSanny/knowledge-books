---
id: std-usgs-tm1d3
title: "USGS TM 1-D3 — Continuous Monitor Procedures"
type: standard
chapter: standards
order: 5
summary: "The operating manual for continuous water-quality monitoring. If you read one primary source, read this one."
confidence: established
sources: [usgs-tm1d3, usgs-ofr-chimp]
---

**What it is.** USGS Techniques and Methods report 1-D3, *Guidelines and Standard Procedures for Continuous Water-Quality Monitors: Station Operation, Record Computation, and Data Reporting* (2006), superseding the earlier WRI 00-4252. It is the closest thing this field has to a definitive operating manual.

### What it covers

- **Site and monitor selection**, including how to establish that a fixed sensor location is representative of the cross-section — a question that is usually assumed away and occasionally invalidates an entire record.
- **Field procedures** for calibration, cleaning, and cross-section checks.
- **Fouling and calibration drift corrections**, with the procedure for computing them from as-found and post-cleaning readings and distributing them across the service interval. See [Fouling and Drift Correction](#meth-drift-correction).
- **Data rating criteria** — the basis for classifying records as excellent, good, fair, or poor according to the magnitude of corrections applied, with parameter-specific thresholds.
- **Record computation and publication**, including how corrected records and their qualifiers should be reported.

### Why it matters for modelling specifically

Three things in it change how you should handle data:

1. **The correction procedure** is the difference between modelling water and modelling maintenance. See [Learning the Maintenance Schedule](#pit-maintenance-leak).
2. **The data rating scheme** gives a per-period quality assessment that maps naturally onto **sample weights** in a model. Most pipelines discard it.
3. **The recognition that data quality varies within a service interval** — worse just before a visit, better just after — is the justification for time-varying uncertainty, which very few water models implement.

### A caution about published USGS records

Approved records have been **retrospectively corrected** using information from service visits that occurred *after* the data was collected. That is correct practice for a published archive and it is future information from the perspective of a real-time model. If you are building an operational system, train on the **uncorrected or provisional** version, or accept that your validation is optimistic. See [Random Splits and Temporal Leakage](#pit-temporal-leakage).

Related USGS guidance covers turbidity-based suspended-sediment computation (TM 1-D5) and optical nitrate sensor operation, and follows the same structure.
