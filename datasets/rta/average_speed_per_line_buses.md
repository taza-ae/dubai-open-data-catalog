# Average Speed of Buses for Each Line

<p dir="rtl" lang="ar">متوسط السرعة لخطوط الحافلات</p>

Average operating speed of buses by date, route and direction, service type and hourly time band.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “under demand”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/459282](https://data.dubai/en/l/459282) |
| API address | `https://apis.data.dubai/open/rta/rta_average_speed_per_line_buses-open-api` (needs a key from the portal) |
| Dataset key | `rta_average_speed_per_line_buses` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-bus/rta_average_speed_per_line_buses-open` (now opens the portal's home page) |
| First published | 2018-03-07 |

**The publisher's description, first sentence:**

> This dataset provides the average operating speed of Dubai bus services by date, route/line and direction, service type, and hourly time-period band.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `date` | date |  | mix |  | date of average speed for the line |
| 2 | `time_period` | varchar | 20 | mix |  | time period band (e.g. 1:00 - 2:00) |
| 3 | `route_name` | varchar | 200 | mix |  | line/route name (e.g. f11, e101, 43,…etc.) |
| 4 | `route_direction` | varchar | 200 | mix |  | route direction (e.g. wasl park 2,2 -> iranian hospital 2,2) |
| 5 | `service_type` | varchar | 650 | mix |  | service type (e.g. urban, feeder,…etc.) |
| 6 | `average_speed` | numeric | 9,3 | mix |  | average speed of route and direction |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
