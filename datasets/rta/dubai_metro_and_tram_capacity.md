# Dubai Metro and Tram Capacity

<p dir="rtl" lang="ar">سعة مترو دبي والترام</p>

Annual capacity of Dubai metro and tram services, with transport mode, number of carts and passenger capacity per trip.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “SFTP - PULL”; to the portal “Annually”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/463022](https://data.dubai/en/l/463022) |
| API address | `https://apis.data.dubai/open/rta/rta_dubai_metro_and_tram_capacity-open-api` (needs a key from the portal) |
| Dataset key | `rta_dubai_metro_and_tram_capacity` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-rail/rta_dubai_metro_and_tram_capacity-open` (now opens the portal's home page) |
| First published | 2019-09-26 |

**The publisher's description, first sentence:**

> This dataset provides annually aggregated capacity information for Dubai metro and tram services, including the reporting date, transport mode, number of carts, and passenger capacity per trip.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | date of reporting |
| 2 | `trasportation_mode` | nstring | 200 | mix |  | type of transportation whether it is metro or tram |
| 3 | `carts_num` | numeric | 10 | mix |  | number of carts in the metro or tram or trains |
| 4 | `passenger_capacity` | nstring | 200 | mix |  | number of passengers per transportation mode in each trip |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
