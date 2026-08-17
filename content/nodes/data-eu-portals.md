---
id: data-eu-portals
title: "European and National Open Water Data"
type: dataset
chapter: datasets
order: 9
summary: "Beyond the US. Coverage and consistency vary, but the volume available free is substantial."
confidence: typical
sources: [copernicus-marine, wqp-docs]
---

The US portals are the most convenient, but they are not the only option, and non-US sites are frequently better matched to a given problem.

### Europe

**EEA Waterbase** — the European Environment Agency's aggregated water quality database, covering rivers, lakes, groundwater, and transitional and coastal waters across member states. Discrete data, reported through national programmes, with the same **heterogeneity and metadata caveats** as any aggregated source.

**WISE (Water Information System for Europe)** — the broader information framework, including Water Framework Directive reporting: status classifications, pressures, and monitoring site registries. Useful for context and for labels — WFD ecological status classes are one of the few widely available expert-assigned labels for water bodies.

**Copernicus Land and Marine services** — satellite and modelled products, see [Copernicus Marine Service](#data-copernicus).

### National services worth knowing

Many national agencies publish continuous river data with APIs comparable to the USGS service — the UK Environment Agency's Hydrology and real-time flood-monitoring APIs are a good example, as are the equivalent services in Australia, Canada, and several EU states. Coverage of *water quality* parameters is generally thinner than coverage of flow and level.

### What to check before committing to any national source

1. **Is it continuous sensor data or discrete samples?** Determines what you can model.
2. **What is the temporal resolution and the latency?**
3. **Are quality flags published?** Without them you cannot filter instrument artifacts.
4. **Is historical data revised?** If so, a real-time model must be trained on the unrevised version.
5. **Are units and methods documented per record?** See [Unit, Method, and Instrument Changes](#pit-unit-drift).
6. **What is the licence?** Most are open, but attribution and redistribution terms vary.

### The practical recommendation

**Prefer a local source over a distant one even at the cost of convenience.** A model built on data from your own region, climate, and regulatory regime will transfer to your problem far better than one built on convenient foreign data. See [Assuming a Model Transfers Between Sites](#pit-station-transfer).
