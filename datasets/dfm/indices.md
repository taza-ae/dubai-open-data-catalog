# Dubai Financial Market Indices

<p dir="rtl" lang="ar">مؤشرات سوق دبي المالي</p>

Daily values of the Dubai Financial Market indices, with previous close, open, high, low, current close and absolute and percentage price change.

| | |
|---|---|
| Publisher | Dubai Financial Market |
| Kind | dataset |
| Theme on the portal | Prices |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/465155](https://data.dubai/en/l/465155) |
| API address | `https://apis.data.dubai/open/dfm/dfm_indices-open-api` (needs a key from the portal) |
| Dataset key | `dfm_indices` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dfm-general/dfm_indices-open` (now opens the portal's home page) |
| First published | 2024-08-19 |

**The publisher's description, first sentence:**

> Daily values for Dubai Financial Market (DFM) indices, including index name and code, previous close, open, high, low, current close, and the absolute and percentage price change by report date.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | report_date |
| 2 | `index` | nvarchar | 255 | mix |  | index |
| 3 | `index_name` | nvarchar | 255 | mix |  | index_name |
| 4 | `previous_close` | nvarchar | 255 | mix |  | previous_close |
| 5 | `open` | nvarchar | 255 | mix |  | open |
| 6 | `high` | nvarchar | 255 | mix |  | high |
| 7 | `low` | nvarchar | 255 | mix |  | low |
| 8 | `current_close` | nvarchar | 255 | mix |  | current_close |
| 9 | `price_change` | nvarchar | 255 | mix |  | price_change |
| 10 | `price_change_perc` | nvarchar | 255 | mix |  | price_change_percent |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
