# Free Zone Companies Licensing

<p dir="rtl" lang="ar">ترخيص شركات المناطق الحرة المسجلة لدى دائرة الأراضي والأملاك</p>

Licensing and contact details of free zone companies registered with the Dubai Land Department, with names, licence source, licence number and issue and expiry dates.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 12 |
| Official page | [https://data.dubai/en/l/464226](https://data.dubai/en/l/464226) |
| API address | `https://apis.data.dubai/open/dld/dld_free_zone_companies_licensing-open-api` (needs a key from the portal) |
| Dataset key | `dld_free_zone_companies_licensing` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-licenses/dld_free_zone_companies_licensing-open` (now opens the portal's home page) |
| First published | 2020-06-23 |

**The publisher's description, first sentence:**

> This dataset provides licensing and contact details for free zone companies registered with the Dubai Land Department (DLD), including company identifiers, Arabic and English names, license source, license number, and issue/expiry dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `fz_company_number` | nvarchar | 10 | english | primary | free zone company code |
| 2 | `fz_company_name_ar` | nvarchar | 200 | arabic | primary | free zone company name in arabic |
| 3 | `fz_company_name_en` | nvarchar | 200 | english | primary | free zone company name in english |
| 4 | `license_source_id` | numeric | 10 | english |  | the source code of the license ( the authority that issued the licenses) |
| 5 | `license_source_ar` | nvarchar | 200 | arabic |  | trade license source in arabic |
| 6 | `license_source_en` | nvarchar | 200 | english |  | trade license source in english |
| 7 | `license_number` | nvarchar | 20 | english |  | trade license number |
| 8 | `license_issue_date` | date | 10 | english |  | trade license issue date |
| 9 | `license_expiry_date` | date | 10 | english |  | trade license expiry date |
| 10 | `email` | nvarchar | 200 | english |  | real estate office email |
| 11 | `webpage` | nvarchar | 200 | english |  | web page address |
| 12 | `phone` | numeric | 15 | english |  | free zone company phone no |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
