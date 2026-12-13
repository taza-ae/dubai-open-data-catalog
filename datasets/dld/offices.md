# Real Estate Offices

<p dir="rtl" lang="ar">تفاصيل المكاتب العقارية</p>

Registry of real estate offices, with office identifiers, economic activity types, licence source, number and issue and expiry dates, branch flag and contact details.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 18 |
| Official page | [https://data.dubai/en/l/466681](https://data.dubai/en/l/466681) |
| API address | `https://apis.data.dubai/open/dld/dld_offices-open-api` (needs a key from the portal) |
| Dataset key | `dld_offices` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_offices-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides key registry details for real-estate offices in Dubai, including office identifiers, Dubai Department of Economy and Tourism (DET) activity types and codes, licensing source and license dates, and available contact information.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `participant_id` | number | 10 | english |  | number generated through the system |
| 2 | `real_estate_id` | number | 10 | english |  | number generated through the system |
| 3 | `real_estate_number` | number | 38 | english |  | real_estate_number |
| 4 | `license_source_id` | number | 10 | english |  | number generated through the system |
| 5 | `license_source_ar` | nvarchar2 | 200 | arabic |  | license_source_ar |
| 6 | `license_source_en` | nvarchar2 | 200 | english |  | license_source_en |
| 7 | `license_number` | nvarchar2 | 50 | english |  | license_number |
| 8 | `license_issue_date` | date |  | english |  | license_issue_date |
| 9 | `license_expiry_date` | date |  | english |  | license_expiry_date |
| 10 | `is_branch` | number | 38 | english |  | is_branch |
| 11 | `main_office_id` | number | 10 | english |  | number generated through the system |
| 12 | `webpage` | nvarchar2 | 200 | english |  | webpage |
| 13 | `phone` | nvarchar2 | 100 | english |  | phone |
| 14 | `fax` | nvarchar2 | 30 | english |  | fax |
| 15 | `activity_type_id` | number | 4 | english |  | number generated through the system |
| 16 | `ded_activity_code` | number | 10 | english |  | ded_activity_code |
| 17 | `activity_type_ar` | nvarchar2 | 100 | arabic |  | ded_activity_ar |
| 18 | `activity_type_en` | nvarchar2 | 100 | english |  | ded_activity_en |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
