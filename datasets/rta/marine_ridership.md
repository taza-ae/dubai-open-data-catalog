# Marine Ridership

<p dir="rtl" lang="ar">استخدام النقل البحري/ الباص المائي</p>

Transaction-level records of water bus ridership, giving the transaction type, date, time, station, zone and line name for each entry.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “daily”; to the portal “Daily”) |
| Format stated | Text File |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/466229](https://data.dubai/en/l/466229) |
| API address | `https://apis.data.dubai/open/rta/rta_marine_ridership-open-api` (needs a key from the portal) |
| Dataset key | `rta_marine_ridership` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-marine/rta_marine_ridership-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides records of marine public transport, waterbus ridership transactions in Dubai, including transaction type, date and time, station/location, zone, and waterbus line name.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `txn_type` | nvarchar | 5 | mix |  | transaction type (e.g. check in, check out) |
| 2 | `txn_date` | date |  | mix |  | date on which the transaction is processed by sp |
| 3 | `txn_time` | time |  | mix |  | time at which the transaction is processed by the device |
| 4 | `location` | varchar | 200 | mix |  | upload location of the transaction e.g. station name |
| 5 | `zone` | varchar | 5 | mix |  | zone name |
| 6 | `line_name` | varchar | 100 | mix |  | waterbus line name |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
