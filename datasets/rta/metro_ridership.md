# Dubai Metro Ridership

<p dir="rtl" lang="ar">استخدامات مترو دبي</p>

Transaction-level metro ridership records, with check-in or check-out type, date, time, start and end stations, line name and fare zones.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “daily”; to the portal “Daily”) |
| Format stated | Text File |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/466403](https://data.dubai/en/l/466403) |
| API address | `https://apis.data.dubai/open/rta/rta_metro_ridership-open-api` (needs a key from the portal) |
| Dataset key | `rta_metro_ridership` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-rail/rta_metro_ridership-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides metro ridership transaction records including transaction type (check-in/check-out), date and time, start and end station locations, line name, and fare zones.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `txn_type` | nvarchar | 9 |  |  | transaction type (e.g. check in, check out) |
| 2 | `txn_date` | date |  |  |  | date on which the transaction is processed by sp |
| 3 | `txn_time` | time |  |  |  | time at which the transaction is processed by the device |
| 4 | `start_location` | varchar | 200 |  |  | entry gate location of the transaction e.g. station name |
| 5 | `end_location` | varchar | 200 |  |  | upload location of the transaction e.g. station name |
| 6 | `line_name` | varchar | 100 |  |  | metro line name |
| 7 | `start_zone` | varchar | 6 |  |  | trip start zone |
| 8 | `end_zone` | varchar | 6 |  |  | zone name |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
