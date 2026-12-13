# Sheryan Health Facilities Details

<p dir="rtl" lang="ar">تفاصيل المنشآت الصحية النشطة- شريان</p>

Details of active health facilities in the health licensing system, with identifiers, names in English and Arabic, category and subcategory, location, contacts and status and expiry dates.

| | |
|---|---|
| Publisher | Dubai Health Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | daily (as published: to the portal “Daily”) |
| Format stated | text/csv |
| Columns | 23 |
| Official page | [https://data.dubai/en/l/469182](https://data.dubai/en/l/469182) |
| API address | `https://apis.data.dubai/open/dha/dha_sheryan_facility_detail-open-api` (needs a key from the portal) |
| Dataset key | `dha_sheryan_facility_detail` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dha-location/dha_sheryan_facility_detail-open` (now opens the portal's home page) |
| First published | 2018-05-29 |

**The publisher's description, first sentence:**

> This dataset provides details of active health facilities registered in Dubai Health Licensing System, Sheryan .

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | nvarchar | 25 | mix | primary |  |
| 2 | `facilitynameenglish` | nvarchar | 500 | mix |  |  |
| 3 | `facilitynamearabic` | nvarchar | 500 | mix |  |  |
| 4 | `facilitycategorynameenglish` | nvarchar | 500 | mix |  |  |
| 5 | `facilitycategorynamearabic` | nvarchar | 500 | mix |  |  |
| 6 | `facilitysubcategorynameenglish` | nvarchar | 500 | mix |  | facility sub category name in english |
| 7 | `facilitysubcategorynamearabic` | nvarchar | 500 | mix |  | facility sub category name in arabic |
| 8 | `addresslineone` | nvarchar | 500 | mix |  |  |
| 9 | `addresslinetwoenglish` | nvarchar | 500 | mix |  |  |
| 10 | `addresslinetwoarabic` | nvarchar | 500 | mix |  |  |
| 11 | `pobox` | nvarchar | 50 | mix |  |  |
| 12 | `website` | nvarchar | 500 | mix |  |  |
| 13 | `telephone1` | nvarchar | 100 | mix |  |  |
| 14 | `telephone2` | nvarchar | 100 | mix |  |  |
| 15 | `fax` | nvarchar | 100 | mix |  |  |
| 16 | `expirydate` | date |  | mix |  |  |
| 17 | `status` | nvarchar | 50 | mix |  |  |
| 18 | `areaid` | nvarchar | 50 | mix |  |  |
| 19 | `xcoordinate` | numeric | 50 | mix |  |  |
| 20 | `ycoordinate` | numeric | 15,12 | mix |  |  |
| 21 | `email` | numeric | 15,12 | mix |  |  |
| 22 | `areaenglish` | nvarchar | 500 | mix |  |  |
| 23 | `areaarabic` | nvarchar | 500 | mix |  |  |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
