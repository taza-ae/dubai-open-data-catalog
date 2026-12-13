# Drivers Population Census

<p dir="rtl" lang="ar">تعداد سائقي المركبات المرخصة</p>

Counts of valid, active driving licences by licence type, age group, nationality and gender.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “daily”; to the portal “monthly”) |
| Format stated | Text File |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/462974](https://data.dubai/en/l/462974) |
| API address | `https://apis.data.dubai/open/rta/rta_drivers_population_census-open-api` (needs a key from the portal) |
| Dataset key | `rta_drivers_population_census` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_drivers_population_census-open` (now opens the portal's home page) |
| First published | 2019-09-30 |

**The publisher's description, first sentence:**

> This dataset provides counts of valid and active driving licenses registered with Dubai’s Roads and Transport Authority (RTA), broken down by license type, age group, nationality, and gender.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `license_type` | varchar | 200 | mix |  | type of driver license (light vehicle, light vehicle (automatic), …etc) |
| 2 | `age_group` | varchar | 50 | mix |  | age group of license owner |
| 3 | `nationality` | varchar | 100 | mix |  | nationality of owner |
| 4 | `gender` | varchar | 200 | mix |  | gender of license owner |
| 5 | `licenses_num` | numeric | 10 | mix |  | number of active licenses |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
