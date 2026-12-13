# Books List

<p dir="rtl" lang="ar">قائمة الكتب</p>

Catalogue of books in public libraries, with title, author, publisher, publication date, pages, ISBN, language, audience and availability.

| | |
|---|---|
| Publisher | Dubai Culture and Arts Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | other (as published: at source “Other”; to the portal “Other”) |
| Format stated | N/A |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/459359](https://data.dubai/en/l/459359) |
| API address | `https://apis.data.dubai/open/dubai_culture/dubai_culture_books_list-open-api` (needs a key from the portal) |
| Dataset key | `dubai_culture_books_list` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-culture/dubai_culture_books_list-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides a catalogue of books available in Dubai’s public libraries, including bibliographic details such as title, author, publisher, publication date, pages, ISBN, language, audience (children/adults), and item availability/location information.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `book_id` | nstring | 20 | english |  | book identification number |
| 2 | `title` | nstring | 4000 | mix |  | the title of the book |
| 3 | `author` | nstring | 4000 | mix |  | the author of the book |
| 4 | `publisher` | nstring | 4000 | mix |  | the publisher of the book |
| 5 | `publish_date` | nstring | 100 | english |  | the date where the book was published |
| 6 | `pages` | nstring | 100 | english |  | the number of the book pages |
| 7 | `isbn` | nstring | 13 | english |  | international standard book number |
| 8 | `item_info` | nstring | 100 | english |  | how many copies the book is available and in which location |
| 9 | `language` | nstring | 100 | mix |  | book language |
| 10 | `children_unit` | nstring | 100 | english |  | if the book is for children or adults |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
