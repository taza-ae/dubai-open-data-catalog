# Rescued Incidents

<p dir="rtl" lang="ar">إحصائيات حوادث الإنقاذ</p>

Monthly counts of rescued incidents by incident location, split into minimal, medium, critical and fatal severity, with a total for each row.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/468678](https://data.dubai/en/l/468678) |
| API address | `https://apis.data.dubai/open/dp/dp_rescued_incidents-open-api` (needs a key from the portal) |
| Dataset key | `dp_rescued_incidents` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dp-records/dp_rescued_incidents-open` (now opens the portal's home page) |
| First published | 2020-09-10 |

**The publisher's description, first sentence:**

> This dataset provides monthly statistics on rescued incidents in Dubai, classified by incident location and severity level (minimal, medium, critical, and fatal), along with total counts.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 4 | mix | primary | the year of statistics |
| 2 | `month` | numeric | 2 | mix | primary | the month in that year |
| 3 | `incident_location` | nvarchar | 64 | mix | primary | the incident location |
| 4 | `severity_minimal` | numeric | 6 | mix |  | the minimal degree of damage  count |
| 5 | `severity_medium` | numeric | 6 | mix |  | the medium degree of damage count |
| 6 | `severity_critical` | numeric | 6 | mix |  | the critical degree of damage count |
| 7 | `severity_fatal` | numeric | 6 | mix |  | the fatal degree of damaage count |
| 8 | `total_count` | numeric | 6 | mix |  | the total for the month |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
