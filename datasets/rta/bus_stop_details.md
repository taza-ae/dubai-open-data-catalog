# Bus Stops Details

<p dir="rtl" lang="ar">تفاصيل مواقف الحافلات</p>

Details of bus stops and the routes serving them, with stop ID, name, street, coordinates, stop type, and whether timetable and passenger information displays are present.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | weekly (as published: at source “Others”; to the portal “Weekly”) |
| Format stated | txt |
| Columns | 14 |
| Official page | [https://data.dubai/en/l/460287](https://data.dubai/en/l/460287) |
| API address | `https://apis.data.dubai/open/rta/rta_bus_stop_details-open-api` (needs a key from the portal) |
| Dataset key | `rta_bus_stop_details` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-bus/rta_bus_stop_details-open` (now opens the portal's home page) |
| First published | 2020-07-14 |

**The publisher's description, first sentence:**

> This dataset provides detailed information on bus stops and their associated routes, including stop identifiers, names, street locations, geographic coordinates, stop type, and the availability of passenger information facilities such as timetable panels, maps, and real-time information.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date | 10 | english |  | date of reporting |
| 2 | `stop_name` | nvarchar | 200 | mix |  | bus stop name |
| 3 | `stop_id` | numeric | 8 | english | primary | bus stop id + stop position (should be unique identifier with the stop id ) |
| 4 | `street_name` | nvarchar | 200 | mix |  | name of the street at the bus stop |
| 5 | `route_name` | nvarchar | 200 | mix | primary | bus route name |
| 6 | `stop_location_longitude` | numeric | 9,6 | english |  | longitude part of bus stop coordinate |
| 7 | `stop_location_latitude` | numeric | 9,6 | english |  | latitude part of bus stop coordinate |
| 8 | `bus_stop_type` | nvarchar | 200 | english |  | type of bus stop - pole, flag, covered, ac shelter |
| 9 | `time_table_panel` | nvarchar | 5 | english |  | yes/no to whether there is a timetable panel available at the stop. |
| 10 | `mupi_available` | nvarchar | 5 | english |  | yes/no to whether there is a timetable with map available at the stop. |
| 11 | `rtpi_available` | nvarchar | 5 | english |  | yes/no to wheter there is real time passenger information available at the stop. |
| 12 | `last_survey_date` | date | 10 | english |  | date of last survey (to show recency of the information). |
| 13 | `valid_from` | date | 10 | english |  | stop validity start date |
| 14 | `valid_until` | date | 10 | english |  | stop validity end date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
