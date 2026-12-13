# Books Categories in Dubai Public Libraries

<p dir="rtl" lang="ar">فئات الكتب والمواد في المكتبات العامة لدبي</p>

Counts of items held in public libraries by book category, with the category identifier and its Arabic and English label.

| | |
|---|---|
| Publisher | Dubai Culture and Arts Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | other (as published: at source “Other”; to the portal “Other”) |
| Format stated | N/A |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/459349](https://data.dubai/en/l/459349) |
| API address | `https://apis.data.dubai/open/dubai_culture/dubai_culture_books_category-open-api` (needs a key from the portal) |
| Dataset key | `dubai_culture_books_category` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-culture/dubai_culture_books_category-open` (now opens the portal's home page) |
| First published | 2019-06-12 |

**The publisher's description, first sentence:**

> This dataset provides counts of items available in Dubai public libraries by book/material category, including category identifiers and labels in both Arabic and English.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `category_id` | nstring | 20 | english | primary | category id |
| 2 | `number_of_books` | nstring | 20 | english | primary | number of books |
| 3 | `category_ar` | nstring | 100 | arabic | primary | category arabic label |
| 4 | `category_en` | nstring | 100 | english | primary | category english label |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
