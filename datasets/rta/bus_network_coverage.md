# Bus Network Coverage

<p dir="rtl" lang="ar">شبكة الحافلات على مستوى المناطق المجتمعية</p>

Bus network coverage by community, with population, Makani points, bus stops per square kilometre and the population living within 400 metres of a stop.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | weekly (as published: at source “Weekly”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/459773](https://data.dubai/en/l/459773) |
| API address | `https://apis.data.dubai/open/rta/rta_bus_network_coverage-open-api` (needs a key from the portal) |
| Dataset key | `rta_bus_network_coverage` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-bus/rta_bus_network_coverage-open` (now opens the portal's home page) |
| First published | 2021-05-27 |

**The publisher's description, first sentence:**

> This dataset provides community-level indicators on bus network coverage as of the reporting date, including community area, population, Makani points, bus stops per square kilometer, accessible population within 400 meters of a stop, and geographic coverage.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date | 10 | english |  | date of reporting |
| 2 | `community_num` | numeric | 9 | english | primary | community number |
| 3 | `community_name` | nvarchar | 200 | english |  | name of community |
| 4 | `community_area_size` | numeric | 9 | english |  | area of community by square km |
| 5 | `makani_points` | numeric | 9 | english |  | number of makani points within the community |
| 6 | `population` | numeric | 9 | english |  | population of the community |
| 7 | `nume_of_bus_stops` | numeric | 9 | english |  | number of bus stops per square km |
| 8 | `accessible_population` | numeric | 9 | english |  | population within 400 meters of the bus stop. |
| 9 | `geographic_coverage` | numeric | 9 | english |  | geographic coverage of the community |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
