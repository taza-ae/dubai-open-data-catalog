# Registry of Corporates in the Dubai Engineering Qualification System

<p dir="rtl" lang="ar">سجل الشركات في نظام دبي للتأهيل الهندسي</p>

Registry of corporates in the Dubai Engineering Qualification System, with Arabic and English names, licence number, importer code, contact details and status.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 15 |
| Official page | [https://data.dubai/en/l/462746](https://data.dubai/en/l/462746) |
| API address | `https://apis.data.dubai/open/dm/dm_deq_corporates-open-api` (needs a key from the portal) |
| Dataset key | `dm_deq_corporates` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_deq_corporates-open` (now opens the portal's home page) |
| First published | 2021-07-29 |

**The publisher's description, first sentence:**

> A registry of corporates in the Dubai Engineering Qualification System of Dubai Municipality, including company names (Arabic/English), license number, importer code, contact details, and status information.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 20 | english | primary | id |
| 2 | `description_ar` | nvarchar | 1000 | arabic |  | corproate arabic name |
| 3 | `description_en` | nvarchar | 1000 | english |  | corporate english name |
| 4 | `license_no` | nvarchar | 40 | english |  | license number |
| 5 | `postal_address` | nvarchar | 500 | mix |  | postal address |
| 6 | `telephone` | nvarchar | 60 | english |  | telephone no |
| 7 | `email_id` | nvarchar | 300 | english |  | email address |
| 8 | `importer_code` | nvarchar | 40 | english |  | importer code |
| 9 | `status` | nvarchar | 200 | english |  | status |
| 10 | `status_desc_ar` | nvarchar | 1000 | arabic |  | status arabic description |
| 11 | `status_desc_en` | nvarchar | 1000 | english |  | status english description |
| 12 | `env_expirydate` | date | 10 | english |  | environment expiry date |
| 13 | `env_permit` | nvarchar | 120 | english |  | environment permit number |
| 14 | `fax_no` | nvarchar | 400 | english |  | fax number |
| 15 | `mobile_no` | nvarchar | 400 | english |  | mobile no |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
