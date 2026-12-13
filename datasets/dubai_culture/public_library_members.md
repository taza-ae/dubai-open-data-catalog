# Members Registered in Public Libraries

<p dir="rtl" lang="ar">الأعضاء المسجلين في المكتبات العامة بدبي</p>

Number of members registered at each public library, with the library identifier and its name in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Culture and Arts Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/467726](https://data.dubai/en/l/467726) |
| API address | `https://apis.data.dubai/open/dubai_culture/dubai_culture_public_library_members-open-api` (needs a key from the portal) |
| Dataset key | `dubai_culture_public_library_members` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-culture/dubai_culture_public_library_members-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides counts of members registered in Dubai’s public libraries by library, including library identifiers and names in English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `library_id` | nvarchar | 100 | english | primary | the id of the library |
| 2 | `library_name_en` | nvarchar | 100 | english | primary | the english name of the library |
| 3 | `library_name_ar` | nvarchar | 100 | arabic | primary | the arabic name of the library |
| 4 | `number_of_members` | nvarchar | 100 | english | primary | the number of public library members |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
