# Public Transport Trips by Type of Transport - Monthly

<p dir="rtl" lang="ar">رحلات النقل العام حسب نوع النقل - شهرياً</p>

Monthly counts of public transport trips by type of transport, reported by year and month.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “daily”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/467864](https://data.dubai/en/l/467864) |
| API address | `https://apis.data.dubai/open/rta/rta_public_transport_trips_by_type_of_transport_month-open-api` (needs a key from the portal) |
| Dataset key | `rta_public_transport_trips_by_type_of_transport_month` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-public-transports/rta_public_transport_trips_by_type_of_transport_month-open` (now opens the portal's home page) |
| First published | 2018-03-08 |

**The publisher's description, first sentence:**

> This dataset provides monthly statistics on the number of public transport trips in Dubai, broken down by transport type and reported by year and month.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 10 | mix |  | year of reporting |
| 2 | `month` | varchar | 3 | mix |  | month of reporting |
| 3 | `transport_type` | varchar | 200 | mix |  | type of transport |
| 4 | `trips` | numeric | 10 | mix |  | number of passengers (rides) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
