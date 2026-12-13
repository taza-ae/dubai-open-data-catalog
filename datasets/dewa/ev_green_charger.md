# Electric Vehicles Green Charger Points

<p dir="rtl" lang="ar">الشاحن الأخضر للسيارات الكهربائية</p>

Registry of green electric vehicle charging points, with location name and address, Hubject ID, connector type and count, and coordinates.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | hourly (as published: at source “Hourly”; to the portal “Monthly”) |
| Format stated | xml |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/463924](https://data.dubai/en/l/463924) |
| API address | `https://apis.data.dubai/open/dewa/dewa_ev_green_charger-open-api` (needs a key from the portal) |
| Dataset key | `dewa_ev_green_charger` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-location/dewa_ev_green_charger-open` (now opens the portal's home page) |
| First published | 2021-03-14 |

**The publisher's description, first sentence:**

> A registry information for green charger electric vehicle charging points in Dubai, including location name and address, Hubject identity, connector type and count, and geographic coordinates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `devicedb_id` | text | 50 | mix | primary | unique identifier that is assigned to a charging cycle |
| 2 | `hubelean_id` | text | 50 | mix | primary | unique hubeleon identity assigned to the charge point. |
| 3 | `location_name` | text | 255 | mix | primary | location of the charge point. |
| 4 | `location_address` | text | 255 | mix | primary | street and area address for the location of the charge point |
| 5 | `longitude` | text | 50 | mix | primary | geographical longitude of the device location. used in conjunction with the latitude it can be used for precise location on a map. |
| 6 | `latitude` | text | 50 | mix | primary | geographical latitude of the device location. used in conjunction with the longitude it can be used for precise location on a map |
| 7 | `totalnbofconnectors` | varchar | 5 | mix | primary | number of conenctor |
| 8 | `connectortype` | varchar | 400 | mix | primary | connector type |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
