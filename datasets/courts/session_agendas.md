# Dubai Courts Session Agendas

<p dir="rtl" lang="ar">أجندة جلسات المحاكم لدى محاكم دبي</p>

List of court session agendas scheduled for the coming week, with case identifiers, session date and time, hall, jurisdiction area, status and postponement reasons.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Annually”) |
| Format stated | xml |
| Columns | 12 |
| Official page | [https://data.dubai/en/l/469126](https://data.dubai/en/l/469126) |
| API address | `https://apis.data.dubai/open/courts/courts_session_agendas-open-api` (needs a key from the portal) |
| Dataset key | `courts_session_agendas` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_session_agendas-open` (now opens the portal's home page) |
| First published | 2018-04-22 |

**The publisher's description, first sentence:**

> This dataset provides a list of Dubai Courts session agendas scheduled within the next seven days, including case identifiers, session date and day, time, sequence number, hall and jurisdiction area, status, and postponement reasons.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `session_date` | date |  | english |  | the date of the case session |
| 2 | `session_day` | varchar2 | 10 | english |  | day of session |
| 3 | `session_time` | date |  | english |  | the time of session |
| 4 | `area_description` | varchar2 | 100 | english |  | the jurisdiction area |
| 5 | `hall_description` | varchar2 | 60 | arabic |  | the hall number |
| 6 | `session_sequence_number` | number | 4 | arabic |  | sequence of the session in a particular the hall  (multiple rows) |
| 7 | `case_subtype_code` | number | 3 | english | primary | case number pk1  (multiple rows) |
| 8 | `case_year` | number | 4 | english | primary | case number pk2  (multiple rows) |
| 9 | `case_serial_number` | number | 5 | english | primary | case number pk2  (multiple rows) |
| 10 | `case_number` | varchar2 | 250 | arabic |  | concatenated case key with subtype code description  (multiple rows) |
| 11 | `status` | varchar2 | 150 | arabic |  | status of the case  (multiple rows) |
| 12 | `postponement_reason` | varchar2 | 150 | arabic |  | the reason of the case postponement  (multiple rows) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
