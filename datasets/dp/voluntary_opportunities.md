# Volunteering Opportunities

<p dir="rtl" lang="ar">فرص العمل التطوعي</p>

Register of volunteering opportunities in which a police force took part, with vacancy identifier, category, title, location, internal or external type, dates and minimum hours.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/470487](https://data.dubai/en/l/470487) |
| API address | `https://apis.data.dubai/open/dp/dp_voluntary_opportunities-open-api` (needs a key from the portal) |
| Dataset key | `dp_voluntary_opportunities` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dp-records/dp_voluntary_opportunities-open` (now opens the portal's home page) |
| First published | 2020-10-19 |

**The publisher's description, first sentence:**

> This dataset provides a register of volunteer opportunities and activities in which Dubai Police participated in, including vacancy ID, category, title, location, internal/external type, participation dates, and minimum required hours.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `vacancy_id` | numeric | 6 | mix | primary | a unique id assigned to every vacancy/voluntary work |
| 2 | `category` | nvarchar | 32 | mix |  | the required category of persons or departments |
| 3 | `title` | nvarchar | 256 | mix |  | the vacancy published name/ title |
| 4 | `location` | nvarchar | 256 | mix |  | the place/address of the work (public places) |
| 5 | `intext` | nvarchar | 32 | mix |  | internal or external |
| 6 | `date_from` | nvarchar | 10 | mix |  | work involvment date from |
| 7 | `date_to` | nvarchar | 10 | mix |  | work involvment date to |
| 8 | `min_hrs` | numeric | 5 | mix |  | the minimum number of hours of commitment |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
