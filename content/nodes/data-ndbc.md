---
id: data-ndbc
title: "NOAA National Data Buoy Center"
type: dataset
chapter: datasets
order: 4
summary: "Marine and Great Lakes buoy observations. The reference dataset for coastal and marine context."
confidence: established
sources: [ndbc]
---

**What it is.** NOAA's network of moored buoys and coastal stations reporting meteorological and oceanographic observations: wind speed and direction, gusts, wave height and period, air and sea surface temperature, barometric pressure, and at some stations salinity, dissolved oxygen, and water level.

**Access.** Files at `ndbc.noaa.gov`, both real-time (typically the last 45 days) and historical archives by station and year, in fixed-width text. Simple, stable, and free.

**Why it matters for water sensing.** For [marine cages and coastal sites](#ctx-marine-cage), the relevant drivers are ambient and advective. Wind, waves, and sea temperature are exactly the exogenous variables you need, and the buoy network gives them free at hourly or better resolution.

**Wind is the workhorse variable.** It drives reaeration, resuspension, mixing, stratification breakdown, and cyanobacterial surface accumulation. Adding a nearby buoy's wind record to almost any coastal or large-lake model is cheap and usually productive.

### Practical notes

- **Missing data is encoded as sentinel values** — 99.0, 999.0, 9999.0 depending on the field. Treat these as missing rather than as numbers; failing to do so produces spectacular outliers that are easy to spot but easier still to miss in an automated pipeline.
- **Station outages are common and can be long**, especially after storms — the same storms you most want to analyse. See [Data Gap / Dropout](#sig-dropout).
- **Distance matters.** Wind at a buoy 40 km offshore is not wind at your cage site. Use it as a covariate and expect an imperfect relationship, or interpolate from several stations.
- **Records are long** — many stations have decades of data, which is valuable for establishing climatology and for detecting trends.
