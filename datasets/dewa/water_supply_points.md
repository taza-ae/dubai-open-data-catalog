# Water Supply Points

<p dir="rtl" lang="ar">نقاط إمداد وتزويد المياه</p>

List of water supply points used to sell and distribute water, such as ports and tanker filling points, with their locations, linked distribution points and operating timings.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | when changed (as published: at source “Once any new Supply Point is opened or existing supply point is closed”; to the portal “Once any new Supply Point is opened or existing supply point is closed”) |
| Format stated | Text File |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/471034](https://data.dubai/en/l/471034) |
| API address | `https://apis.data.dubai/open/dewa/dewa_water_supply_points-open-api` (needs a key from the portal) |
| Dataset key | `dewa_water_supply_points` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-location/dewa_water_supply_points-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset lists Dubai Electricity and Water Authority (DEWA) water supply points used for the sale and distribution of water, such as ports and tanker filling points.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `location` | varchar | 255 | english | primary | dewa water supply point are avaliable at dewa web site. |
| 2 | `distribution_point` | text | 255 | english |  | dewa distribution for water supply point are avaliable at dewa web site, which contains the details of the location and telephone and mobile number |
| 3 | `timings` | varchar | 100 | english |  | the orperation timing of water supply is available at all points for 24 hours a day except at creek jetty, where it is available from 9.00 am to 5.00 pm on all days except fridays. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
