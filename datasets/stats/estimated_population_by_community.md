# Estimated Population by Community

<p dir="rtl" lang="ar">تقديرات عدد السكان حسب المنطقة التخطيطية</p>

Yearly estimated usual resident population of Dubai by community, with community numbers and names in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Data and Statistics Establishment |
| Kind | statistics table |
| Theme on the portal | Population |
| Updated | yearly (as published: release “Annual”) |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/2123655](https://data.dubai/en/l/2123655) |
| API address | `https://apis.data.dubai/open/stats/stats_estimated_population_by_community-open-api` (needs a key from the portal) |
| Dataset key | `stats_estimated_population_by_community` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dsc-statistics/dsc_population_by_community-open` (now opens the portal's home page) |
| First published | 2025-08-31 |

**The publisher's description, first sentence:**

> This statistical report provides estimated usual resident population counts by Dubai Municipality-defined community and planning sector, reported by year with corresponding community codes.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 10 | english | primary | auto number |
| 2 | `year` | numeric | 4 | english |  | year: it is the period of time reference data / time reference data |
| 3 | `community_number_community_name_ar` | nstring | 250 | arabic |  | it is a planning division that is representing part of the urban communities that is often highlighted by the main roads or natural landmarks. each communities is given three decimal figures in arabic |
| 4 | `community_number_community_name_en` | nstring | 250 | english |  | it is a planning division that is representing part of the urban communities that is often highlighted by the main roads or natural landmarks. each communities is given three decimal figures. |
| 5 | `population` | numeric | 9 | english |  | permanent residentis the individual who is living usually in the emirate of dubai whether as an emirati or non-emirati. this definition include the individual who is living outside the emirate or the country and living habitually in the emirate of dubai. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
