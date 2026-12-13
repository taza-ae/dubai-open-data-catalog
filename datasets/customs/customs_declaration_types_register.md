# Customs Declaration Types Register

<p dir="rtl" lang="ar">سجل أنواع الإقرارات الجمركية</p>

Register of customs declaration types for importing, exporting and moving goods between regimes, with codes, English and Arabic descriptions, active status and validity dates.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/461910](https://data.dubai/en/l/461910) |
| API address | `https://apis.data.dubai/open/customs/customs_customs_declaration_types_register-open-api` (needs a key from the portal) |
| Dataset key | `customs_customs_declaration_types_register` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-registers/customs_customs_declaration_types_register-open` (now opens the portal's home page) |
| First published | 2025-01-30 |

**The publisher's description, first sentence:**

> Dubai Customs’ register of customs declaration types used for importing, exporting, and moving goods between customs regimes or procedures.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `declarationtyperegisterid` | numeric | 19 | english | primary | unique serial number |
| 2 | `declarationtypecode` | nvarchar | 5 | english |  | declaration type code |
| 3 | `declarationtypedescriptionenglish` | nvarchar | 70 | mix |  | declaration type description in english |
| 4 | `declarationtypedescriptionarabic` | nvarchar | 200 | mix |  | declaration type description in arabic |
| 5 | `regimetypedescriptionenglish` | nvarchar | 30 | mix |  | regime type description in english |
| 6 | `activeinactive` | numeric | 1 | english |  | status of declaration type |
| 7 | `registerfromdate` | timestamp | 20 | english |  | effective from date of the record |
| 8 | `registertodate` | timestamp | 20 | english |  | effective to date of the record |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
