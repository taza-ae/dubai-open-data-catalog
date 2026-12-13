# Agricultural Events and Workshops

<p dir="rtl" lang="ar">الفعاليات والورش الزراعية</p>

List of agricultural events and workshops, with the beneficiary establishment, title, date, number of trainees, target group and remarks.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/459060](https://data.dubai/en/l/459060) |
| API address | `https://apis.data.dubai/open/dm/dm_agricultural_events_and_workshops-open-api` (needs a key from the portal) |
| Dataset key | `dm_agricultural_events_and_workshops` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-registration/dm_agricultural_events_and_workshops-open` (now opens the portal's home page) |
| First published | 2023-02-09 |

**The publisher's description, first sentence:**

> This dataset lists agricultural events and workshops delivered to various beneficiary establishments.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `beneficiary` | nvarchar | 100 | arabic |  | beneficiary establishment |
| 2 | `title` | nvarchar | 100 | mix |  | workshop title |
| 3 | `event_date` | date | 10 | english |  | date of the event |
| 4 | `no_trainees` | numeric | 3 | english |  | number of trainees |
| 5 | `target` | nvarchar | 100 | arabic |  | targetted groups |
| 6 | `remarks` | nvarchar | 100 | arabic |  | remarks |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
