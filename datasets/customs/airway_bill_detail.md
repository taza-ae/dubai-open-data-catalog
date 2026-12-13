# Airway Bill Details

<p dir="rtl" lang="ar">تفاصيل بوليصة الشحن الجوي</p>

Line-item records for airway bills, with goods description, shipment type, pieces, weight and volume, and origin and destination airport cities.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 21 |
| Official page | [https://data.dubai/en/l/459114](https://data.dubai/en/l/459114) |
| API address | `https://apis.data.dubai/open/customs/customs_airway_bill_detail-open-api` (needs a key from the portal) |
| Dataset key | `customs_airway_bill_detail` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_airway_bill_detail-open` (now opens the portal's home page) |
| First published | 2019-09-22 |

**The publisher's description, first sentence:**

> This dataset provides detailed records for airway bill line items, including goods descriptions, shipment type, number of pieces, weight and volume with units, and origin and destination airport city identifiers and codes, along with creation and modification timestamps.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `airwaybilldetailid` | number | 22 | english | primary | airway bill detail id |
| 2 | `airwaybillid` | number | 22 | english |  | airway bill id |
| 3 | `originairportcityid` | number | 22 | english |  | origin airport city id |
| 4 | `originairportcitycode` | nstring | 10 | english |  | origin airport city code |
| 5 | `originairportcityname` | nstring | 255 | english |  | origin airport city name |
| 6 | `destairportcityid` | number | 22 | english |  | dest airport city id |
| 7 | `destairportcitycode` | nstring | 10 | english |  | dest airport city code |
| 8 | `destairportcityname` | nstring | 255 | english |  | dest airport city name |
| 9 | `weighttypeid` | number | 22 | english |  | weight type id |
| 10 | `weighttypename` | nstring | 255 | english |  | weight type name |
| 11 | `weight` | number | 22 | english |  | weight |
| 12 | `volumetypeid` | number | 22 | english |  | volume type id |
| 13 | `volumetypename` | nstring | 255 | english |  | volume type name |
| 14 | `volume` | number | 22 | english |  | volume |
| 15 | `numberofpieces` | number | 22 | english |  | number of pieces |
| 16 | `shipmenttypeid` | number | 22 | english |  | shipment type id |
| 17 | `shipmenttypename` | nstring | 255 | english |  | shipment type name |
| 18 | `goodsdesc` | nstring | 50 | english |  | goods desc |
| 19 | `isactive` | number | 22 | english |  | is active |
| 20 | `createddate` | datetime | 29 | english |  | created date |
| 21 | `modifieddate` | datetime | 29 | english |  | modified date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
