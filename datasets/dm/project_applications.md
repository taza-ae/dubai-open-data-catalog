# Projects Permit Applications

<p dir="rtl" lang="ar">طلبات تصاريح المشاريع</p>

Project-level permit applications, with project and application numbers, application type and status in English and Arabic, and submission and processing completion dates.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/467586](https://data.dubai/en/l/467586) |
| API address | `https://apis.data.dubai/open/dm/dm_project_applications-open-api` (needs a key from the portal) |
| Dataset key | `dm_project_applications` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-registration/dm_project_applications-open` (now opens the portal's home page) |
| First published | 2021-05-27 |

**The publisher's description, first sentence:**

> This dataset provides project-level permit application details from Dubai Municipality, including project and application numbers, submission and completion dates, application types, and application statuses in both English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `project_no` | number | 22 | english |  | project number |
| 2 | `application_no` | text | 100 | english | primary | permit application number |
| 3 | `application_type_english` | text | 100 | english |  | application type - english |
| 4 | `application_type_arabic` | text | 150 | arabic |  | application type - arabic |
| 5 | `application_status_english` | text | 100 | english |  | application status - english |
| 6 | `application_status_arabic` | text | 100 | arabic |  | application status - arabic |
| 7 | `application_submission_date` | date | 10 | english |  | application submission date |
| 8 | `app_processing_completion_date` | date | 10 | english |  | application completion date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
