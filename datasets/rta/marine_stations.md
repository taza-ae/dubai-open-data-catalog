# Marine Stations

<p dir="rtl" lang="ar">محطات النقل البحري</p>

Register of water bus stations with station identifiers, names, route names, coordinates and the period for which each record is valid.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/466243](https://data.dubai/en/l/466243) |
| API address | `https://apis.data.dubai/open/rta/rta_marine_stations-open-api` (needs a key from the portal) |
| Dataset key | `rta_marine_stations` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-marine/rta_marine_stations-open` (now opens the portal's home page) |
| First published | 2020-06-30 |

**The publisher's description, first sentence:**

> This dataset provides location and validity details for marine transport ,water bus stations in Dubai, including station IDs, names, associated route names, and geographic coordinates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `station_id` | numeric | 8 | english | primary | station id |
| 2 | `station_name` | nvarchar | 200 | english |  | marine station name |
| 3 | `route_name` | nvarchar | 200 | english |  | marine route name |
| 4 | `station_location_longitiude` | numeric | 9,6 | english |  | longitude part of station coordinates |
| 5 | `station_location_latitiude` | numeric | 9,6 | english |  | latitude part of station coordinates |
| 6 | `valid_from` | date |  | english |  | station validity start date |
| 7 | `valid_until` | date |  | english |  | station validity end date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
