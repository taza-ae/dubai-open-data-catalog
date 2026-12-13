# Vehicle Clearance Certificate Issuance Centers

<p dir="rtl" lang="ar">مراكز إصدار شهادة تخليص المركبات</p>

List of vehicle clearance certificate issuance centres, with location code, names in English and Arabic, contact details and coordinates.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/470423](https://data.dubai/en/l/470423) |
| API address | `https://apis.data.dubai/open/customs/customs_vehicle_clearance_certificate_issuance_centers-open-api` (needs a key from the portal) |
| Dataset key | `customs_vehicle_clearance_certificate_issuance_centers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-licenses/customs_vehicle_clearance_certificate_issuance_centers-open` (now opens the portal's home page) |
| First published | 2019-06-09 |

**The publisher's description, first sentence:**

> This dataset provides a list of vehicle clearance certificate (VCC) issuance centers across Dubai, including location codes, English and Arabic center names, contact details, and geographic coordinates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `locationcode` | nstring | 5 | english | primary | vcc office location code |
| 2 | `locationnameenglish` | nstring | 200 | english |  | vcc office location name in english |
| 3 | `locationnamearabic` | nstring | 200 | arabic |  | vcc office location name in arabic |
| 4 | `pobox` | nstring | 20 | english |  | p.o. box |
| 5 | `phonenumber` | nstring | 30 | english |  | phone number |
| 6 | `faxnumber` | nstring | 30 | english |  | fax number |
| 7 | `email` | nstring | 60 | english |  | email |
| 8 | `longitude` | nstring | 30 | english |  | longitude of the vcc office |
| 9 | `latitude` | nstring | 30 | english |  | latitude of the vcc office |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
