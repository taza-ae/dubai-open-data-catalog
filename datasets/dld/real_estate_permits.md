# Real Estate Permits

<p dir="rtl" lang="ar">التصاريح العقارية</p>

Records of real estate permits issued in Dubai, with permit number, service category, status, validity dates, location and exhibition names where applicable.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 20 |
| Official page | [https://data.dubai/en/l/468050](https://data.dubai/en/l/468050) |
| API address | `https://apis.data.dubai/open/dld/dld_real_estate_permits-open-api` (needs a key from the portal) |
| Dataset key | `dld_real_estate_permits` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-licenses/dld_real_estate_permits-open` (now opens the portal's home page) |
| First published | 2018-03-20 |

**The publisher's description, first sentence:**

> This dataset provides records of real estate permit issuances in Dubai, including participant company names and license numbers, permit numbers, service categories, main and sub, permit status, and validity dates and locations, where applicable.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `permits_id` | number | 10 | english | primary | permit id (primary key) |
| 2 | `permit_number` | varchar2 | 200 | english |  | permin number( shown to the client) |
| 3 | `start_date` | date | 10 | english |  | date on which the permit begins |
| 4 | `end_date` | date | 10 | english |  | date on which the permit ends |
| 5 | `location` | varchar2 | 400 | english |  | the location on which the permit will take place |
| 6 | `exhibition_name_ar` | varchar2 | 2000 | arabic |  | the exhibition on which the permit will take place (if applicable) in arabic |
| 7 | `exhibition_name_en` | varchar2 | 1000 | english |  | the exhibition in which the permit will take place (if applicable) in english |
| 8 | `parent_parmits_id` | number | 10 | english |  | if the permit is based on previous permit, this field represents the first permit number |
| 9 | `permit_status_id` | number | 10 | english |  | the status code of the permit (pending , completed , .. etc) |
| 10 | `permit_status_ar` | nvarchar2 | 1000 | arabic |  | the status of the permit in arabic |
| 11 | `permit_status_en` | varchar2 | 1000 | english |  | the status of the permit in english |
| 12 | `parent_service_id` | number | 10 | english |  | the main category id of the permit (classified advertisment , real estate seminar .. etc) |
| 13 | `main_service_ar` | nvarchar2 | 500 | arabic |  | the main category of the permit in arabic |
| 14 | `main_service_en` | varchar2 | 500 | english |  | the main category of the permit in english |
| 15 | `service_id` | number | 10 | english |  | the sub category id of the permit (inside dubai , outside dubai … etc ) |
| 16 | `service_ar` | nvarchar2 | 500 | arabic |  | the sub category of the permit in arabic |
| 17 | `service_en` | varchar2 | 500 | english |  | the sub category of the permit in english |
| 18 | `license_number` | varchar2 | 50 | english |  | license number of the company for which the permit was issued |
| 19 | `participant_name_ar` | nvarchar2 | 2000 | arabic |  | company for which the permit was issued (arabic name) |
| 20 | `paricipant_name_en` | varchar2 | 2000 | english |  | company for which the permit was issued (english name) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
