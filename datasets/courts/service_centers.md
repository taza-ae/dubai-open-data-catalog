# Dubai Courts Service Centers

<p dir="rtl" lang="ar">مراكز الخدمة لمحاكم دبي</p>

Directory of court service centres, with centre code, Arabic and English names, phone, mobile and email contacts, Makani number and addresses.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | xml |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/469072](https://data.dubai/en/l/469072) |
| API address | `https://apis.data.dubai/open/courts/courts_service_centers-open-api` (needs a key from the portal) |
| Dataset key | `courts_service_centers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-general/courts_service_centers-open` (now opens the portal's home page) |
| First published | 2020-03-31 |

**The publisher's description, first sentence:**

> This dataset provides a directory of Dubai Courts service centers, including each center’s code, Arabic and English names, contact details (phone, mobile, email), Makani location, and addresses.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `center_code` | nvarchar | 10 | english | primary | service center code |
| 2 | `center_name_ar` | nvarchar | 200 | arabic |  | service center name in arabic |
| 3 | `center_name_eng` | nvarchar | 200 | english |  | service center name in english |
| 4 | `phone` | nvarchar | 15 | english |  | land line phone |
| 5 | `mobile_no` | nvarchar | 15 | english |  | mobile number |
| 6 | `email` | nvarchar | 80 | english |  | email address |
| 7 | `makani` | nvarchar | 10 | english |  | makani location |
| 8 | `address_ar` | nvarchar | 200 | arabic |  | service center address in arabic |
| 9 | `address_en` | nvarchar | 200 | english |  | service center address in english |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
