# Private Training Institutions Education Center Courses

<p dir="rtl" lang="ar">دورات مراكز التعليم الخاصة</p>

Courses and activities offered by private training institutions, with course, activity and parent activity names in Arabic and English and the professional accreditation body where known.

| | |
|---|---|
| Publisher | Knowledge and Human Development Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/469859](https://data.dubai/en/l/469859) |
| API address | `https://apis.data.dubai/open/khda/khda_ti_educationcentercourses-open-api` (needs a key from the portal) |
| Dataset key | `khda_ti_educationcentercourses` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/khda-schools/khda_ti_educationcentercourses-open` (now opens the portal's home page) |
| First published | 2018-03-20 |

**The publisher's description, first sentence:**

> This dataset provides information on activities and courses offered by private training institutions, education centers in Dubai, including parent activity, activity and course names in Arabic and English, and the associated professional accreditation body where available.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `educationcenterid` | integer | 10 | english |  | the education center id. in this dataset it is the private training institute id. |
| 2 | `course` | string | 250 | english |  | the name of the course in english |
| 3 | `coursear` | string | 250 | arabic |  | the name of the course in arabic |
| 4 | `activity` | string | 250 | english |  | the name of the activity in english |
| 5 | `activityar` | string | 250 | arabic |  | the name of the activity in arabic |
| 6 | `parentactivity` | string | 200 | english |  | the parent activity in english |
| 7 | `parentactivityar` | string | 200 | arabic |  | the parent activity in arabic |
| 8 | `professional_bodyiden` | string | 150 | english |  | the professional accreditation body name in english |
| 9 | `professional_bodyidar` | string | 150 | arabic |  | the professional accreditation body name in arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
