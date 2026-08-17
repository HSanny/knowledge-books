---
id: data-your-own
title: "Your Own Data: The Collection Checklist"
type: dataset
chapter: datasets
order: 10
summary: "The channels to log from day one. Most of them are free, and their absence is what usually limits the project."
confidence: typical
sources: []
---

Public data is for learning the domain. Your model will be built on your own data, and what you log now determines what is possible later. The items below are cheap or free, and their absence is the most common ceiling on water modelling projects.

### Log these, from day one

**Sensor data**

- [ ] All channels at the **highest resolution the loggers support**, not the resolution you currently think you need. Downsampling later is free; upsampling is impossible.
- [ ] **Raw values as well as processed ones** — raw conductivity as well as specific conductance, raw fluorescence as well as calibrated concentration.
- [ ] **Quality flags** from the instrument, including echo strength, signal quality, and diagnostic codes. These are usually discarded at the SCADA layer and are among the most useful channels available.

**Instrument state**

- [ ] Every **service visit**: timestamp, as-found reading, post-cleaning reading, standard value, post-calibration reading, electrode slope, parts replaced, serial numbers.
- [ ] **Wiper cycle** timestamps and counts.
- [ ] Sensor **cap and membrane** installation dates.
- [ ] Firmware and configuration changes, **including range and averaging settings**.

**Operational data**

- [ ] Pump and blower **status, speed, and power draw**.
- [ ] **Valve positions** and operator actions.
- [ ] **Setpoints** and every change to them.
- [ ] Chemical **dosing rates**.
- [ ] **Feed schedules** in aquaculture; **production schedules** in industry.
- [ ] Deliberate interventions: algicide, disinfectant, salt addition, water exchange.

**Context**

- [ ] Local **weather**, or the identity of the nearest station you will pull from.
- [ ] Operator **observations and notes**, timestamped. Water colour, smell, foam, fish behaviour, visible discharge. These are the labels you will wish you had.

**Events**

- [ ] A structured **event log** with start time, end time, type, and severity. This is your ground truth, and it cannot be reconstructed later.

### The three that are most often missing and most often decisive

**Maintenance records, control actions, and operator observations.** None require new instrumentation. All are frequently kept on paper, in someone's memory, or not at all. Digitising them is usually the highest-return first step in a water modelling project, ahead of any new sensor and far ahead of any new model.
