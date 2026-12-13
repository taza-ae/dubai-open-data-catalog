# Services Provided by the Services Centres of GDRFA Dubai

<p dir="rtl" lang="ar">الخدمات التي تقدمها مراكز الخدمة التابعة للإدارة العامة للهوية وشؤون الأجانب دبي</p>

List of services offered at each identity and foreigners affairs service centre, with service names in Arabic and English and whether each is currently available.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Others”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/469092](https://data.dubai/en/l/469092) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_service_centre_services-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_service_centre_services` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-location/gdrfa_service_centre_services-open` (now opens the portal's home page) |
| First published | 2018-03-06 |

**The publisher's description, first sentence:**

> This dataset lists the services provided by the services centres of General Directorate of Identity and Foreigners Affairs Dubai (GDRFA Dubai), including the service centre ID, service ID, service names in Arabic and English, and whether each service is currently …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `servicecenterid` | numeric | 10 | english | primary, foreign | id of the service center |
| 2 | `serviceid` | numeric | 10 | english | primary | id of the service |
| 3 | `servicenameen` | nvarchar | 200 | english |  | service name |
| 4 | `servicenamear` | nvarchar | 200 | arabic |  | service name |
| 5 | `isavailable` | boolean | 10 |  |  | is service currently available |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
