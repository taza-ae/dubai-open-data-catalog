# Commodities Prices

<p dir="rtl" lang="ar">أسعار السلع</p>

Daily market prices for selected commodities, with ticker, description, date, open, high, low and close prices and trading volume.

| | |
|---|---|
| Publisher | Dubai Data and Statistics Establishment |
| Kind | dataset |
| Theme on the portal | Prices |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/461474](https://data.dubai/en/l/461474) |
| API address | `https://apis.data.dubai/open/smart_dubai/smart_dubai_commodity_prices-open-api` (needs a key from the portal) |
| Dataset key | `smart_dubai_commodity_prices` |
| First published | 2025-05-09 |

**The publisher's description, first sentence:**

> This dataset provides daily market prices for selected commodities, including ticker symbol and description, date, open/high/low/close prices, and trading volume.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 10 | mix | primary | identity_column |
| 2 | `ticker` | nvarchar | 10 | mix |  | ticker_symbol |
| 3 | `description` | nvarchar | 50 | mix |  | ticker_description |
| 4 | `date` | date | 10 | mix |  | date |
| 5 | `open` | numeric | 25,15 | mix |  | open_price |
| 6 | `high` | numeric | 25,15 | mix |  | day_high_price |
| 7 | `low` | numeric | 25,15 | mix |  | day_low_price |
| 8 | `close` | numeric | 25,15 | mix |  | day_close_price |
| 9 | `volume` | numeric | 19 | mix |  | trade_volume |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
