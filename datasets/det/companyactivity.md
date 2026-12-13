# Company Activity

<p dir="rtl" lang="ar">أنشطة الشركة</p>

Register of activities attached to companies, with start and cancellation dates, status, activity specification and issuing authority.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/875513542](https://data.dubai/en/l/875513542) |
| API address | `https://apis.data.dubai/open/det/det_companyactivity-open-api` (needs a key from the portal) |
| Dataset key | `det_companyactivity` |

**The publisher's description, first sentence:**

> Activities of the company including start and cancelation date, if available and its status including active, inactive, or cancelled.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | int | 10 | english | primary | autoincrement integer |
| 2 | `company` | int | 10 | english |  | fk to  company table |
| 3 | `activity` | nvarchar | 512 | english |  | fk to activity |
| 4 | `adddate` | nvarchar | 30 | english |  | datetime |
| 5 | `canceldate` | nvarchar | 30 | english |  | datetime |
| 6 | `status` | int | 10 | english |  | lov |
| 7 | `activityspecification` | nvarchar | 512 | english |  | fk to activity specification |
| 8 | `issueauthority` | int | 10 | english |  | fk to issueauthority |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
