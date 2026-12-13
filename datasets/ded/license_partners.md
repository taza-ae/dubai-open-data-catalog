# Trade Licenses Partners

<p dir="rtl" lang="ar">شركاء الرخص التجارية</p>

Partner and member records tied to mainland Dubai trade licences, with legal role such as partner, owner or manager, person category and status.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “Weekly”) |
| Format stated | csv |
| Columns | 14 |
| Official page | [https://data.dubai/en/l/465538](https://data.dubai/en/l/465538) |
| API address | `https://apis.data.dubai/open/ded/ded_license_partners-open-api` (needs a key from the portal) |
| Dataset key | `ded_license_partners` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-licenses/ded_license_partners-open` (now opens the portal's home page) |
| First published | 2020-12-08 |

**The publisher's description, first sentence:**

> This dataset provides partner and member records associated with Dubai mainland trade licenses, including legal role such as partner, owner, manager; person category, status, and the dates partners were added or cancelled.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `partner_profile_id` | numeric | 10 | english | primary | person profile id issued by ded |
| 2 | `person_category_code` | numeric | 2 | english |  | person category code |
| 3 | `license_number` | numeric | 10 | english | primary | trade license number issued by ded |
| 4 | `person_category_desc_ar` | nvarchar | 50 | arabic |  | person category description (e.g. uae national, gcc national etc..) |
| 5 | `person_category_desc_en` | nvarchar | 50 | english |  | person category description (e.g. uae national, gcc national etc..) |
| 6 | `partner_legal_type_code` | numeric | 2 | english | primary | partner/member legal type code |
| 7 | `partner_legal_type_desc_ar` | nvarchar | 60 | arabic |  | partner/member legal type (e.g. partner, owner, manager..) |
| 8 | `partner_legal_type_desc_en` | nvarchar | 60 | english |  | partner/member legal type (e.g. partner, owner, manager..) |
| 9 | `partner_status_code` | nvarchar | 2 | english | primary | partner status code |
| 10 | `partner_status_desc_ar` | nvarchar | 150 | arabic |  | partner status |
| 11 | `partner_status_desc_en` | nvarchar | 150 | english |  | partner status |
| 12 | `add_date` | date | 10 | english | primary | date when the member was added the license |
| 13 | `cancel_date` | date | 10 | english | primary | date when the member was canceled from the license |
| 14 | `commerce_register_serial_no` | numeric | 10 | english |  | commercial register number |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
