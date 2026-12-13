# Main Key Performance Indicators for Dubai Police

<p dir="rtl" lang="ar">مؤشرات الأداء الرئيسية لشرطة دبي</p>

Yearly main key performance indicators for Dubai Police, with indicator ID, English and Arabic name and description, target and measured result.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Quality of Life |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/465630](https://data.dubai/en/l/465630) |
| API address | `https://apis.data.dubai/open/dp/dp_main_dp_key_performance_indicators-open-api` (needs a key from the portal) |
| Dataset key | `dp_main_dp_key_performance_indicators` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dp-statistics/dp_main_dp_key_performance_indicators-open` (now opens the portal's home page) |
| First published | 2019-12-18 |

**The publisher's description, first sentence:**

> This dataset provides Dubai Police’s main key performance indicators reported annually, including each indicator’s ID, English/Arabic name and description, target value, and measured result by year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `nd_year` | numeric | 4 | english | primary | the calender year of data measurement |
| 2 | `nd_id` | nvarchar | 128 | english | primary | indicator short name |
| 3 | `nd_name_e` | nvarchar | 128 | english |  | indicator name english |
| 4 | `nd_name_a` | nvarchar | 128 | arabic |  | indicator namearabic |
| 5 | `nd_desc_e` | nvarchar | 512 | english |  | indicator description english |
| 6 | `nd_desc_a` | nvarchar | 512 | arabic |  | indicator description arabic |
| 7 | `nd_result` | numeric | 12 | other |  | the result for indicated year (value year in indicator_year) |
| 8 | `nd_target` | numeric | 12 | english |  | the target for indicated year(value year in indicator_year) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
