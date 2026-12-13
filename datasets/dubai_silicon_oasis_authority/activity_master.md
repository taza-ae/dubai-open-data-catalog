# Business Activities Master

<p dir="rtl" lang="ar">السجل الرئيسي للأنشطة الاقتصادية المعتمدة</p>

Master list of business activities used by two licensing authorities, with each activity's English and Arabic name and the licence type it falls under.

| | |
|---|---|
| Publisher | Dubai Silicon Oasis |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | XML |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/458895](https://data.dubai/en/l/458895) |
| API address | `https://apis.data.dubai/open/dubai_silicon_oasis_authority/dubai_silicon_oasis_authority_activity_master-open-api` (needs a key from the portal) |
| Dataset key | `dubai_silicon_oasis_authority_activity_master` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dsoa-records/dubai_silicon_oasis_authority_activity_master-open` (now opens the portal's home page) |
| First published | 2018-11-07 |

**The publisher's description, first sentence:**

> This dataset provides a master list of business activities as defined by Dubai’s Department of Economy and Tourism (DET) and Dubai Silicon Oasis (DSO), including the activity name in English and Arabic and the associated license type such as service, …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `activity_name` | nstring | 450 | english | primary | the name of the activity |
| 2 | `arabic_name` | nstring | 155 | arabic | primary | the arabic name of the activity |
| 3 | `license_type` | nstring | 20 | english |  | type of license eg:- service, trade, industrial |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
