# Activity Dubai Unified Licence

<p dir="rtl" lang="ar">الأنشطة التجارية / رخصة دبي الموحدة</p>

Reference list of business activities linked to Dubai Unified Licences, with ISIC Revision 4 codes, names and descriptions in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/559738527](https://data.dubai/en/l/559738527) |
| API address | `https://apis.data.dubai/open/det/det_activity_dul-open-api` (needs a key from the portal) |
| Dataset key | `det_activity_dul` |

**The publisher's description, first sentence:**

> This dataset shares the activities linked to each company/Dubai Unified licence; activities mentioned in Arabic/English.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `isic4code` | nvarchar | 512 | english | primary | the isic4 code is used to enable operations under a freezone or det-issued license. for freezone licenses, this code should correspond to the equivalent det activity code. if the service provider has obtained their license from a freezone, the freezone isic4 code must be used accordingly. |
| 2 | `englishname` | nvarchar | 512 | english |  | english name of the activity under the issuing authority, aligned with isic4 classification |
| 3 | `arabicname` | nvarchar | 512 | english |  | arabic name of the activity under the issuing authority, aligned with isic4 classification |
| 4 | `englishdescription` | nvarchar | 2000 | english |  | a detailed english description of the activity according to isic4 standards. |
| 5 | `arabicdescription` | nvarchar | 2000 | english |  | a detailed arabic description  of the activity according to isic4 standards |
| 6 | `status` | int | 10 | english |  | id for activity status reference data (e.g., 1 = active, 2= inactive) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
