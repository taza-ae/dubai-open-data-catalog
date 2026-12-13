# Taxi Stand Locations

<p dir="rtl" lang="ar">مواقع مواقف سيارات الأجرة</p>

Geographic locations of taxi stands, with the name and latitude and longitude of each stand, for use in mapping applications.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | quarterly (as published: at source “Quarterly”; to the portal “monthly”) |
| Format stated | Text File |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/469841](https://data.dubai/en/l/469841) |
| API address | `https://apis.data.dubai/open/rta/rta_taxi_stand_locations-open-api` (needs a key from the portal) |
| Dataset key | `rta_taxi_stand_locations` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-registers/rta_taxi_stand_locations-open` (now opens the portal's home page) |
| First published | 2019-10-03 |

**The publisher's description, first sentence:**

> This dataset provides the geographic locations of taxi stands (cab ranks) across Dubai, including each stand’s name and its latitude/longitude coordinates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `location_name` | varchar | 200 | mix |  | taxi station location name |
| 2 | `location_longitude` | numeric | 15,6 | mix |  | taxi station longitude |
| 3 | `location_latitude` | numeric | 15,6 | mix |  | taxi station latitude |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
