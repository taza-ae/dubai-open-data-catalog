# Taxi Dubai Fleet

<p dir="rtl" lang="ar">أسطول سيارات الأجرة (تاكسي دبي)</p>

Monthly count of taxis in the fleet, by operator type and operator name, with the reporting date.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | monthly (as published: at source “SFTP - PULL”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/469831](https://data.dubai/en/l/469831) |
| API address | `https://apis.data.dubai/open/rta/rta_taxi_dubai_fleet-open-api` (needs a key from the portal) |
| Dataset key | `rta_taxi_dubai_fleet` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_taxi_dubai_fleet-open` (now opens the portal's home page) |
| First published | 2019-11-04 |

**The publisher's description, first sentence:**

> This dataset provides monthly aggregated figures on the Taxi Dubai fleet, detailing fleet size by operator type and operator name, with the corresponding reporting date.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | date of reporting |
| 2 | `operator_type` | nstring | 200 | mix |  | type of taxi operator whether it is dubai taxi or franchise |
| 3 | `operator_name` | nstring | 200 | mix |  | name of taxi company |
| 4 | `fleet_size` | numeric | 10 | mix |  | number of taxi in fleet |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
