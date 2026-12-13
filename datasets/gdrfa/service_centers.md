# A list of Service Centers of GDRFA Dubai

<p dir="rtl" lang="ar">قائمة مراكز الخدمة التابعة للإدارة العامة للهوية وشؤون الأجانب دبي</p>

List of service centres of the identity and foreigners affairs directorate, with branch names, head office flag, locations, contact details, working hours, PO box and coordinates.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Others”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 15 |
| Official page | [https://data.dubai/en/l/469040](https://data.dubai/en/l/469040) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_service_centers-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_service_centers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-location/gdrfa_service_centers-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides a list of service centers of the General Directorate of Identity and Foreigners Affairs Dubai (GDRFA Dubai), including branch names, head office flag, locations (Arabic/English), contact details, working hours, PO Box information, and geographic coordinates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `servicecenterid` | numeric | 10 | english | primary | id of the service center |
| 2 | `branchnameen` | nvarchar | 150 | english |  | latin name of the service center |
| 3 | `branchnamear` | nvarchar | 150 | arabic |  | arabic name of the service center |
| 4 | `isheadoffice` | boolean | 10 |  |  | is this branch a head office ? |
| 5 | `locationen` | nvarchar | 100 | english |  | service center location in latin |
| 6 | `locationar` | nvarchar | 101 | arabic |  | service center location in arabic |
| 7 | `poboxnoen` | nvarchar | 50 | english |  | service center po box number in latin |
| 8 | `poboxnoar` | nvarchar | 51 | arabic |  | service center po box number in arabic |
| 9 | `emailcontact` | nvarchar | 25 | english |  | email contact |
| 10 | `telcontact` | nvarchar | 50 |  |  | telephone number |
| 11 | `faxcontact` | nvarchar | 20 |  |  | fax number |
| 12 | `workinghouren` | nvarchar | 50 | english |  | working hours |
| 13 | `workinghourar` | nvarchar | 50 | arabic |  | working hours |
| 14 | `geoaddlatitude` | nvarchar | 20 |  |  | latitude |
| 15 | `geoaddlongitude` | nvarchar | 20 |  |  | longitude |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
