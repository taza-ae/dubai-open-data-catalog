# Flight Information Departures

<p dir="rtl" lang="ar">معلومات الرحلات المغادرة</p>

Operational information on departing flights from Dubai International and Dubai World Central, with flight number, airline, destination, status and terminal.

| | |
|---|---|
| Publisher | Dubai Airports |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 35 |
| Official page | [https://data.dubai/en/l/464032](https://data.dubai/en/l/464032) |
| API address | `https://apis.data.dubai/open/da/da_flight_information_departures-open-api` (needs a key from the portal) |
| Dataset key | `da_flight_information_departures` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-airports/da_flight_information_departures-open` (now opens the portal's home page) |
| First published | 2020-03-08 |

**The publisher's description, first sentence:**

> This dataset provides operational information for departing flights from Dubai International (DXB) and Dubai World Central (DWC).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `aodbuniquefield` | numeric | 10 | english | primary | unique identifier for the flight |
| 2 | `flightstatus` | nvarchar | 32 | english |  | status description of the flight eg : arrived ,landed , boarding ,final call etc |
| 3 | `aircraftregistration` | nvarchar | 200 | english |  | alphanumeric identifier for the flight eg :a6ali |
| 4 | `flightnumber` | varchar2 | 10 | english |  | alphanumeric flight number , airline iata code + number : aa123 |
| 5 | `traffictypecode` | varchar2 | 2 | english |  | traffic type code of the flight eg: passenger /cargo etc |
| 6 | `arrivalordeparture` | varchar2 | 2 | english |  | arrival or departure identifier a/d |
| 7 | `lastchanged` | datetime |  | english |  | 2019-05-01t06:58:01, last updated time |
| 8 | `airlinecode_iata` | varchar2 | 2 | english |  | ek, two letter code for the airline which operates the flight |
| 9 | `airlinecode_icao` | varchar2 | 3 | english |  | uae, three letter code for the airline which operates the flight |
| 10 | `jointflightnumber` | nvarchar | 110 | english |  | b6 5061 qf 8419, all flight numbers related to the main flight |
| 11 | `destination_iata` | varchar2 | 3 | english |  | syd, , iata three letter code for the destination airport |
| 12 | `destination_icao` | varchar2 | 4 | english |  | icao four letter code for the destination airport |
| 13 | `via_iata` | nvarchar | 10 | english |  | iata three letter code for the via(route) airport |
| 14 | `via_icao` | varchar2 | 4 | english |  | icao three letter code for the via(route) airport |
| 15 | `aircraft_iata` | varchar2 | 3 | english |  | iata sub category code of the operating flight |
| 16 | `aircraft_icao` | varchar2 | 5 | english |  | icao main category code of the operating flight |
| 17 | `flightstatuscode` | varchar2 | 5 | english |  | flight status code |
| 18 | `publicscheduleddatetime` | datetime |  | english |  | the scheduled departures time of a departing flight that is made public |
| 19 | `scheduledoffblocktime` | datetime |  | english |  | scheduled departure time of a flight from dxb |
| 20 | `estimatedoffblocktime` | datetime |  | english |  | estimated departure time of a flight from dxb(estimatedoffblocktime) |
| 21 | `actualtakeofftime` | datetime |  | english |  | the time when aircraft departed fom the runway |
| 22 | `actualoffblocktime` | datetime |  | english |  | the time when the aircraft was pushed back from the stand |
| 23 | `aircraftparkingposition` | varchar2 | 5 | english |  | the name of the stand the aircraft is parked |
| 24 | `publicgatenumber` | varchar2 | 5 | english |  | gate number from where the passenger will board the flight |
| 25 | `checkinallocationfrom` | varchar2 | 5 | english |  | check in counter |
| 26 | `checkinallocationto` | varchar2 | 5 | english |  | check in counter |
| 27 | `airlinename` | nvarchar | 255 | english |  | name of the airline which is the operating the flight |
| 28 | `vianame` | nvarchar | 255 | english |  | city name of the via |
| 29 | `destinationname` | nvarchar | 255 | english |  | city name of the destination |
| 30 | `traffictype` | nvarchar | 255 | english |  | traffic type description of the flight |
| 31 | `aircraftterminal` | varchar2 | 2 | english |  | terminal from which the flight is operating |
| 32 | `airlinenamea` | nvarchar | 255 | arabic |  | name of the airline which is operating the flight in arabic |
| 33 | `destinationnamea` | nvarchar | 255 | arabic |  | city name of the last destination in arabic |
| 34 | `vianamea` | nvarchar | 255 | arabic |  | city name of the via in arabic |
| 35 | `flightstatustexta` | nvarchar | 255 | arabic |  | flight status description in arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
