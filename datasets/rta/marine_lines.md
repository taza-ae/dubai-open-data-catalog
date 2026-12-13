# Marine Transport Lines

<p dir="rtl" lang="ar">خطوط النقل البحري</p>

Register of marine transport routes with route name and description, direction, mode, start and end stations, and the number of stops between them.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/466199](https://data.dubai/en/l/466199) |
| API address | `https://apis.data.dubai/open/rta/rta_marine_lines-open-api` (needs a key from the portal) |
| Dataset key | `rta_marine_lines` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-marine/rta_marine_lines-open` (now opens the portal's home page) |
| First published | 2021-05-27 |

**The publisher's description, first sentence:**

> This dataset provides route-level information on Dubai’s marine transport lines, including report date, route code and description, direction, mode, start and end stations, and number of intermediate stops.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `date` | date |  | english |  | report date |
| 2 | `route_name` | nvarchar | 30 | english | primary | route name /route code |
| 3 | `route_description` | nvarchar | 400 | mix |  | route description |
| 4 | `route_direction` | nvarchar | 15 | mix | primary | in/out of the direction |
| 5 | `marine_mode` | nvarchar | 200 | english | primary | mode of marine transport |
| 6 | `start_station` | nvarchar | 200 | mix |  | start station name |
| 7 | `end_station` | nvarchar | 200 | mix |  | end station name |
| 8 | `number_of_stops` | numeric | 8 | english |  | number of intermediate stops |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
