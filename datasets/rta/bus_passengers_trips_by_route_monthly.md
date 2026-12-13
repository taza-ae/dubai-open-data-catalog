# Bus Passengers Trips by Route - Monthly

<p dir="rtl" lang="ar">رحلات ركاب الحافلات حسب المسار، شهرياً</p>

Monthly counts of bus passenger trips by route, reported by year and month.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “daily”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/459793](https://data.dubai/en/l/459793) |
| API address | `https://apis.data.dubai/open/rta/rta_bus_passengers_trips_by_route_monthly-open-api` (needs a key from the portal) |
| Dataset key | `rta_bus_passengers_trips_by_route_monthly` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-bus/rta_bus_passengers_trips_by_route_monthly-open` (now opens the portal's home page) |
| First published | 2018-03-07 |

**The publisher's description, first sentence:**

> This dataset provides monthly counts of bus passenger trips (rides) by route in Dubai, reported by year, month, route name, and number of trips.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 10 | mix | primary | year of reporting |
| 2 | `month` | varchar | 3 | mix | primary | month of reporting |
| 3 | `route_name` | varchar | 200 | mix | primary | name of the bus route |
| 4 | `trips` | numeric | 10 | mix |  | number of passengers (rides) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
