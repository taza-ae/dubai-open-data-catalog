# Monthly Movement Statistics

<p dir="rtl" lang="ar">إحصائيات شهرية للحركات الجوية في مطار آل مكتوم الدولي</p>

Monthly totals of aircraft movements at Dubai World Central, by airport code, month and year.

| | |
|---|---|
| Publisher | Dubai Air Navigation Services |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/463198](https://data.dubai/en/l/463198) |
| API address | `https://apis.data.dubai/open/dans/dans_e_dwc_monthly_movement_stats-open-api` (needs a key from the portal) |
| Dataset key | `dans_e_dwc_monthly_movement_stats` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dans-airport/dans_e_dwc_monthly_movement_stats-open` (now opens the portal's home page) |
| First published | 2020-02-23 |

**The publisher's description, first sentence:**

> This dataset provides monthly totals of aircraft movements recorded at Dubai World Central (Al Maktoum International Airport), broken down by airport code, month, and year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `airport` | nstring | 3 | english |  | aiport for which the total is calculated |
| 2 | `month` | nstring | 3 | english |  | month |
| 3 | `year` | numeric | 4 | english |  | year |
| 4 | `total_movement` | numeric | 5 | english |  | total movement |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
