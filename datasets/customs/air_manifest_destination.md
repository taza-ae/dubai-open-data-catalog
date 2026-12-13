# Air Manifest Destination

<p dir="rtl" lang="ar">وجهة بيان الحمولة/ الشحن الجوي</p>

Air cargo manifest records of the destination airport where consignments are unloaded, with airport code, manifest header link, activity flag and nil-cargo indicator.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/459098](https://data.dubai/en/l/459098) |
| API address | `https://apis.data.dubai/open/customs/customs_air_manifest_destination-open-api` (needs a key from the portal) |
| Dataset key | `customs_air_manifest_destination` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_air_manifest_destination-open` (now opens the portal's home page) |
| First published | 2019-09-22 |

**The publisher's description, first sentence:**

> This dataset provides destination (unloading) airport details for air cargo consignments captured in Dubai Customs air manifest records, including airport codes, manifest header references, activity status, and a NIL cargo (i.e no cargo) indicator.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `airmanifestdestinationid` | number | 22 | english | primary | air manifest destination id |
| 2 | `airmanifestheaderid` | number | 22 | english |  | air manifest header id |
| 3 | `unloadingairportcode` | number | 22 | english |  | unloading airport code |
| 4 | `nilcargoindicator` | nstring | 3 | english |  | nil cargo indicator. value 'nil' indicates that no cargo exists for this destination. null or blank value indicates cargo exists |
| 5 | `isactive` | number | 22 | english |  | is active |
| 6 | `createddate` | datetime | 29 | english |  | created date |
| 7 | `modifieddate` | datetime | 29 | english |  | modified date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
