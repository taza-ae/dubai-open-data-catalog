# Research Studies

<p dir="rtl" lang="ar">الدراسات والبحوث العلمية</p>

List of research studies and publications from a police force, with title, author, research type and listing date.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Polls and Surveys |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/468696](https://data.dubai/en/l/468696) |
| API address | `https://apis.data.dubai/open/dp/dp_research_studies-open-api` (needs a key from the portal) |
| Dataset key | `dp_research_studies` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dp-statistics/dp_research_studies-open` (now opens the portal's home page) |
| First published | 2020-08-13 |

**The publisher's description, first sentence:**

> This dataset provides a list of scientific research studies and publications made available by Dubai Police, including the study title, author(s), research type, and publication/listing date.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `recseq` | numeric | 5 | other | primary | uniqe sequence serves as primary key |
| 2 | `title` | nvarchar | 256 | mix |  | the name or title of the research/studies |
| 3 | `author` | nvarchar | 128 | mix | primary | the principal names of the contributers/authors of the document |
| 4 | `type` | nvarchar | 64 | arabic | primary | type or category of the research |
| 5 | `date` | nvarchar | 10 | other | primary | date of publishing/listing |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
