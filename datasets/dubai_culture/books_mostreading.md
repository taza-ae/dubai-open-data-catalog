# Most Widely Read Books

<p dir="rtl" lang="ar">الكتب الأكثر قراءة</p>

List of widely read books, with title, author, publisher, publication date, language, page count, ISBN and availability.

| | |
|---|---|
| Publisher | Dubai Culture and Arts Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | other (as published: at source “Other”; to the portal “Other”) |
| Format stated | N/A |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/459381](https://data.dubai/en/l/459381) |
| API address | `https://apis.data.dubai/open/dubai_culture/dubai_culture_books_mostreading-open-api` (needs a key from the portal) |
| Dataset key | `dubai_culture_books_mostreading` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-culture/dubai_culture_books_mostreading-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides a list of commonly read books with key bibliographic details such as title, author, publisher, publication date, language, page count, ISBN, and item availability/location information.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `book_id` | nvarchar | 20 | english |  | book identification number |
| 2 | `title` | nvarchar | 4000 | mix |  | the title of the book |
| 3 | `author` | nvarchar | 4000 | mix |  | the author of the book |
| 4 | `publisher` | nvarchar | 4000 | mix |  | the publisher of the book |
| 5 | `publish_date` | nvarchar | 100 | english |  | the date where the book was published |
| 6 | `pages` | nvarchar | 100 | english |  | the number of the book pages |
| 7 | `isbn` | nvarchar | 50 | english |  | international standard book number |
| 8 | `item_info` | nvarchar | 100 | english |  | how many copies the book is available and in which location |
| 9 | `language` | nvarchar | 100 | mix |  | book language |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
