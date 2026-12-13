# Projects Buildings Information

<p dir="rtl" lang="ar">معلومات مباني المشاريع</p>

Building-level information for municipality projects, with project number, building identifier, construction stage in English and Arabic and estimated building cost.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/467604](https://data.dubai/en/l/467604) |
| API address | `https://apis.data.dubai/open/dm/dm_project_building_information-open-api` (needs a key from the portal) |
| Dataset key | `dm_project_building_information` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-licenses/dm_project_building_information-open` (now opens the portal's home page) |
| First published | 2019-08-04 |

**The publisher's description, first sentence:**

> This dataset provides building-level information for Dubai Municipality projects, including the project and building reference numbers, construction stage (in English and Arabic), and estimated building cost.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `project_no` | number | 22 | english | primary | project number |
| 2 | `building_id` | number | 22 | english | primary | building reference number |
| 3 | `building_construction_stage_e` | text | 900 | english |  | building construction work stage - english |
| 4 | `building_construction_stage_a` | text | 900 | arabic |  | building construction work stage arabic |
| 5 | `building_cost` | number | 22 | english |  | building cost |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
