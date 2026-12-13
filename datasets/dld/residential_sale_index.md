# Residential Properties Sale Index

<p dir="rtl" lang="ar">مؤشر مبيعات العقارات السكنية</p>

Time series of residential sales and price index values for Dubai, at monthly, quarterly and yearly levels for all properties, flats and villas.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Prices, Infrastructure |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 19 |
| Official page | [https://data.dubai/en/l/468732](https://data.dubai/en/l/468732) |
| API address | `https://apis.data.dubai/open/dld/dld_residential_sale_index-open-api` (needs a key from the portal) |
| Dataset key | `dld_residential_sale_index` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-transactions/dld_residential_sale_index-open` (now opens the portal's home page) |
| First published | 2020-11-08 |

**The publisher's description, first sentence:**

> This dataset provides official residential sales index and price index values for Dubai, reported at monthly, quarterly, and yearly levels for all properties combined, as well as flats and villas, with each record keyed by the first day of the …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `first_date_of_month` | date | 10 | english | primary | fist day of the index's month |
| 2 | `all_monthly_index` | numeric | 22,3 | english |  | monthly index value of villas & units |
| 3 | `all_quarterly_index` | numeric | 22,3 | english |  | quarterly index value of villas & units |
| 4 | `all_yearly_index` | numeric | 22,3 | english |  | yearly index value of villas & units |
| 5 | `flat_monthly_index` | numeric | 22,3 | english |  | monthly index value of units |
| 6 | `flat_quarterly_index` | numeric | 22,3 | english |  | quarterly index value of units |
| 7 | `flat_yearly_index` | numeric | 22,3 | english |  | yearly index value of units |
| 8 | `villa_monthly_index` | numeric | 22,3 | english |  | monthly index value of villa |
| 9 | `villa_quarterly_index` | numeric | 22,3 | english |  | quarterly index value of villa |
| 10 | `villa_yearly_index` | numeric | 22,3 | english |  | yearly index value of villa |
| 11 | `all_monthly_price_index` | numeric | 22,3 | english |  | monthly price-index value of villas & units |
| 12 | `all_quarterly_price_index` | numeric | 22,3 | english |  | quarterly price-index value of villas & units |
| 13 | `all_yearly_price_index` | numeric | 22,3 | english |  | yearly price-index value of villas & units |
| 14 | `flat_monthly_price_index` | numeric | 22,3 | english |  | monthly price-index value of units |
| 15 | `flat_quarterly_price_index` | numeric | 22,3 | english |  | quarterly price-index value of units |
| 16 | `flat_yearly_price_index` | numeric | 22,3 | english |  | yearly price-index value of units |
| 17 | `villa_monthly_price_index` | numeric | 22,3 | english |  | monthly price-index value of villa |
| 18 | `villa_quarterly_price_index` | numeric | 22,3 | english |  | quarterly price-index value of villa |
| 19 | `villa_yearly_price_index` | numeric | 22,3 | english |  | yearly price-index value of villa |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
