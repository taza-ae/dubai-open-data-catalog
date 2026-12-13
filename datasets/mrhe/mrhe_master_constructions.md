# Master Constructions

<p dir="rtl" lang="ar">أعمال الإنشاءات الرئيسية لمؤسسة محمد بن راشد للإسكان</p>

Records of housing construction loan contracts, with contract and loan amounts, contractor identifier, project status, service type, percentage completed and contract start and end dates.

| | |
|---|---|
| Publisher | Mohammed Bin Rashid Housing Establishment |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/466477](https://data.dubai/en/l/466477) |
| API address | `https://apis.data.dubai/open/mrhe/mrhe_mrhe_master_constructions-open-api` (needs a key from the portal) |
| Dataset key | `mrhe_mrhe_master_constructions` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/mrhe-projects/mrhe_mrhe_master_constructions-open` (now opens the portal's home page) |
| First published | 2020-10-01 |

**The publisher's description, first sentence:**

> This dataset provides records of construction loan contracts and related payments, including contract and loan amounts, contractor identifiers, project status, service type, completion percentage, and contract start/end dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `src` | varchar2 | 3 | english |  | src |
| 2 | `service_type_ar` | nvarchar | 200 | arabic |  | service_type_ar |
| 3 | `service_type` | nvarchar | 4000 | english |  | service_type |
| 4 | `project_status` | nvarchar | 200 | arabic |  | project_status |
| 5 | `per_completed` | numeric | 30,0 | arabic |  | per_completed |
| 6 | `loan_amount` | numeric | 30,0 | english |  | loan_amount |
| 7 | `contractor_id` | nvarchar | 30 | english |  | contractor_id |
| 8 | `contract_amount` | numeric | 12,0 | english |  | contract_amount |
| 9 | `contr_start_dt` | datetime |  | english |  | contr_start_dt |
| 10 | `contr_id` | numeric | 30,0 | english | primary | contr_id |
| 11 | `contr_end_dt` | datetime |  | english |  | contr_end_dt |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
