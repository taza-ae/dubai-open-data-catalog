# Parking Rates

<p dir="rtl" lang="ar">تعرفة مواقف المركبات</p>

Parking tariffs by zone, giving the fare for each parking duration, reported by year and month.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “upon policy changes”; to the portal “On Demand”) |
| Format stated | Text File |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/466777](https://data.dubai/en/l/466777) |
| API address | `https://apis.data.dubai/open/rta/rta_parking_rates-open-api` (needs a key from the portal) |
| Dataset key | `rta_parking_rates` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-parking/rta_parking_rates-open` (now opens the portal's home page) |
| First published | 2018-03-08 |

**The publisher's description, first sentence:**

> This dataset provides parking tariff information by parking zone, including the applicable fare amount and parking duration, reported by month and year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | int |  | english |  | year of reporting |
| 2 | `month` | varchar | 3 | english |  | month of reporting |
| 3 | `zone` | varchar | 200 | english |  | parking zone number |
| 4 | `duration` | float |  | english |  | duration of parking pass |
| 5 | `fare` | float |  | english |  | parking rate amount |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
