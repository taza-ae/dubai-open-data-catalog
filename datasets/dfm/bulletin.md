# Bulletin of Daily Trading and Price Indicators for Listed Securities in Dubai Financial Market

<p dir="rtl" lang="ar">النشرة اليومية لتداولات الأوراق المالية المدرجة في سوق دبي المالي</p>

Daily trading and price figures for each listed security on the Dubai Financial Market, with open, high, low, close, price change and 52-week range, by symbol and sector.

| | |
|---|---|
| Publisher | Dubai Financial Market |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 23 |
| Official page | [https://data.dubai/en/l/459725](https://data.dubai/en/l/459725) |
| API address | `https://apis.data.dubai/open/dfm/dfm_bulletin-open-api` (needs a key from the portal) |
| Dataset key | `dfm_bulletin` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dfm-general/dfm_bulletin-open` (now opens the portal's home page) |
| First published | 2024-08-19 |

**The publisher's description, first sentence:**

> This dataset provides daily trading and price indicators for listed securities by symbol and sector, including open/high/low/close, previous close, average and last price, price change and percentage, and 52 week high and low.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | report_date |
| 2 | `symbol` | nvarchar | 255 | mix |  | symbol |
| 3 | `security_name` | nvarchar | 255 | mix |  | security_name |
| 4 | `sector` | nvarchar | 255 | mix |  | sector |
| 5 | `previous_close` | nvarchar | 255 | mix |  | previous_close |
| 6 | `average_price` | nvarchar | 255 | mix |  | average_price |
| 7 | `open` | nvarchar | 255 | mix |  | open |
| 8 | `high` | nvarchar | 255 | mix |  | high |
| 9 | `low` | nvarchar | 255 | mix |  | low |
| 10 | `current_close` | nvarchar | 255 | mix |  | current_close |
| 11 | `price_change` | nvarchar | 255 | mix |  | price_change |
| 12 | `price_change_perc` | nvarchar | 255 | mix |  | price_change_percent |
| 13 | `last_price` | nvarchar | 255 | mix |  | last_price |
| 14 | `last_tradedate` | date |  | mix |  | last_tradedate |
| 15 | `trades_count` | nvarchar | 255 | mix |  | trades_count |
| 16 | `trade_volume` | nvarchar | 255 | mix |  | trade_volume |
| 17 | `trade_value` | nvarchar | 255 | mix |  | trade_value |
| 18 | `52week_high` | nvarchar | 255 | mix |  | 52week_high |
| 19 | `52week_low` | nvarchar | 255 | mix |  | 52week_low |
| 20 | `marketcap` | nvarchar | 255 | mix |  | marketcap |
| 21 | `direct_deal_count` | nvarchar | 255 | mix |  | direct_deal_count |
| 22 | `direct_deal_volume` | nvarchar | 255 | mix |  | direct_deal_volume |
| 23 | `direct_deal_value` | nvarchar | 255 | mix |  | direct_deal_value |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
