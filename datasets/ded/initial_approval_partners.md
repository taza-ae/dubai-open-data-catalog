# Partners and Members Details in Initial Approvals

<p dir="rtl" lang="ar">بيانات الشركاء والأعضاء في الموافقات الأولية</p>

Partner and member details linked to initial approvals in mainland Dubai, with partner legal type, person category and profile identifiers.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: at source “Weekly”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/465238](https://data.dubai/en/l/465238) |
| API address | `https://apis.data.dubai/open/ded/ded_initial_approval_partners-open-api` (needs a key from the portal) |
| Dataset key | `ded_initial_approval_partners` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-approvals/ded_initial_approval_partners-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides partner and member details linked to initial approvals issued in mainland Dubai, including partner legal type, person category (e.g., UAE/GCC/other), profile identifiers, and related initial approval and license numbers.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `partner_profile_id` | number | 10 | english | primary | person profile id issued by ded |
| 2 | `person_category_code` | number | 10 | english |  | person category code |
| 3 | `person_category_desc_ar` | varchar2 | 50 | arabic |  | person category description (e.g. uae national, gcc national etc..) |
| 4 | `person_category_desc_en` | varchar2 | 50 | english |  | person category description (e.g. uae national, gcc national etc..) |
| 5 | `partner_legal_type_code` | number | 2 | english | primary | partner/member legal type code |
| 6 | `partner_legal_type_ar` | varchar2 | 60 | arabic |  | partner/member legal type (e.g. partner, owner, manager..) |
| 7 | `partner_legal_type_en` | varchar2 | 60 | english |  | partner/member legal type (e.g. partner, owner, manager..) |
| 8 | `add_date` | date |  | english |  | date when the member was added the license |
| 9 | `initial_approval_number` | number | 10 | english | primary, foreign | date when the member was canceled from the license |
| 10 | `license_number` | number | 10 | english |  | commercial register number |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
