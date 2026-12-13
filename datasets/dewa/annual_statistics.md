# Annual Statistics for the Power and Water Sectors

<p dir="rtl" lang="ar">الإحصاءات السنوية لقطاعي الكهرباء والمياه</p>

Annual technical statistics for the power and water sectors, with one value per item, year, type and unit, such as generation and distribution indicators.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | Text File |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/459246](https://data.dubai/en/l/459246) |
| API address | `https://apis.data.dubai/open/dewa/dewa_annual_statistics-open-api` (needs a key from the portal) |
| Dataset key | `dewa_annual_statistics` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-consumption/dewa_annual_statistics-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides Dubai Electricity and Water Authority (DEWA) annual technical statistics for the power and water sectors, organized by item, year, type, unit, and reported value.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `item_id` | float | 10 | mix | primary | provides the information of the scquence of the serial number |
| 2 | `item_name` | text | 1000 | english | primary | name of item |
| 3 | `year` | integer | 10 | english | primary | year of data |
| 4 | `type` | text | 1000 | english |  | type of item |
| 5 | `unit` | text | 1000 | english |  | unit of measuered value |
| 6 | `value` | text | 1000 | english |  |  |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
