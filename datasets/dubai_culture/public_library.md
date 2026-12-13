# Public Libraries in Dubai

<p dir="rtl" lang="ar">المكتبات العامة في دبي</p>

Directory of public libraries in Dubai, with library identifiers, names in English and Arabic, contact number, email address and opening hours.

| | |
|---|---|
| Publisher | Dubai Culture and Arts Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/467712](https://data.dubai/en/l/467712) |
| API address | `https://apis.data.dubai/open/dubai_culture/dubai_culture_public_library-open-api` (needs a key from the portal) |
| Dataset key | `dubai_culture_public_library` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-culture/dubai_culture_public_library-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides basic reference information for public libraries in Dubai, including library identifiers and names (English and Arabic), contact number, email address, and opening hours.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `library_id` | nvarchar | 100 | english | primary | the id of the library |
| 2 | `library_name_en` | nvarchar | 100 | english | primary | name of the library |
| 3 | `library_name_ar` | nvarchar | 100 | arabic | primary | the arabic name of the library |
| 4 | `contact_number` | nvarchar | 100 | english | primary | the contact number of the library |
| 5 | `email` | nvarchar | 100 | english | primary | email address of the library |
| 6 | `timing` | nvarchar | 255 | english | primary | the opening and closing |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
