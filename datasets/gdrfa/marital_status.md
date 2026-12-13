# Marital Status Types in GDRFA Dubai Registers

<p dir="rtl" lang="ar">أنواع الحالة الاجتماعية المعتمدة في سجلات الإدارة العامة للهوية وشؤون الأجانب بدبي</p>

Reference list of marital status types used in the identity and foreigners affairs registers, with an identifier and English and Arabic descriptions.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Population |
| Updated | weekly (as published: at source “Others”; to the portal “Weekly”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/466263](https://data.dubai/en/l/466263) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_marital_status-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_marital_status` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-registers/gdrfa_marital_status-open` (now opens the portal's home page) |
| First published | 2021-08-23 |

**The publisher's description, first sentence:**

> A reference list of marital status types used in General Directorate of Identity and Foreigners Affairs-Dubai (GDRFA Dubai) registers, including a GDRFA-specific marital status ID and the corresponding descriptions in English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `maritalstatusid` | numeric | 1 | other | primary | id of the marital status (gdrfa specific) |
| 2 | `maritalstatusdescen` | nvarchar | 20 | english |  | latin description |
| 3 | `maritalstatusdescar` | nvarchar | 20 | arabic |  | arabic description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
