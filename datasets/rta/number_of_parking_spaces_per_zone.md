# Number of Parking Spaces Per Zone

<p dir="rtl" lang="ar">عدد أماكن وقوف السيارات لكل منطقة</p>

Number of parking spaces in each parking zone, with the community number and the community name in English and Arabic.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “under demand”; to the portal “On Demand”) |
| Format stated | Text File |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/466621](https://data.dubai/en/l/466621) |
| API address | `https://apis.data.dubai/open/rta/rta_number_of_parking_spaces_per_zone-open-api` (needs a key from the portal) |
| Dataset key | `rta_number_of_parking_spaces_per_zone` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-parking/rta_number_of_parking_spaces_per_zone-open` (now opens the portal's home page) |
| First published | 2018-04-20 |

**The publisher's description, first sentence:**

> This dataset provides the number of parking spaces by parking area (zone) and community in Dubai, including community names in English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `parking_area` | varchar | 5 | mix | primary | parking zone number |
| 2 | `community_num` | int | 32 | mix |  | community number |
| 3 | `community_name_en` | varchar | 50 | mix |  | community name (english) |
| 4 | `community_name_ar` | nvarchar | 50 | mix |  | community name (arabic) |
| 5 | `park_spaces_count` | int | 32 | mix |  | nº of parking spaces |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
