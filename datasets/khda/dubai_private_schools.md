# Private Schools Operating in Dubai

<p dir="rtl" lang="ar">المدارس الخاصة العاملة في دبي</p>

List of operating private schools in Dubai, with name, education centre ID, curriculum, grades offered, student total, inspection rating and location.

| | |
|---|---|
| Publisher | Knowledge and Human Development Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/463100](https://data.dubai/en/l/463100) |
| API address | `https://apis.data.dubai/open/khda/khda_dubai_private_schools-open-api` (needs a key from the portal) |
| Dataset key | `khda_dubai_private_schools` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/khda-registers/khda_dubai_private_schools-open` (now opens the portal's home page) |
| First published | 2020-11-26 |

**The publisher's description, first sentence:**

> Information on active (operational) private schools in Dubai, including school name, education center (school) ID, curriculum, grades/years offered, student enrolment totals, inspection rating, and location area.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `name_eng` | nvarchar | 300 | english | primary | the name of the private school in english |
| 2 | `educationcenterid` | nvarchar | 10 | english |  | the education center id. in this dataset it is the private school id. |
| 3 | `curriculumen` | nvarchar | 100 | english | primary | the school curriculum in english |
| 4 | `grades_years` | nvarchar | 100 | english | primary | the available school grades |
| 5 | `students` | numeric | 10 | english | primary | number of students in academic year |
| 6 | `school_rating` | nvarchar | 200 | english | primary | school inspection rating per academic year |
| 7 | `location` | nvarchar | 100 | english | primary | the school location in english (area) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
