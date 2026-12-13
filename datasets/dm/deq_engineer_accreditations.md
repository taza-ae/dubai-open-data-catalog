# Engineers Accreditations under the Dubai Engineering Qualification System

<p dir="rtl" lang="ar">اعتماد المهندسين وفقا لنظام دبي للتأهيل الهندسي</p>

Records of engineer accreditations under the Dubai Engineering Qualification System, with engineer ID, accreditation date and number, activity and grade.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/462778](https://data.dubai/en/l/462778) |
| API address | `https://apis.data.dubai/open/dm/dm_deq_engineer_accreditations-open-api` (needs a key from the portal) |
| Dataset key | `dm_deq_engineer_accreditations` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_deq_engineer_accreditations-open` (now opens the portal's home page) |
| First published | 2021-07-29 |

**The publisher's description, first sentence:**

> This dataset provides records of engineers’ accreditations under the Dubai Engineering Qualification System of Dubai Municipality, including engineer identifiers, accreditation dates and numbers, activity codes/descriptions (Arabic and English), and assigned grade codes/descriptions.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 30 | english | primary | id |
| 2 | `pusr_id` | nvarchar | 1000 | english |  | engineer id |
| 3 | `accredited_on` | nvarchar | 3000 | english |  | date of accreditation |
| 4 | `accredtation_no` | nvarchar | 40 | english |  | accreditation no |
| 5 | `activity_code` | numeric | 30 | english |  | activity code |
| 6 | `activity_ded_code` | numeric | 30 | english |  | activity ded code |
| 7 | `activity_desc_ar` | nvarchar | 1000 | arabic |  | activity arabic description |
| 8 | `activity_desc_en` | nvarchar | 1000 | english |  | activity english description |
| 9 | `grade_code` | numeric | 30 | english |  | grade code |
| 10 | `grade_desc_ar` | nvarchar | 1000 | arabic |  | grade arabic description |
| 11 | `grade_desc_en` | nvarchar | 1000 | english |  | grade english description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
