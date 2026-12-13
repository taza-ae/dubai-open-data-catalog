# Trade License Master in Dubai's Mainland

<p dir="rtl" lang="ar">سجل الرخص التجارية المركزي في البر الرئيسي لدبي</p>

Master reference of business trade licences issued in mainland Dubai, with licence number, category, status, issuing authority, related approval and registration numbers and dates.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: at source “Weekly”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 18 |
| Official page | [https://data.dubai/en/l/465500](https://data.dubai/en/l/465500) |
| API address | `https://apis.data.dubai/open/ded/ded_license_master-open-api` (needs a key from the portal) |
| Dataset key | `ded_license_master` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-licenses/ded_license_master-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> The master reference for business trade licenses issued in mainland Dubai.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `license_number` | number | 10 | english | primary | trade license number issued by ded |
| 2 | `issue_authority_code` | number | 2 | english |  | licensing authority code |
| 3 | `issue_authority_desc_ar` | varchar2 | 50 | arabic |  | licensing authority description |
| 4 | `issue_authority_desc_en` | varchar2 | 50 | english |  | licensing authority description |
| 5 | `issue_authority_license_number` | varchar2 | 30 | english |  | trade license number issued by licensing authority |
| 6 | `initial_approval_number` | number | 10 | english |  | initial approval number |
| 7 | `commerce_register_serial_number` | number | 10 | english |  | commercial register number issued by ded |
| 8 | `chamber_of_commerce_number` | number | 10 | english |  | chamber of commerce (dcci) registration number |
| 9 | `trade_name_serial_number` | number | 9 | english |  | trade name serial number |
| 10 | `issue_date` | date |  | english |  | issue date of the license |
| 11 | `expiry_date` | date |  | english |  | expiry date of the license |
| 12 | `cancel_date` | date |  | english |  | cancelation date of the license (if license is canceled) |
| 13 | `license_status_code` | char | 2 | english |  | license status code |
| 14 | `license_status_desc_ar` | varchar2 | 150 | arabic |  | license status description |
| 15 | `license_status_desc_en` | varchar2 | 150 | english |  | license status description |
| 16 | `license_category_code` | char | 2 | english |  | license category code |
| 17 | `license_category_desc_ar` | varchar2 | 30 | arabic |  | license category description (e.g. professional, commercial etc..) |
| 18 | `license_category_desc_en` | varchar2 | 30 | english |  | license category description (e.g. professional, commercial etc..) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
