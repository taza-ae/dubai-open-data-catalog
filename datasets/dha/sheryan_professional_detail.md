# Details of Active Health Professionals Registered in Dubai through Sheryan, Dubai Health Licensing System

<p dir="rtl" lang="ar">تفاصيل المهنيين الصحيين العاملين في المنشآت الصحية والمسجلين في نظام التراخيص الصحية في دبي ( شريان)</p>

Details of active licensed health professionals, with identifiers, names, gender, nationality, professional category and the facility, location and contact information linked to each.

| | |
|---|---|
| Publisher | Dubai Health Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | daily (as published: to the portal “Daily”) |
| Format stated | text/csv |
| Columns | 32 |
| Official page | [https://data.dubai/en/l/469230](https://data.dubai/en/l/469230) |
| API address | `https://apis.data.dubai/open/dha/dha_sheryan_professional_detail-open-api` (needs a key from the portal) |
| Dataset key | `dha_sheryan_professional_detail` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dha-licenses/dha_sheryan_professional_detail-open` (now opens the portal's home page) |
| First published | 2022-04-11 |

**The publisher's description, first sentence:**

> Details of active health professionals registered in Dubai, including identifiers, names, gender and nationality, professional category, and associated facility and location/contact information.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `uniqueid` | nvarchar | 50 | mix | primary |  |
| 2 | `fullnameenglish` | nvarchar | 200 | mix |  |  |
| 3 | `fullnamearabic` | nvarchar | 500 | mix |  |  |
| 4 | `professionalcategoryid` | nvarchar | 50 | mix |  |  |
| 5 | `professionalcategoryenglish` | nvarchar | 100 | mix |  |  |
| 6 | `professionalcategoryarabic` | nvarchar | 100 | mix |  |  |
| 7 | `facilityid` | numeric | 19 | mix |  |  |
| 8 | `facilitynameenglish` | nvarchar | 500 | mix |  |  |
| 9 | `facilitynamearabic` | nvarchar | 500 | mix |  |  |
| 10 | `areaid` | nvarchar | 250 | mix |  |  |
| 11 | `addresslineone` | nvarchar | 250 | mix |  |  |
| 12 | `addresslinetwoenglish` | nvarchar | 400 | mix |  |  |
| 13 | `addresslinetwoarabic` | nvarchar | 400 | mix |  |  |
| 14 | `pobox` | nvarchar | 50 | mix |  |  |
| 15 | `website` | nvarchar | 500 | mix |  |  |
| 16 | `telephone1` | nvarchar | 100 | mix |  |  |
| 17 | `telephone2` | nvarchar | 100 | mix |  |  |
| 18 | `fax` | nvarchar | 100 | mix |  |  |
| 19 | `emailaddress` | nvarchar | 100 | mix |  |  |
| 20 | `issueto` | date | 29 | mix |  |  |
| 21 | `status` | nvarchar | 50 | mix |  |  |
| 22 | `gender_english` | nvarchar | 500 | mix |  |  |
| 23 | `gender_arabic` | nvarchar | 500 | mix |  |  |
| 24 | `gender` | nvarchar | 6 | mix |  | gender |
| 25 | `nationalityid` | nvarchar | 50 | mix |  |  |
| 26 | `xcoordinate` | numeric | 15,12 | mix |  |  |
| 27 | `ycoordinate` | numeric | 15,12 | mix |  |  |
| 28 | `areaenglish` | nvarchar | 500 | mix |  |  |
| 29 | `areaarabic` | nvarchar | 500 | mix |  |  |
| 30 | `nationality_english` | nvarchar | 100 | mix |  |  |
| 31 | `nationality_arabic` | nvarchar | 100 | mix |  |  |
| 32 | `documentid` | numeric | 19 | mix |  | photodocumentid |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
