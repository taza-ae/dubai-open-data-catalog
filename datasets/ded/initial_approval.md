# Initial Approvals for Businesses in Dubai Mainland

<p dir="rtl" lang="ar">الموافقات الأولية لأنشطة الأعمال في البر الرئيسي لدبي</p>

Records of initial approvals issued for business activities in mainland Dubai, with approval number, issue and expiry dates, legal type and licence category.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 14 |
| Official page | [https://data.dubai/en/l/465196](https://data.dubai/en/l/465196) |
| API address | `https://apis.data.dubai/open/ded/ded_initial_approval-open-api` (needs a key from the portal) |
| Dataset key | `ded_initial_approval` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-approvals/ded_initial_approval-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides records of initial approvals issued for business activities in Dubai Mainland.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `initial_approval_no` | number | 10 | english | primary | initial approval number |
| 2 | `issue_date` | date |  | english |  | issue date |
| 3 | `expiry_date` | date |  | english |  | expiry date |
| 4 | `legal_type_code` | number | 2 | english |  | legal type code |
| 5 | `legal_type_desc_ar` | varchar2 | 60 | arabic |  | legal type description (e.g. sole establishment, llc etc..) |
| 6 | `legal_type_desc_en` | varchar2 | 60 | english |  | legal type description (e.g. sole establishment, llc etc..) |
| 7 | `license_category_code` | char | 2 | english |  | license category code |
| 8 | `license_category_ar` | varchar2 | 30 | arabic |  | license category description (e.g. professional, commercial etc..) |
| 9 | `license_category_en` | varchar2 | 30 | english |  | license category description (e.g. professional, commercial etc..) |
| 10 | `main_license_number` | number | 10 | english |  | main license number (in case of branch) |
| 11 | `destination_owner_code` | number | 2 | english |  | issuing authority code |
| 12 | `destination_owner_ar` | varchar2 | 50 | arabic |  | issuing authority name |
| 13 | `destination_owner_en` | varchar2 | 50 | english |  | issuing authority name |
| 14 | `license_number` | number | 10 | mix |  | issuing authority name |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
