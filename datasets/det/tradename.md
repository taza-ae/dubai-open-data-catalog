# Trade Name

<p dir="rtl" lang="ar">الاسم التجاري</p>

Register of trade names attached to licences, in Arabic and English, with the issuing authority and its trade name number.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/559099824](https://data.dubai/en/l/559099824) |
| API address | `https://apis.data.dubai/open/det/det_tradename-open-api` (needs a key from the portal) |
| Dataset key | `det_tradename` |

**The publisher's description, first sentence:**

> License tradename information in Arabic/English.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `unifiedtradenamenumber` | int | 10 | english | primary | unified trade name number |
| 2 | `issueauthority` | int | 10 | english |  | issue authority |
| 3 | `issueauthoritytradenamenumber` | varchar2 | 512 | english |  | issue authority trade name number |
| 4 | `arabicname` | varchar2 | 512 | arabic |  | arabic name |
| 5 | `englishname` | varchar2 | 512 | english |  | english name |
| 6 | `status` | int | 10 | english |  | status |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
