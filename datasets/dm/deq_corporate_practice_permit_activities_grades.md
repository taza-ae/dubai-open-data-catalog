# Corporate Practice Permits in the Dubai Engineering Qualification System: Activities and Grades

<p dir="rtl" lang="ar">تصاريح مزاولة المهنة للشركات في نظام دبي للتأهيل الهندسي: الأنشطة والدرجات</p>

Activities and grades attached to each corporate practice permit under the Dubai Engineering Qualification System, with activity codes and Arabic and English descriptions.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/462726](https://data.dubai/en/l/462726) |
| API address | `https://apis.data.dubai/open/dm/dm_deq_corporate_practice_permit_activities_grades-open-api` (needs a key from the portal) |
| Dataset key | `dm_deq_corporate_practice_permit_activities_grades` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_deq_corporate_practice_permit_activities_grades-open` (now opens the portal's home page) |
| First published | 2021-07-29 |

**The publisher's description, first sentence:**

> This dataset provides the activity and grade details associated with Corporate Practice Permits in the Dubai Engineering Qualification System, including activity codes (Dubai Municipality and DET), multilingual activity descriptions, and corresponding grade codes and descriptions.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 30 | english | primary | id |
| 2 | `prmts_id` | numeric | 30 | english |  | permit id |
| 3 | `activity_code` | numeric | 30 | english |  | activity code |
| 4 | `activity_ded_code` | numeric | 30 | english |  | activity ded code |
| 5 | `activity_desc_ar` | nvarchar | 1000 | arabic |  | activity arabic description |
| 6 | `activity_desc_en` | nvarchar | 1000 | english |  | activity english description |
| 7 | `grade_code` | numeric | 30 | english |  | grade code |
| 8 | `grade_desc_ar` | nvarchar | 1000 | arabic |  | grade arabic description |
| 9 | `grade_desc_en` | nvarchar | 1000 | english |  | grade english description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
