# Public Transportation Stations

<p dir="rtl" lang="ar">محطات النقل العام في دبي</p>

Station-level information for metro, tram, marine and bus modes, with names in Arabic and English, station codes, service status, zone and line details, coordinates and operating hours.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | quarterly (as published: at source “Others”; to the portal “Quarterly”) |
| Format stated | csv |
| Columns | 31 |
| Official page | [https://data.dubai/en/l/467926](https://data.dubai/en/l/467926) |
| API address | `https://apis.data.dubai/open/rta/rta_public_transportation_stations-open-api` (needs a key from the portal) |
| Dataset key | `rta_public_transportation_stations` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-registers/rta_public_transportation_stations-open` (now opens the portal's home page) |
| First published | 2020-11-25 |

**The publisher's description, first sentence:**

> This dataset provides station-level information for public transport modes including , metro, tram, marine and bus.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `transport_mode` | nvarchar | 50 | english | primary | metro ,tram, marine and bus |
| 2 | `station_name_english` | nvarchar | 200 | english |  | station name in english |
| 3 | `station_name_arabic` | nvarchar | 50 | arabic |  | station name in arabic |
| 4 | `station_number` | nvarchar | 50 | english | primary | station code |
| 5 | `station_location_type_english` | nvarchar | 50 | english |  | station construction location (elevated / underground) in english |
| 6 | `station_location_type_arabic` | nvarchar | 50 | arabic |  | station construction location (elevated / underground) in arabic |
| 7 | `current_service_status` | nvarchar | 50 | english |  | station service status |
| 8 | `number_stops` | numeric | 3 | english |  | number of bus stops in the station (if transport mode is bus) |
| 9 | `number_layby` | numeric | 3 | english |  | number of laybys in the station  (if transport mode is bus) |
| 10 | `customer_facilities` | nvarchar | 200 | english |  | facility availability such as wifi, restrooms, waiting area, air-conditioning, shopping, restaurants, cafã©, vending machines. |
| 11 | `parking_facilities` | nvarchar | 50 | english |  | availability of short-term and long-term parking. |
| 12 | `zone_id` | nvarchar | 50 | english |  | zone id |
| 13 | `line_name` | nvarchar | 250 | english |  | metro line name (value = red or green),and the all route name in case of bus |
| 14 | `station_location_longitude` | numeric | 9,6 | english |  | longitude part of bus stop coordinate |
| 15 | `station_location_latitude` | numeric | 9,6 | english |  | latitude part of bus stop coordinate |
| 16 | `station_opening_date` | date |  | english |  | station opening date |
| 17 | `station_closing_date` | date |  | english |  | station closing date |
| 18 | `station_starttime_saturday` | time |  | english |  | station opening time on saturday |
| 19 | `station_endtime_saturday` | time |  | english |  | station closing time on saturday |
| 20 | `station_starttime_sunday` | time |  | english |  | station opening time on sunday |
| 21 | `station_endtime_sunday` | time |  | english |  | station closing time on sunday |
| 22 | `station_starttime_monday` | time |  | english |  | station opening time on monday |
| 23 | `station_endtime_monday` | time |  | english |  | station closing time on monday |
| 24 | `station_starttime_tuesday` | time |  | english |  | station opening time on tuesday |
| 25 | `station_endtime_tuesday` | time |  | english |  | station closing time on tuesday |
| 26 | `station_starttime_wednesday` | time |  | english |  | station opening time on wednesday |
| 27 | `station_endtime_wednesday` | time |  | english |  | station closing time on wednesday |
| 28 | `station_starttime_thursday` | time |  | english |  | station opening time on thursday |
| 29 | `station_endtime_thursday` | time |  | english |  | station closing time on thursday |
| 30 | `station_starttime_friday` | time |  | english |  | station opening time on friday |
| 31 | `station_endtime_friday` | time |  | english |  | station closing time on friday |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
