# Dubai Metro Stations

<p dir="rtl" lang="ar">محطات مترو دبي</p>

Register of metro stations with station and zone identifiers, English and Arabic names, line, coordinates, and opening and closing dates.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Annually”; to the portal “Weekly”) |
| Format stated | txt |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/466421](https://data.dubai/en/l/466421) |
| API address | `https://apis.data.dubai/open/rta/rta_metro_stations-open-api` (needs a key from the portal) |
| Dataset key | `rta_metro_stations` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-rail/rta_metro_stations-open` (now opens the portal's home page) |
| First published | 2020-06-30 |

**The publisher's description, first sentence:**

> This dataset provides a register of Dubai Metro stations, including station IDs, zone IDs, English and Arabic names, red or green line geographic coordinates, and opening/closing dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `location_id` | numeric | 8 | english | primary | station id |
| 2 | `zone_id` | numeric | 8 | english |  | zone id |
| 3 | `location_name_english` | nvarchar | 200 | arabic |  | station name english |
| 4 | `location_name_arabic` | nvarchar | 200 | english |  | station name arabic |
| 5 | `line_name` | nvarchar | 200 | english |  | metro line name (value = red or green) |
| 6 | `station_location_longitude` | numeric | 9,6 | english |  | longitude part of bus stop coordinate |
| 7 | `station_location_latitude` | numeric | 9,6 | english |  | latitude part of bus stop coordinate |
| 8 | `station_opening_date` | date | 10 | english |  | station opening date |
| 9 | `station_closing_date` | date | 10 | english |  | station closing date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
