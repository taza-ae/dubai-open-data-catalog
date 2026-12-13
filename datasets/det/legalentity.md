# Legal Entity

<p dir="rtl" lang="ar">الكيانات القانونية</p>

Lookup of internal legal entity identifiers, linking each identifier to a person or a company.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/558950747](https://data.dubai/en/l/558950747) |
| API address | `https://apis.data.dubai/open/det/det_legalentity-open-api` (needs a key from the portal) |
| Dataset key | `det_legalentity` |

**The publisher's description, first sentence:**

> Internal identifier of a person or a company.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | int | 10 | english | primary | autoincrement integer |
| 2 | `person` | int | 10 | english |  | fk to person |
| 3 | `company` | int | 10 | english |  | fk to company |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
