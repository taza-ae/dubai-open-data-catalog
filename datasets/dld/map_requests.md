# Property Map Requests

<p dir="rtl" lang="ar">طلبات خرائط الملكيات العقارية</p>

Records of requests for property maps handled by the Dubai Land Department planning section, with request date, application, source, procedure, property type and number of site plans issued.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 15 |
| Official page | [https://data.dubai/en/l/465652](https://data.dubai/en/l/465652) |
| API address | `https://apis.data.dubai/open/dld/dld_map_requests-open-api` (needs a key from the portal) |
| Dataset key | `dld_map_requests` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-land/dld_map_requests-open` (now opens the portal's home page) |
| First published | 2020-05-05 |

**The publisher's description, first sentence:**

> This dataset provides records of requests for issuing property maps approved by Dubai Land Department, the Planning Section, including the number of site plans issued, property type, procedure, request source, application channel, and request date/ID.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `request_id` | nvarchar | 200 | english | primary | the request id |
| 2 | `request_date` | date | 29 | english |  | the date in which the request was sent |
| 3 | `application_id` | numeric | 10 | english |  | id of the application throught which the request was entered. |
| 4 | `application_name_ar` | nvarchar | 200 | arabic |  | arabic name f the application throught which the request was entered. |
| 5 | `application_name_en` | nvarchar | 200 | english |  | english name f the application throught which the request was entered. |
| 6 | `request_source_id` | numeric | 10 | english |  | the source id of sending the map issuance request |
| 7 | `request_source_ar` | nvarchar | 200 | english |  | the source name of sending the map issuance request in arabic |
| 8 | `request_source_en` | nvarchar | 200 | english |  | the source name of sending the map issuance request in english |
| 9 | `procedure_id` | numeric | 10 | english |  | the procedure id through which the map was issued |
| 10 | `procedure_name_ar` | nvarchar | 200 | arabic |  | the procedure name through which the map was issued in arabic |
| 11 | `procedure_name_en` | nvarchar | 200 | english |  | the procedure name through which the map was issued in english |
| 12 | `property_type_id` | numeric | 10 | english |  | the type id of the property for which the map was issued in arabic |
| 13 | `property_type_ar` | nvarchar | 200 | arabic |  | the type of the property for which the map was issued in arabic |
| 14 | `property_type_en` | nvarchar | 200 | english |  | the type of the property for which the map was issued in english |
| 15 | `no_of_siteplans` | numeric | 10 | english |  | no. of maps issued |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
