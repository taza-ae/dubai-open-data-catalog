# Corporate Practice Permit within Dubai Engineering Qualification System

<p dir="rtl" lang="ar">تصاريح مزاولة الأعمال وفقا لنظام دبي للتأهيل الهندسي</p>

Records of corporate practice permits under the Dubai Engineering Qualification System, with permit and corporate IDs, issue and expiry dates, accredited engineers and status.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 13 |
| Official page | [https://data.dubai/en/l/462698](https://data.dubai/en/l/462698) |
| API address | `https://apis.data.dubai/open/dm/dm_deq_corporate_practice_permit-open-api` (needs a key from the portal) |
| Dataset key | `dm_deq_corporate_practice_permit` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_deq_corporate_practice_permit-open` (now opens the portal's home page) |
| First published | 2021-07-29 |

**The publisher's description, first sentence:**

> This dataset provides records of corporate practice permits within the Dubai Engineering Qualification System of Dubai Municipality, including permit identifiers, corporate IDs, issue and expiry dates, permit names in Arabic and English, classification, main activity code, and the number of …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | number | 30 | english | primary | id |
| 2 | `corp_id` | number | 30 | english |  | corporate id |
| 3 | `issue_date` | date | 10 | english |  | practice permit issue date |
| 4 | `expiry_date` | date | 10 | english |  | practice permit expiry date |
| 5 | `accredited_engineers` | number | 38,2 | english |  | number of accredited engineers |
| 6 | `status` | nvarchar | 200 | english |  | status |
| 7 | `status_desc_ar` | nvarchar | 200 | arabic |  | status arabic description |
| 8 | `status_desc_en` | nvarchar | 200 | english |  | status english description |
| 9 | `name_ar` | nvarchar | 200 | arabic |  | permit arabic name |
| 10 | `name_en` | nvarchar | 200 | english |  | permit english name |
| 11 | `classification` | number | 10 | english |  | permit classification |
| 12 | `automatic_suspension` | number | 30 | english |  | is automatic suspended |
| 13 | `mac_code` | number | 30 | english |  | main activity code (1-consultant, 2-contractor, 3-supplier) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
