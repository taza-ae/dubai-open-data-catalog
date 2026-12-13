# Marsoom Education Level

<p dir="rtl" lang="ar">مستويات التعليم بحسب نظام مرسوم</p>

Reference list of education levels used in the Marsoom system, with an internal identifier and the level names in English and Arabic.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/466295](https://data.dubai/en/l/466295) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_marsoom_education_level-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_marsoom_education_level` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-general/gdrfa_marsoom_education_level-open` (now opens the portal's home page) |
| First published | 2025-03-04 |

**The publisher's description, first sentence:**

> This dataset provides the reference list of education levels used in the Marsoom system, including an internal education level ID and the corresponding names in English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `educationlevelid` | numeric | 5 | english | primary | id of the education level (gdrfa and marsoom system specific) |
| 2 | `educationlevelen` | nvarchar | 30 | english |  | name in english |
| 3 | `educationlevelar` | nvarchar | 30 | arabic |  | name in arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
