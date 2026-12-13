# Statistics on Dubai Police (999) Emergency Calls

<p dir="rtl" lang="ar">إحصائيات مكالمات الطوارئ لشرطة دبي على الرقم ( 999)</p>

Yearly statistics on 999 emergency calls to Dubai Police, with total calls, calls processed within ten seconds and the share processed.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Annually”) |
| Format stated | N/A |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/460395](https://data.dubai/en/l/460395) |
| API address | `https://apis.data.dubai/open/dp/dp_calls_999_statistics-open-api` (needs a key from the portal) |
| Dataset key | `dp_calls_999_statistics` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dp-records/dp_calls_999_statistics-open` (now opens the portal's home page) |
| First published | 2019-12-18 |

**The publisher's description, first sentence:**

> This dataset provides annual statistics on Dubai Police’s 999 emergency calls, including total call volumes, the number of calls processed within 10 seconds, and the corresponding processing percentage.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `stat_year` | numeric | 4 | english | primary | the year of statistics production |
| 2 | `call_count` | numeric | 12 | english |  | the number of actual 999 calls |
| 3 | `call_processed_count` | numeric | 12 | english |  | the number of calls responded to within (10secondes) |
| 4 | `processed_pct` | decimal | 10,2 | english |  | percentage of processed calls |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
