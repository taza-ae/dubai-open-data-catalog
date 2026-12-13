# Statistics on Incidents Handled in Response to Challenged Persons

<p dir="rtl" lang="ar">إحصاءات الاستجابة لحوادث الأشخاص ذوي الإعاقات</p>

Yearly counts of Dubai Police incidents handled for challenged persons, by type of impairment or condition.

| | |
|---|---|
| Publisher | Dubai Police |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/460465](https://data.dubai/en/l/460465) |
| API address | `https://apis.data.dubai/open/dp/dp_challenged_persons_incidents-open-api` (needs a key from the portal) |
| Dataset key | `dp_challenged_persons_incidents` |
| First published | 2023-01-05 |

**The publisher's description, first sentence:**

> This dataset provides annual statistics on incidents handled by Dubai Police in response to challenged persons, broken down by impairment/condition description and the number of incidents served.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `incident_year` | numeric | 4 | english | primary | the year in which the incidents reported |
| 2 | `difficulty_desc` | varchar | 100 | arabic | primary | the description (text) of the impairement |
| 3 | `incident_count` | numeric | 5 | english |  | the number of challenged people incidents served |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
