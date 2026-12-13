# Real Estate Brokers

<p dir="rtl" lang="ar">الوسطاء العقاريون</p>

Registry of real estate brokers, with broker identifiers, Arabic and English names, gender, licence start and end dates, contact details and linked real estate entity.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 13 |
| Official page | [https://data.dubai/en/l/459413](https://data.dubai/en/l/459413) |
| API address | `https://apis.data.dubai/open/dld/dld_brokers-open-api` (needs a key from the portal) |
| Dataset key | `dld_brokers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_brokers-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides a registry of real estate brokers in Dubai, including broker identifiers, Arabic and English names, gender, licensing start and end dates, and contact details, with links to associated real estate entities.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `participant_id` | decimal | 10,0 | english |  | number generated through the system |
| 2 | `real_estate_broker_id` | decimal | 10,0 | english | primary | number generated through the system |
| 3 | `broker_number` | decimal | 10,0 | english |  | broker_number |
| 4 | `broker_name_ar` | nvarchar2 | 200 | arabic |  | broker_name_ar |
| 5 | `broker_name_en` | nvarchar2 | 200 | english |  | broker_name_en |
| 6 | `gender` | nvarchar2 | 50 | english |  | gender |
| 7 | `license_start_date` | date |  | english |  | license_start_date |
| 8 | `license_end_date` | date |  | english |  | license_end_date |
| 9 | `webpage` | nvarchar2 | 200 | english |  | webpage |
| 10 | `phone` | nvarchar2 | 100 | english |  | phone |
| 11 | `fax` | nvarchar2 | 30 | english |  | fax |
| 12 | `real_estate_id` | decimal | 10,0 | english | foreign | number generated through the system |
| 13 | `real_estate_number` | decimal | 38,0 | english |  | real_estate_number |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
