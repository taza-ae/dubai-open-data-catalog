# Customs Exit Points

<p dir="rtl" lang="ar">نقاط الخروج الجمركية</p>

Reference list of Dubai Customs exit points where goods may leave the country, with location codes, names and contact details.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/461928](https://data.dubai/en/l/461928) |
| API address | `https://apis.data.dubai/open/customs/customs_customs_exit_points-open-api` (needs a key from the portal) |
| Dataset key | `customs_customs_exit_points` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_customs_exit_points-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides a reference list of Dubai Customs exit point locations where goods may leave the country or be processed under the relevant customs procedures, including location codes, names in English and Arabic, and contact details It can be …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `locationcode` | nstring | 5 | english | primary | exit point location code |
| 2 | `locationnameenglish` | nstring | 200 | english |  | exit point location name in english |
| 3 | `locationnamearabic` | nstring | 200 | arabic |  | exit point location name in arabic |
| 4 | `pobox` | nstring | 20 | english |  | p.o. box |
| 5 | `phonenumber` | nstring | 30 | english |  | phone number |
| 6 | `faxnumber` | nstring | 30 | english |  | fax number |
| 7 | `email` | nstring | 60 | english |  | email |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
