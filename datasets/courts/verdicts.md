# Records of Verdicts

<p dir="rtl" lang="ar">سجلات الأحكام القضائية من محاكم دبي</p>

Records of court verdicts, with case subtype, year and serial number, decision number, judgment date, the recitals and judgment text, and insertion and update dates.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/470443](https://data.dubai/en/l/470443) |
| API address | `https://apis.data.dubai/open/courts/courts_verdicts-open-api` (needs a key from the portal) |
| Dataset key | `courts_verdicts` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_verdicts-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides detailed records of verdicts issued by Dubai Courts, including case identifiers including subtype, year, serial, decision number, judgment date, and the full recitals, judgment text, along with insertion and last update dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `case_subtype_code` | number | 64 | english | primary | number to identify the type of a case |
| 2 | `case_year` | number | 64 | english | primary | number reflect the year when the case is raised. |
| 3 | `case_serial_number` | number | 64 | english | primary | number reflects the case serial based on the code and year. |
| 4 | `decision_number` | number | 64 | english | primary | number to identify the judgment decision. |
| 5 | `judgment_date` | date | 10 | english |  | verdict date |
| 6 | `recitals` | clob | 800000 | arabic |  | judgment text |
| 7 | `insertion_date` | date | 10 | english |  | insertion date |
| 8 | `last_update_date` | date | 10 | english |  | last update date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
