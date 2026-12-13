# Projects Information

<p dir="rtl" lang="ar">معلومات المشاريع</p>

Project-level information with project number, status, key dates, parcel identifier, consultants, contractors, licence numbers and applicant type.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Columns | 18 |
| Official page | [https://data.dubai/en/l/467616](https://data.dubai/en/l/467616) |
| API address | `https://apis.data.dubai/open/dm/dm_project_information-open-api` (needs a key from the portal) |
| Dataset key | `dm_project_information` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-licenses/dm_project_information-open` (now opens the portal's home page) |
| First published | 2019-07-29 |

**The publisher's description, first sentence:**

> This dataset provides project-level information published by Dubai Municipality, including key dates (creation, permit, start, expected and actual completion), project number, parcel ID, and project status.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `project_no` | number | 22 | english | primary | project number |
| 2 | `consultant_english` | text | 600 | english |  | consultant name in english |
| 3 | `consultant_arabic` | text | 600 | arabic |  | consultant name in arabic |
| 4 | `contractor_english` | text | 600 | english |  | contractor name - english |
| 5 | `contractor_arabic` | text | 600 | arabic |  | contractor name - arabic |
| 6 | `project_status_english` | text | 100 | english |  | project status - english |
| 7 | `project_status_arabic` | text | 100 | arabic |  | project status - arabic |
| 8 | `project_creation_date` | date |  | english |  | project creation date |
| 9 | `project_completion_date` | date |  | english |  | project work completion date |
| 10 | `parcel_id` | decimal | 17,10 | english |  | parcel id |
| 11 | `related_entity_name_en` | text | 100 | english |  | project related entity - developer name |
| 12 | `related_entity_name_ar` | text | 100 | english |  | project related entity - developer name |
| 13 | `applicanttype` | text | 100 | english |  | applicant type |
| 14 | `consultant_license_no` | text | 25 | english |  | consultant license number |
| 15 | `contractor_license_no` | text | 25 | english |  | contractor license number |
| 16 | `permit_date` | date |  | english |  | the first permit issued date on the project |
| 17 | `work_start_date` | date |  | english |  | project work started date |
| 18 | `expected_completion_date` | date |  | english |  | expected project completion date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
