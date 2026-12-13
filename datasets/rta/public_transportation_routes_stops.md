# Public Transportation Routes Stops

<p dir="rtl" lang="ar">محطات ومسارات النقل العام</p>

Route and stop details for public transport, with route name, type and direction, stop order, service frequency, depot, first and last stops and stop coordinates.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | weekly (as published: at source “Others”; to the portal “Weekly”) |
| Format stated | csv |
| Columns | 26 |
| Official page | [https://data.dubai/en/l/467874](https://data.dubai/en/l/467874) |
| API address | `https://apis.data.dubai/open/rta/rta_public_transportation_routes_stops-open-api` (needs a key from the portal) |
| Dataset key | `rta_public_transportation_routes_stops` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-registers/rta_public_transportation_routes_stops-open` (now opens the portal's home page) |
| First published | 2020-11-25 |

**The publisher's description, first sentence:**

> Route-level and stop-level details for Dubai’s public transport services, including buses as well as metro, tram, and marine modes, with attributes such as route names and directions, stop sequence, service frequency, operating days/hours, and stop coordinates and amenities.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | english |  | date of reporting |
| 2 | `pattern` | nvarchar | 200 | english |  | metro ,tram, marine and bus |
| 3 | `route_name` | nvarchar | 200 | mix | primary | name of the route |
| 4 | `route_type` | numeric | 4 | english |  | type of the route (urban, feeder, intercity etc.) in case is bus( null=0 urban=1 express=2 feeder=3 night=4 inter-city=5 scenario=6 regular=7 private=8) |
| 5 | `route_stops` | numeric | 6 | english |  | number of stops on the route |
| 6 | `route_direction` | numeric | 1 | english | primary | direction of the route 1:( bus :in metro-red: rashidiya to uae exchange metro-green: etisalat to creek tram: jumeirah lakes towers to al sufouh ) 2:( bus :out metro-red: uae exchange to rashidiya metro-green:creek to etisalat tram:al sufouh to jumeirah lakes towers ) |
| 7 | `first_stop` | nvarchar | 200 | english |  | starting location of the route |
| 8 | `last_stop` | nvarchar | 200 | english |  | ending location of the route |
| 9 | `depot_name` | nvarchar | 200 | mix |  | name of the origin depot |
| 10 | `route_frequency` | numeric | 3 | english |  | average route frequency |
| 11 | `route_number_of_services` | numeric | 2 | english |  | number of services per day |
| 12 | `stop_order_number` | numeric | 2 | english | primary | order of bus stop in route |
| 13 | `stop_name` | nvarchar | 200 | mix |  | bus stop name |
| 14 | `stop_id` | nvarchar | 10 | english | primary | bus stop id |
| 15 | `route_length` | numeric | 38 | english |  | length of route in case of bus |
| 16 | `operated_days` | numeric | 10 | english |  | number of days of the week, this route operates. in case of bus |
| 17 | `operated_hours` | numeric | 10 | english |  | number of hours of the day, this route operates in case of bus |
| 18 | `street_name` | nvarchar | 200 | mix |  | name of the street of the bus stop |
| 19 | `stop_location_longitude` | numeric | 9,6 | english |  | longitude part of bus stop coordinate or rail/marine station |
| 20 | `stop_location_latitude` | numeric | 9,6 | english |  | latitude part of bus stop coordinate or rail/marine station |
| 21 | `bus_stop_type` | nvarchar | 200 | english |  | type of bus stop - pole, flag, covered, ac shelter |
| 22 | `time_table_panel` | nvarchar | 5 | english |  | yes/no to whether there is a timetable panel available at the stop |
| 23 | `mupi_available` | nvarchar | 5 | english |  | yes/no to whether there is a timetable with map available at the stop. |
| 24 | `rtpi_available` | nvarchar | 5 | english |  | yes/no to wheter there is real time passenger information available at the stop. |
| 25 | `last_survey_date` | date |  | english |  | date of last survey (to show recency of the information). |
| 26 | `transport_mode` | nvarchar | 200 | english |  | metro ,tram, marine and bus |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
