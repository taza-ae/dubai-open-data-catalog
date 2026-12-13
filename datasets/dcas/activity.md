# Activities and Indicators for Ambulance Operations in Dubai

<p dir="rtl" lang="ar">أنشطة ومؤشرات لأعمال وأداء سيارات الإسعاف</p>

Monthly counts of ambulance performance indicators, such as calls received, case severity and transport to hospital, by year and month.

| | |
|---|---|
| Publisher | Dubai Corporation for Ambulance Services |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/458885](https://data.dubai/en/l/458885) |
| API address | `https://apis.data.dubai/open/dcas/dcas_activity-open-api` (needs a key from the portal) |
| Dataset key | `dcas_activity` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dcas-records/dcas_activity-open` (now opens the portal's home page) |
| First published | 2023-03-15 |

**The publisher's description, first sentence:**

> This dataset provides monthly counts of key performance indicators for ambulance operations in Dubai, including total calls received, case severity levels, and outcomes such as transport to hospital, by month and year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `kpi` | nvarchar | 100 | english | primary | description of each indicator |
| 2 | `count` | numeric | 24 | english |  | total number |
| 3 | `year` | numeric | 4 | english | primary | year |
| 4 | `month` | nvarchar | 15 | english | primary | month |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
