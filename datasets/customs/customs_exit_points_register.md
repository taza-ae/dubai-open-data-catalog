# Customs' Exit Points Locations Register

<p dir="rtl" lang="ar">سجل نقاط ومواقع الخروج الجمركية</p>

Register of customs exit point locations, with identifiers, codes, English and Arabic names, country, emirate, active status and validity dates.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/461944](https://data.dubai/en/l/461944) |
| API address | `https://apis.data.dubai/open/customs/customs_customs_exit_points_register-open-api` (needs a key from the portal) |
| Dataset key | `customs_customs_exit_points_register` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-registers/customs_customs_exit_points_register-open` (now opens the portal's home page) |
| First published | 2025-01-30 |

**The publisher's description, first sentence:**

> A register of customs exit point locations where goods can depart the country or undergo related customs procedures.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `locationregisterid` | numeric | 19 | english | primary | unique serial number |
| 2 | `locationcode` | nvarchar | 5 | english |  | exit point location code |
| 3 | `locationnameenglish` | nvarchar | 200 | mix |  | exit point location name in english |
| 4 | `locationnamearabic` | nvarchar | 200 | mix |  | exit point location name in arabic |
| 5 | `countryuncode` | nvarchar | 255 | english |  | country code (iso 3166-1 alpha-2 code) |
| 6 | `countryname` | nvarchar | 255 | mix |  | name of the country |
| 7 | `emiratename` | nvarchar | 255 | mix |  | name of the emirate (in case of uae) |
| 8 | `activeinactive` | numeric | 1 | english |  | status of exit points |
| 9 | `registerfromdate` | timestamp | 25 | english |  | effective from date of the record |
| 10 | `registertodate` | timestamp | 25 | english |  | effective to date of the record |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
