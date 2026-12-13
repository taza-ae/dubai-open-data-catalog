# Request to Issue a Permit to Publish Islamic Materials

<p dir="rtl" lang="ar">طلب إصدار تصاريح نشر المواد الإسلامية</p>

Requests for permits to publish Islamic materials, with request type, service type, publication title and publisher or distributor.

| | |
|---|---|
| Publisher | Islamic Affairs and Charitable Activities Department |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “On Demand”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/468668](https://data.dubai/en/l/468668) |
| API address | `https://apis.data.dubai/open/iacad/iacad_request_to_issue_permit_publish_islamic_material-open-api` (needs a key from the portal) |
| Dataset key | `iacad_request_to_issue_permit_publish_islamic_material` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/iacad-general/iacad_request_to_issue_permit_publish_islamic_material-open` (now opens the portal's home page) |
| First published | 2024-08-07 |

**The publisher's description, first sentence:**

> This dataset provides records of requests to issue permits for publishing Islamic materials in Dubai, including the request type, service type, publication title, and the publisher or distributor.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `requesttype` | nvarchar | 256 | arabic |  | type of request |
| 2 | `printtitle` | nvarchar | 256 | arabic |  | print title |
| 3 | `publisherdistributor` | nvarchar | 256 | arabic |  | publisher or distributor |
| 4 | `servicetype` | nvarchar | 256 | arabic |  | service type |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
