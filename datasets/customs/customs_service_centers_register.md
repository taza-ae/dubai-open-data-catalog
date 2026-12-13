# Customs Service Centers Register

<p dir="rtl" lang="ar">سجل بالمراكز الجمركية</p>

Register of Customs service centres in Dubai, with location codes, English and Arabic names, contact details, coordinates and clearance indicators.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 14 |
| Official page | [https://data.dubai/en/l/461976](https://data.dubai/en/l/461976) |
| API address | `https://apis.data.dubai/open/customs/customs_customs_service_centers_register-open-api` (needs a key from the portal) |
| Dataset key | `customs_customs_service_centers_register` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-registers/customs_customs_service_centers_register-open` (now opens the portal's home page) |
| First published | 2025-01-30 |

**The publisher's description, first sentence:**

> A register of Customs service centers in Dubai, including location codes and names (English/Arabic), contact details, PO box, geographic coordinates, and indicators for bureau and vehicle clearance offices.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `locationregisterid` | numeric | 19 | english | primary | unique serial number |
| 2 | `locationcode` | nvarchar | 5 | english |  | customs service center location code |
| 3 | `locationnameenglish` | nvarchar | 200 | mix |  | customs service center location name in english |
| 4 | `locationnamearabic` | nvarchar | 200 | mix |  | customs service center location name in arabic |
| 5 | `pobox` | nvarchar | 20 | english |  | p.o. box |
| 6 | `phonenumber` | nvarchar | 30 | english |  | phone number (format: xxxxxxxx/0x-xxxxxxx/05x-xxxxxxx) |
| 7 | `email` | nvarchar | 60 | mix |  | email |
| 8 | `longitude` | nvarchar | 30 | english |  | longitude of the bureau office (epsg 4326) |
| 9 | `latitude` | nvarchar | 30 | english |  | latitude of the bureau office (epsg 4326) |
| 10 | `isbureauoffice` | numeric | 1 | english |  | bureau office identifier |
| 11 | `isvccoffice` | numeric | 1 | english |  | vehicle clearance center office identifier |
| 12 | `activeinactive` | numeric | 1 | english |  | status of service centers |
| 13 | `registerfromdate` | timestamp |  | english |  | effective from date of the record |
| 14 | `registertodate` | timestamp |  | english |  | effective to date of the record |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
