# Marine Fleet by all Types - Monthly

<p dir="rtl" lang="ar">الأسطول البحري بأنواعه - شهري</p>

Monthly counts of Dubai's marine fleet by transportation mode and vessel type, with the reporting date.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/465740](https://data.dubai/en/l/465740) |
| API address | `https://apis.data.dubai/open/rta/rta_marine_fleet_by_all_type_monthly-open-api` (needs a key from the portal) |
| Dataset key | `rta_marine_fleet_by_all_type_monthly` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-marine/rta_marine_fleet_by_all_type_monthly-open` (now opens the portal's home page) |
| First published | 2023-10-05 |

**The publisher's description, first sentence:**

> This dataset provides monthly aggregated counts of Dubai’s marine fleet by transportation mode and vessel type, with the reporting date and fleet size.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | english | primary | date of reporting |
| 2 | `transportation_mode` | nvarchar | 200 | english | primary | type of marine transportation |
| 3 | `transportation_type` | nvarchar | 400 | english | primary | type of marine vessel |
| 4 | `fleet_size_marine` | numeric | 4 | english |  | number of vessels in fleet |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
