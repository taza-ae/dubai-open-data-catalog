# Dubai Airport Freezone Utilities Reports

<p dir="rtl" lang="ar">تقارير استهلاك المرافق في مباني المنطقة الحرة بمطار دبي</p>

Monthly utilities reports for free zone buildings, with electricity use, water use and built-up area by location, comparing the current year with the previous one.

| | |
|---|---|
| Publisher | Dubai Airport Freezone |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/470307](https://data.dubai/en/l/470307) |
| API address | `https://apis.data.dubai/open/dafz/dafz_utility_comparison_of_dafza_buildings-open-api` (needs a key from the portal) |
| Dataset key | `dafz_utility_comparison_of_dafza_buildings` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dafza-records/dafz_utility_comparison_of_dafza_buildings-open` (now opens the portal's home page) |
| First published | 2020-02-03 |

**The publisher's description, first sentence:**

> This dataset provides monthly utilities reports for Dubai Airport Freezone (DAFZ) buildings, including past and current year electricity consumption (kWh), water consumption (imperial gallons), and built-up area by location.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `location` | nvarchar | 7 | english |  | the buildings of dafz |
| 2 | `built_up_area` | numeric | 15,2 | english |  | total dafza building area |
| 3 | `year` | numeric | 15 | english | primary | measuring period-year |
| 4 | `month` | nvarchar | 15 | english | primary | measuring period-month |
| 5 | `past_year_electricity` | numeric | 15,2 | english |  | past year electrical consumption in kilowatt per hours. |
| 6 | `current_year_electricity` | numeric | 15,2 | english |  | current year electrical consumption in kilowatt per hours. |
| 7 | `past_year_water` | numeric | 15,2 | english |  | past year water consumption in imprial gallon. |
| 8 | `current_year_water` | numeric | 15,2 | english |  | current year water consumption in imprial gallon |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
