# Critical Crimes Report

<p dir="rtl" lang="ar">تقرير الجرائم الجسيمة</p>

Yearly figures for critical crime types, giving the number of incidents per 100,000 population for each crime category.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/461854](https://data.dubai/en/l/461854) |
| API address | `https://apis.data.dubai/open/dp/dp_critical_crimes_report-open-api` (needs a key from the portal) |
| Dataset key | `dp_critical_crimes_report` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dp-records/dp_critical_crimes_report-open` (now opens the portal's home page) |
| First published | 2019-12-18 |

**The publisher's description, first sentence:**

> This dataset provides annual statistics on critical crime types in Dubai, showing the number of incidents per 100,000 population for each crime category and year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `crt_crime_type` | nvarchar | 128 | arabic | primary | the description of crime categorized as critical |
| 2 | `crt_crime_year` | numeric | 4 | english | primary | the year of the crime count taken |
| 3 | `crt_crime_count` | numeric | 7 | english |  | crime count for the indicated year and type per 100k of population |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
