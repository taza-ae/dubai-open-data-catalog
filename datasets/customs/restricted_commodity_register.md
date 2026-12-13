# Restricted Commodities Register

<p dir="rtl" lang="ar">سجل السلع المقيدة</p>

Customs register of commodities under prohibition or restriction, with registration type and number, commodity code and description, partial or full status, dates and requesting authority.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/468836](https://data.dubai/en/l/468836) |
| API address | `https://apis.data.dubai/open/customs/customs_restricted_commodity_register-open-api` (needs a key from the portal) |
| Dataset key | `customs_restricted_commodity_register` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-registers/customs_restricted_commodity_register-open` (now opens the portal's home page) |
| First published | 2025-01-30 |

**The publisher's description, first sentence:**

> Dubai Customs’ register of commodities that are subject to current prohibitions or restrictions, including commodity codes and descriptions, registration type and number, partial/full status, and effective start and end dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `restrictedcommodityregisterid` | numeric | 19 | english | primary | unique identifier for restricted commodity |
| 2 | `registrationno` | numeric | 19 | english |  | registration no of the prohibition or restriction |
| 3 | `registrationtype` | nvarchar | 1 | english |  | prohibition or restriction |
| 4 | `commoditycode` | nvarchar | 16 | english |  | commodity code |
| 5 | `commoditydescription` | nvarchar | 1000 | mix |  | description of the commodity |
| 6 | `ispartial` | numeric | 1 | english |  | is it a partial or full  prohibition? |
| 7 | `requestingagencyname` | nvarchar | 50 | mix |  | requested by authority name |
| 8 | `requestingdepartmentname` | nvarchar | 50 | mix |  | requested by authority department name |
| 9 | `durationtype` | numeric | 10 | english |  | type of duration of effectiveness |
| 10 | `registerfromdate` | timestamp |  | english |  | effective start date |
| 11 | `registertodate` | timestamp |  | english |  | effective end date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
