# Dubai Taxi Drivers

<p dir="rtl" lang="ar">سائقي سيارات الأجرة في دبي</p>

Monthly counts of taxi drivers by reporting date, operator type, either Dubai Taxi Corporation or a franchisee, and operator name.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | monthly (as published: at source “SFTP - PULL”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/463116](https://data.dubai/en/l/463116) |
| API address | `https://apis.data.dubai/open/rta/rta_dubai_taxi_drivers-open-api` (needs a key from the portal) |
| Dataset key | `rta_dubai_taxi_drivers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_dubai_taxi_drivers-open` (now opens the portal's home page) |
| First published | 2019-09-30 |

**The publisher's description, first sentence:**

> This dataset provides monthly aggregated counts of taxi drivers in Dubai by reporting date, operator type (Dubai Taxi Corporation or franchisee), and operator name.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | date of reporting |
| 2 | `operator_type` | nstring | 200 | mix |  | type of taxi operator whether it is dubai taxi or franchise |
| 3 | `operator_name` | nstring | 200 | mix |  | name of taxi company |
| 4 | `drivers_num` | numeric | 10 | mix |  | number of taxi drivers |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
