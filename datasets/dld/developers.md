# Developers Recorded in Dubai Land Department

<p dir="rtl" lang="ar">المطورون المسجلون في دائرة الأراضي والأملاك</p>

Register of developers recorded by the Dubai Land Department, with identifiers, Arabic and English names, registration date and licensing source.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 22 |
| Official page | [https://data.dubai/en/l/462802](https://data.dubai/en/l/462802) |
| API address | `https://apis.data.dubai/open/dld/dld_developers-open-api` (needs a key from the portal) |
| Dataset key | `dld_developers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_developers-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides a register of developers recorded in Dubai Land Department systems, including developer identifiers, Arabic and English names, registration dates, and key licensing details.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `participant_id` | number | 10 | english |  | number generated through the system |
| 2 | `developer_id` | number | 10 | english |  | number generated through the system |
| 3 | `developer_number` | number | 38 | english |  | number generated through the system |
| 4 | `developer_name_ar` | nvarchar2 | 200 | arabic |  | developer_name_ar |
| 5 | `developer_name_en` | nvarchar2 | 200 | english |  | developer_name_en |
| 6 | `registration_date` | date |  | english |  | registration_date |
| 7 | `license_source_id` | number | 10 | english |  | issuer id |
| 8 | `license_source_ar` | nvarchar2 | 200 | arabic |  | ded/fz |
| 9 | `license_source_en` | nvarchar2 | 200 | english |  | ded/fz |
| 10 | `license_type_id` | number | 10 | english |  | number generated through the system |
| 11 | `license_type_ar` | nvarchar2 | 100 | arabic |  | if fz |
| 12 | `license_type_en` | nvarchar2 | 100 | english |  | if fz |
| 13 | `license_number` | nvarchar2 | 50 | english |  | license_number |
| 14 | `license_issue_date` | date |  | english |  | license_issue_date |
| 15 | `license_expiry_date` | date |  | english |  | license_expiry_date |
| 16 | `chamber_of_commerce_no` | varchar2 | 20 | english |  | chamber_of_commerce_no |
| 17 | `legal_status` | number | 38 | english |  | determined by the legal form of a license as follows: a business license, a limited liability company, |
| 18 | `legal_status_ar` | nvarchar2 | 100 | arabic |  | legal_status_ar |
| 19 | `legal_status_en` | nvarchar2 | 100 | english |  | legal_status_en |
| 20 | `webpage` | nvarchar2 | 100 | english |  | webpage |
| 21 | `phone` | nvarchar2 | 50 | english |  | phone |
| 22 | `fax` | nvarchar2 | 50 | english |  | fax |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
