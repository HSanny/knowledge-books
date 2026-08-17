---
id: data-wqp
title: "Water Quality Portal (WQX)"
type: dataset
chapter: datasets
order: 3
summary: "The largest aggregated discrete water quality dataset in the US. Enormous, heterogeneous, and requiring careful metadata handling."
confidence: established
sources: [wqp-docs]
---

**What it is.** A cooperative service of USGS, EPA, and the National Water Quality Monitoring Council aggregating **discrete** water quality samples — laboratory analyses of grab samples — from hundreds of federal, state, tribal, and local agencies. Hundreds of millions of results across tens of thousands of characteristics.

**Access.** Web services at `waterqualitydata.us`, returning CSV or the WQX XML schema. No authentication. Query by location, characteristic, date, organisation, and sample media.

**Complement to continuous data.** This is discrete sampling, so it covers **the parameters no sensor measures** — metals, pesticides, pathogens, specific organics, full nutrient speciation. Its highest-value use alongside sensor data is as the laboratory reference for [surrogate regression](#meth-surrogate-regression) and as occasional ground truth in a [state-space fusion](#meth-state-space) setup.

### The metadata problem, which is severe here

Because it aggregates from hundreds of organisations with different practices, a single characteristic column can contain results produced by **different analytical methods, in different units, with different detection limits, under different QA regimes, at different fractions** (total versus dissolved). Pooling them without reconciliation is a real data-quality bug and is extremely common.

**Fields you must carry through your pipeline and must not drop:**

- `ResultMeasure/MeasureUnitCode` — units
- `ResultAnalyticalMethod/MethodIdentifier` — the analytical method
- `ResultSampleFractionText` — total, dissolved, suspended
- `ResultDetectionConditionText` and detection limit fields — non-detects
- `ResultStatusIdentifier` — preliminary, accepted, validated
- `ActivityMediaSubdivisionName` — surface water, groundwater, etc.

### Non-detects

A large fraction of results are below detection limits. Substituting zero, the detection limit, or half the detection limit — all common — biases every statistic computed downstream. **Censored-data methods** (Kaplan-Meier, regression on order statistics, maximum likelihood for censored data) exist for exactly this and are well documented in the environmental statistics literature. Use them.

### Practical

Downloads are large and slow. Pull incrementally by year and region, cache aggressively, and inspect the metadata distribution of your query before analysing the values.
