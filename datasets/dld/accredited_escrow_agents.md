# Approved Escrow Account Agents

<p dir="rtl" lang="ar">الوكلاء المعتمدون لحسابات الضمان في المشاريع العقارية</p>

Register of accredited escrow agents for real estate projects, giving each agent's number, English and Arabic names, and phone number.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “On Demand”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/458853](https://data.dubai/en/l/458853) |
| API address | `https://apis.data.dubai/open/dld/dld_accredited_escrow_agents-open-api` (needs a key from the portal) |
| Dataset key | `dld_accredited_escrow_agents` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_accredited_escrow_agents-open` (now opens the portal's home page) |
| First published | 2020-06-08 |

**The publisher's description, first sentence:**

> This dataset, published by Dubai Land Department (DLD), provides a register of accredited escrow agents in Dubai, including each agent’s serial number, Arabic and English names, and contact phone number.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `escrow_agent_number` | numeric | 22 | english | primary | escrow agent (bank) serial number |
| 2 | `escrow_agent_name_ar` | nvarchar | 400 | english |  | escrow agent name in arabic |
| 3 | `escrow_agent_name_en` | nvarchar | 400 | english |  | escrow agent name in english |
| 4 | `phone` | nvarchar | 200 | english |  | escrow agent phone no |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
