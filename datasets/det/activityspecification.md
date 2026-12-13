# Activity specifications

<p dir="rtl" lang="ar">مواصفات النشاط</p>

Reference list of sub-activity classifications, with activity codes, English and Arabic names and status.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/558825834](https://data.dubai/en/l/558825834) |
| API address | `https://apis.data.dubai/open/det/det_activityspecification-open-api` (needs a key from the portal) |
| Dataset key | `det_activityspecification` |

**The publisher's description, first sentence:**

> Activity classification details (Sub-activity).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `activity` | nvarchar | 512 | english |  | activity. fk to activity |
| 2 | `activityspecificationcode` | nvarchar | 512 | english | primary | activity specification code |
| 3 | `englishname` | nvarchar | 512 | english |  | english name |
| 4 | `arabicname` | nvarchar | 512 | english |  | arabic name |
| 5 | `status` | int | 10 | english |  | status |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
