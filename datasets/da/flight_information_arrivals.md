# Flight Arrival Information to Dubai Airports

<p dir="rtl" lang="ar">معلومات عن الرحلات القادمة إلى مطارات دبي</p>

Operational information on arriving flights at Dubai International and Dubai World Central, with flight number, airline, origin, status and aircraft registration.

| | |
|---|---|
| Publisher | Dubai Airports |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 36 |
| Official page | [https://data.dubai/en/l/463958](https://data.dubai/en/l/463958) |
| API address | `https://apis.data.dubai/open/da/da_flight_information_arrivals-open-api` (needs a key from the portal) |
| Dataset key | `da_flight_information_arrivals` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dubai-airports/da_flight_information_arrivals-open` (now opens the portal's home page) |
| First published | 2020-03-05 |

**The publisher's description, first sentence:**

> This dataset provides operational flight arrival information for Dubai International Airport and Dubai World Central, published by Dubai Airports.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `aodbuniquefield` | number | 10 | english | primary | unique identifier for the flight |
| 2 | `flightstatus` | nvarchar | 32 | english |  | status description of the flight eg : arrived ,landed , boarding ,final call etc |
| 3 | `aircraftregistration` | nvarchar | 200 | english |  | alphanumeric identifier for the flight eg :a6ali |
| 4 | `tenmileout` | datetime |  | english |  | ten miles out time |
| 5 | `flightnumber` | varchar2 | 10 | english |  | alphanumeric flight number , airline iata code + number : aa123 |
| 6 | `traffictypecode` | varchar2 | 2 | english |  | traffic type code of the flight eg: passenger /cargo etc (ps,pe) |
| 7 | `arrivalordeparture` | varchar2 | 2 | english |  | arrival or departure identifier a/d |
| 8 | `lastchanged` | datetime |  | english |  | 2019-05-01t06:58:01, last updated time |
| 9 | `airlinecode_iata` | varchar2 | 2 | english |  | ek, two letter code for the airline which operates the flight |
| 10 | `airlinecode_icao` | varchar2 | 3 | english |  | uae, three letter code for the airline which operates the flight |
| 11 | `jointflightnumber` | nvarchar | 110 | english |  | b6 5061 qf 8419, all flight numbers related to the main flight |
| 12 | `origin_iata` | varchar2 | 3 | english |  | syd, , iata three letter code for the origin airport |
| 13 | `origin_icao` | varchar2 | 4 | english |  | icao four letter code for the origin airport |
| 14 | `via_iata` | nvarchar | 10 | english |  | iata three letter code for the via(route) airport |
| 15 | `via_icao` | varchar2 | 4 | english |  | icao three letter code for the via(route) airport |
| 16 | `destination_iata` | varchar2 | 3 | english |  | iata three letter code for the destination airport |
| 17 | `destination_icao` | varchar2 | 4 | english |  | icao four letter code for the destination airport |
| 18 | `aircraft_iata` | varchar2 | 4 | english |  | iata sub category code of the operating flight |
| 19 | `aircraft_icao` | varchar2 | 5 | english |  | icao main category code of the operating flight |
| 20 | `flightstatuscode` | varchar2 | 5 | english |  | flight status code |
| 21 | `publicscheduleddatetime` | datetime |  | english |  | the scheduled arrivals time of a departing flight that is made public |
| 22 | `scheduledinblocktime` | datetime |  | english |  | scheduled arrival time of a flight to dxb |
| 23 | `estimatedinblocktime` | datetime |  | english |  | estimated arrival time of a flight to dxb(estimatedinblocktime) |
| 24 | `actuallandingtime` | datetime |  | english |  | the time when aircraft landed on the runway |
| 25 | `actualinblocktime` | datetime |  | english |  | the time when the aircraft was parked in the stand |
| 26 | `aircraftparkingposition` | varchar2 | 5 | english |  | the name of the stand the aircraft is parked |
| 27 | `baggageclaimunit` | nvarchar | 4 | english |  | the baggage belt number from where the passenger can pick up the luggage |
| 28 | `airlinename` | nvarchar | 255 | english |  | name of the airline which is the operating the flight |
| 29 | `originname` | nvarchar | 255 | english |  | city name of the last origin |
| 30 | `vianame` | nvarchar | 255 | english |  | city name of the via |
| 31 | `traffictype` | nvarchar | 255 | english |  | traffic type description of the flight |
| 32 | `aircraftterminal` | varchar2 | 2 | english |  | terminal from which the flight is operating |
| 33 | `airlinenamea` | nvarchar | 255 | arabic |  | name of the airline which is operating the flight in arabic |
| 34 | `originnamea` | nvarchar | 255 | arabic |  | city name of the last origin in arabic |
| 35 | `vianamea` | nvarchar | 255 | arabic |  | city name of the via in arabic |
| 36 | `flightstatustexta` | nvarchar | 255 | arabic |  | flight status description in arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
