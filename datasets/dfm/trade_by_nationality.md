# Daily Trading Summary on Dubai Financial Market by Investor Nationality Group

<p dir="rtl" lang="ar">ملخص التداولات اليومية لسوق دبي المالي حسب جنسية المستثمرين</p>

Daily trading summary on the Dubai Financial Market by investor nationality group, with the value of stocks bought and sold and net investment in dirhams.

| | |
|---|---|
| Publisher | Dubai Financial Market |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/469951](https://data.dubai/en/l/469951) |
| API address | `https://apis.data.dubai/open/dfm/dfm_trade_by_nationality-open-api` (needs a key from the portal) |
| Dataset key | `dfm_trade_by_nationality` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dfm-general/dfm_trade_by_nationality-open` (now opens the portal's home page) |
| First published | 2024-08-19 |

**The publisher's description, first sentence:**

> This dataset provides a daily trading summary on Dubai Financial Market (DFM) by investor nationality group, including total values of stocks bought and sold and the resulting net investment in AED for each report date.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | report_date |
| 2 | `nationality` | nvarchar | 255 | mix |  | nationality |
| 3 | `net_investment_aed` | numeric | 15,4 | mix |  | net_investment_aed |
| 4 | `value_of_stocks_sold_aed` | numeric | 15,4 | mix |  | value_of_stocks_sold_aed |
| 5 | `value_of_stocks_bought_aed` | numeric | 15,4 | mix |  | value_of_stocks_bought_aed |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
