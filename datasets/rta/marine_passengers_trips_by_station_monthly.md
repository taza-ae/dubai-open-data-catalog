# Marine Passengers Trips by Station Monthly

<p dir="rtl" lang="ar">عدد رحلات ركاب النقل البحري حسب المحطة شهرياً</p>

Monthly passenger trip counts for marine public transport, split by year, month, marine mode and the station where each trip began.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/466217](https://data.dubai/en/l/466217) |
| API address | `https://apis.data.dubai/open/rta/rta_marine_passengers_trips_by_station_monthly-open-api` (needs a key from the portal) |
| Dataset key | `rta_marine_passengers_trips_by_station_monthly` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-marine/rta_marine_passengers_trips_by_station_monthly-open` (now opens the portal's home page) |
| First published | 2021-05-24 |

**The publisher's description, first sentence:**

> This dataset provides monthly counts of marine public transport passenger rides in Dubai, broken down by year, month, marine mode, and origin marine station.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 4 | english | primary | year of reporting |
| 2 | `month` | numeric | 2 | english | primary | month of reporting |
| 3 | `marine_mode` | nvarchar | 400 | mix | primary | mode of marine transport |
| 4 | `marine_station` | nvarchar | 200 | mix | primary | name of the marine station(origin) |
| 5 | `passengers_rids` | numeric | 9 | english |  | number of passengers (rides) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
