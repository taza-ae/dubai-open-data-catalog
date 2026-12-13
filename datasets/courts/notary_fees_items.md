# Notary Fees Items

<p dir="rtl" lang="ar">بنود رسوم كاتب العدل</p>

List of notary public fee items, with item code, Arabic and English descriptions, fixed amounts or percentages, minimum and maximum limits and flags for calculated and active items.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Quarterly”) |
| Format stated | N/A |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/466581](https://data.dubai/en/l/466581) |
| API address | `https://apis.data.dubai/open/courts/courts_notary_fees_items-open-api` (needs a key from the portal) |
| Dataset key | `courts_notary_fees_items` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_notary_fees_items-open` (now opens the portal's home page) |
| First published | 2020-03-01 |

**The publisher's description, first sentence:**

> This dataset lists the notary public fee items published by Dubai Courts, including the fee item code, Arabic and English descriptions, fixed amounts or percentage-based charges, and any minimum/maximum limits.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `fees_item_code` | numeric | 3 | english | primary | fees item code |
| 2 | `fees_item_description` | nstring | 50 | arabic |  | fees_item_description |
| 3 | `fees_item_desc_eng` | nstring | 120 | english |  | fees_item_desc_eng |
| 4 | `fees_item_value` | decimal | 10,2 | english |  | fees_item_value |
| 5 | `fees_item_percentage` | numeric | 5 | english |  | fees_item_percentage |
| 6 | `maximum_value` | numeric | 10 | english |  | maximum_value |
| 7 | `minimum_value` | numeric | 10 | english |  | minimum_value |
| 8 | `compute_flag` | numeric | 1 | english |  | compute_flag |
| 9 | `use_flag` | numeric | 1 | english |  | use_flag |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
