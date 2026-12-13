# Average Construction Material Prices

<p dir="rtl" lang="ar">متوسط أسعار مواد البناء</p>

Quarterly average market prices of selected construction materials, such as aggregates and sand, by year, material and unit of quantity, with Arabic and English labels.

| | |
|---|---|
| Publisher | Dubai Data and Statistics Establishment |
| Kind | statistics table |
| Theme on the portal | Prices |
| Updated | quarterly (as published: release “Quarterly - Annual”) |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/725298](https://data.dubai/en/l/725298) |
| API address | `https://apis.data.dubai/open/stats/stats_average_construction_material_prices-open-api` (needs a key from the portal) |
| Dataset key | `stats_average_construction_material_prices` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dsc-statistics/dsc_average_construction_material_prices-open` (now opens the portal's home page) |
| First published | 2025-09-01 |

**The publisher's description, first sentence:**

> This statistical report provides quarterly average market prices for selected construction building materials in Dubai by year, material type, and quantity unit.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `materialsar` | nvarchar | 100 | mix |  | name of the construction material in arabic. |
| 2 | `materialsen` | nvarchar | 100 | mix |  | name of the construction material in english. |
| 3 | `quantityar` | nvarchar | 50 | mix |  | unit used for the measurement (e.g., kg, liters, meters) in arabic. |
| 4 | `quantityen` | nvarchar | 50 | mix |  | unit used for the measurement (e.g., kg, liters, meters) in english. |
| 5 | `quarterar` | nvarchar | 100 | mix |  | quarter for which the price is recorded in arabic. |
| 6 | `quarteren` | nvarchar | 100 | mix |  | quarter for which the price is recorded in english. |
| 7 | `yearar` | nvarchar | 20 | mix |  | year for which the price is recorded in arabic. |
| 8 | `yearen` | nvarchar | 20 | mix |  | year for which the price is recorded in english. |
| 9 | `average_pricesar` | nvarchar | 200 | mix |  | arithmetic average price of the material in arabic. |
| 10 | `average_pricesen` | nvarchar | 200 | mix |  | arithmetic average price of the material english. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
