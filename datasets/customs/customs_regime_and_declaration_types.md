# Customs Regime and Declaration Types

<p dir="rtl" lang="ar">نظام الجمارك وأنواع البيانات الجمركية</p>

Reference list of customs regime types and declaration types, with declaration type codes and descriptions in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/461966](https://data.dubai/en/l/461966) |
| API address | `https://apis.data.dubai/open/customs/customs_customs_regime_and_declaration_types-open-api` (needs a key from the portal) |
| Dataset key | `customs_customs_regime_and_declaration_types` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_customs_regime_and_declaration_types-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides a reference list of customs regime types and declaration types used to classify goods movements, including declaration type codes and descriptions in both English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `declarationtypecode` | nstring | 5 | english | primary | declaration type code |
| 2 | `declarationtypedescriptionenglish` | nstring | 200 | english |  | declaration type description in english |
| 3 | `declarationtypedescriptionarabic` | nstring | 200 | arabic |  | declaration type description in arabic |
| 4 | `regimetypedescriptionenglish` | nstring | 30 | english |  | regime type description in english |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
