# Case Types in Dubai Courts

<p dir="rtl" lang="ar">أنواع القضايا لدى محاكم دبي</p>

List of case types and subtypes in Dubai Courts by litigation stage, with codes and Arabic and English names.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Quarterly”) |
| Format stated | N/A |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/460451](https://data.dubai/en/l/460451) |
| API address | `https://apis.data.dubai/open/courts/courts_cases_types-open-api` (needs a key from the portal) |
| Dataset key | `courts_cases_types` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_cases_types-open` (now opens the portal's home page) |
| First published | 2021-06-03 |

**The publisher's description, first sentence:**

> This dataset lists Dubai Courts' case types and subtypes by litigation stage, providing the codes and names in both Arabic and English.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `litigation_stage_code` | numeric | 2 | english | primary | litigation  stage (degree) |
| 2 | `litigation_ar` | nstring | 60 | arabic |  | litigation name in arabic |
| 3 | `litigation_eng` | nstring | 60 | english |  | litigation name in english |
| 4 | `case_subtype_code` | numeric | 3 | english | primary | case type code |
| 5 | `case_ar` | nstring | 60 | arabic |  | case name in arabic |
| 6 | `case_eng` | nstring | 60 | english |  | case name in english |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
