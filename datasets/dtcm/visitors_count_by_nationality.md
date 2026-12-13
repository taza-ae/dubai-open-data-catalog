# Visitors Count by Nationality

<p dir="rtl" lang="ar">عدد الزوار حسب الجنسية</p>

Annual counts of visitors to Dubai, broken down by nationality group and year.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Population |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/470479](https://data.dubai/en/l/470479) |
| API address | `https://apis.data.dubai/open/dtcm/dtcm_visitors_count_by_nationality-open-api` (needs a key from the portal) |
| Dataset key | `dtcm_visitors_count_by_nationality` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dtcm-general/dtcm_visitors_count_by_nationality-open` (now opens the portal's home page) |
| First published | 2022-08-02 |

**The publisher's description, first sentence:**

> This dataset provides annual counts of visitors to Dubai, broken down by nationality group and year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 4 | english |  | date |
| 2 | `nationality` | nvarchar | 150 | english |  | visiting group nationality |
| 3 | `visitor_count` | numeric | 38 | english |  | number of visitors by nationality group and year visiting dubai |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
