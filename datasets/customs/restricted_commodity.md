# Restricted Commodities

<p dir="rtl" lang="ar">السلع المقيدة</p>

List of commodities under current prohibition or restriction, with code and name, partial or full status, duration type, start and end dates and the requesting agency and department.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | hourly (as published: at source “Hourly”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/468818](https://data.dubai/en/l/468818) |
| API address | `https://apis.data.dubai/open/customs/customs_restricted_commodity-open-api` (needs a key from the portal) |
| Dataset key | `customs_restricted_commodity` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_restricted_commodity-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This data set provides a list of commodities subject to current prohibitions or restrictions, including commodity codes and names, effective start/end dates, duration type, and whether the measure is partial or full, along with the requesting agency and department.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `commoditycode` | nstring | 8 | english |  | commodity code |
| 2 | `commodityname` | nstring | 100 | english |  | name of the commodity |
| 3 | `ispartial` | numeric | 10 | english |  | is it a partial or full  prohibition? |
| 4 | `requestingagencyname` | nstring | 50 | english |  | requested by authority name |
| 5 | `requestingdepartmentname` | nstring | 50 | english |  | requested by authority department name |
| 6 | `durationtype` | numeric | 10 | english |  | type of duration of effectiveness |
| 7 | `startdate` | datetime |  | english |  | effective start date |
| 8 | `enddate` | datetime |  | english |  | effective end date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
