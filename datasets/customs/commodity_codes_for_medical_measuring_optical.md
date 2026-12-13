# Commodity Codes for Medical Measuring Optical

<p dir="rtl" lang="ar">رموز السلع الجمركية للأجهزة الطبية والبصرية وأدوات القياس</p>

List of active Harmonized System commodity codes for optical, photographic, measuring, medical and musical goods and watches, with descriptions, measurement unit and duty rates.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | hourly (as published: at source “Hourly”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/460755](https://data.dubai/en/l/460755) |
| API address | `https://apis.data.dubai/open/customs/customs_commodity_codes_for_medical_measuring_optical-open-api` (needs a key from the portal) |
| Dataset key | `customs_commodity_codes_for_medical_measuring_optical` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_commodity_codes_for_medical_measuring_optical-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides a list of active Harmonized System (HS) commodity codes covering optical, photographic and cinematographic goods, measuring and medical/surgical instruments, clocks and watches, musical instruments, and related parts and accessories.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `commoditycode` | nstring | 8 | english | primary | commodity code |
| 2 | `commodityname` | nstring | 100 | english |  | name of the commodity |
| 3 | `description` | nstring | 1000 | english |  | description of the commodity |
| 4 | `consignmenttypename` | nstring | 50 | english |  | consignment type description |
| 5 | `measurementname` | nstring | 50 | english |  | unit of measurement description |
| 6 | `effectivefromdate` | datetime | 50 | english |  | effective from date |
| 7 | `dutypercentage` | decimal | 19,2 | english |  | duty rate |
| 8 | `specificdutyrate` | decimal | 12,2 | english |  | specific duty rate. this duty rate is based on factors like weight or quantity of the item. currently applicable only to certain commodities. |
| 9 | `specificdutyratequantity` | numeric | 10 | english |  | quantity for which specific duty rate is applied. currently applicable only to certain commodities. |
| 10 | `specificdutyratemeasurementname` | nstring | 50 | english |  | unit of measurement description. currently applicable only to certain commodities. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
