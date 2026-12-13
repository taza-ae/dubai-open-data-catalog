# Lookup Real Estate Market Types

<p dir="rtl" lang="ar">بيانات مرجعية لأنواع السوق العقاري</p>

Lookup list of real estate sale market types, such as primary and secondary, with an ID and Arabic and English names.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/465602](https://data.dubai/en/l/465602) |
| API address | `https://apis.data.dubai/open/dld/dld_lkp_market_types-open-api` (needs a key from the portal) |
| Dataset key | `dld_lkp_market_types` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-transactions/dld_lkp_market_types-open` (now opens the portal's home page) |
| First published | 2025-12-18 |

**The publisher's description, first sentence:**

> This dataset provides a lookup list of real estate sale market types, including the market type ID and the Arabic and English names, e.g., primary and secondary market.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `market_type_id` | numeric | 22 | mix | primary | market type code (primary market , secondary market) |
| 2 | `name_ar` | nvarchar | 200 | mix |  | the market type's name in arabic. |
| 3 | `name_en` | nvarchar | 200 | mix |  | the market type's name in english. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
