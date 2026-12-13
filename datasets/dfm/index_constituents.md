# Constituents of Dubai Financial Market Indices

<p dir="rtl" lang="ar">مكونات مؤشرات سوق دبي المالي</p>

Constituents of the Dubai Financial Market indices by reporting date, with index code and name, listed company symbol, ISIN, shares in index, price and index market capitalisation.

| | |
|---|---|
| Publisher | Dubai Financial Market |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/465135](https://data.dubai/en/l/465135) |
| API address | `https://apis.data.dubai/open/dfm/dfm_index_constituents-open-api` (needs a key from the portal) |
| Dataset key | `dfm_index_constituents` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dfm-general/dfm_index_constituents-open` (now opens the portal's home page) |
| First published | 2024-08-19 |

**The publisher's description, first sentence:**

> This dataset provides the constituents of Dubai Financial Market (DFM) indices by reporting date, including index codes and names alongside each listed company’s symbol, International Securities Identification Number (ISIN), price, index market capitalization, and shares included in the index.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | report_date |
| 2 | `index_code` | nvarchar | 255 | mix |  | index |
| 3 | `index_name` | nvarchar | 255 | mix |  | index_name |
| 4 | `symbol` | nvarchar | 255 | mix |  | symbol |
| 5 | `symbol_name` | nvarchar | 255 | mix |  | symbol_name |
| 6 | `isin` | nvarchar | 255 | mix |  | isin |
| 7 | `shares_in_index` | nvarchar | 255 | mix |  | shares_in_index |
| 8 | `price` | nvarchar | 255 | mix |  | price |
| 9 | `index_marketcap` | nvarchar | 255 | mix |  | index_marketcap |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
