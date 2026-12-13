# Bus Routes

<p dir="rtl" lang="ar">خطوط/ مسارات الحافلات</p>

Public bus routes with route name, type and direction, listing each stop in order along the route.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “under demand”; to the portal “Daily”) |
| Format stated | Text File |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/460261](https://data.dubai/en/l/460261) |
| API address | `https://apis.data.dubai/open/rta/rta_bus_routes-open-api` (needs a key from the portal) |
| Dataset key | `rta_bus_routes` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-bus/rta_bus_routes-open` (now opens the portal's home page) |
| First published | 2018-04-20 |

**The publisher's description, first sentence:**

> This dataset provides route-level information for public bus services, including route name and type, direction, and the sequence of stops with stop names and stop order.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `route_name` | varchar | 200 | mix | primary | bus route name |
| 2 | `route_type` | varchar | 200 | mix | primary | bus route type |
| 3 | `direction` | varchar | 40 | mix | primary | direction of route |
| 4 | `stop_name` | varchar | 200 | mix | primary | bus stop name |
| 5 | `stop_number` | int | 32 | mix | primary | order of bus stop in route |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
