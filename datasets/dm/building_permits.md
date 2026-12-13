# Building Permits Applications

<p dir="rtl" lang="ar">طلبات تصاريح البناء</p>

Register of building permit applications from consultants and contractors, with application and permit numbers, project and parcel references, building type, key dates and total area.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 15 |
| Official page | [https://data.dubai/en/l/459475](https://data.dubai/en/l/459475) |
| API address | `https://apis.data.dubai/open/dm/dm_building_permits-open-api` (needs a key from the portal) |
| Dataset key | `dm_building_permits` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-general/dm_building_permits-open` (now opens the portal's home page) |
| First published | 2019-07-03 |

**The publisher's description, first sentence:**

> This dataset provides a register of building permit applications issued to consultants and contractors in Dubai.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `application_id` | decimal | 15,2 | english | primary | primary key of the data set |
| 2 | `project_no` | decimal | 15,2 | english |  | project number |
| 3 | `parcel_id` | decimal | 10,2 | english |  | represents the parcel id in which the building resides |
| 4 | `permit_no` | text | 100 | english |  | permit applicatiojn number |
| 5 | `building_type` | text | 100 | english |  | building type |
| 6 | `approval_date` | date | 29 | english |  | application approval date |
| 7 | `permit_date` | date | 29 | english |  | application permit date |
| 8 | `permit_renewal_date` | date | 29 | english |  | application pemit renewal date |
| 9 | `building_count` | number | 15,0 | english |  | total buildings count on the project |
| 10 | `total_area` | number | 15,0 | english |  | total project area |
| 11 | `application_type_english` | text | 100 | english |  | application type - english |
| 12 | `application_type_arabic` | text | 150 | arabic |  | application type - arabic |
| 13 | `application_status_english` | text | 100 | english |  | application status - english |
| 14 | `application_status_arabic` | text | 100 | arabic |  | application status - arabic |
| 15 | `application_submission_date` | date | 29 | english |  | application submission date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
