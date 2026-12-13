# Volunteers Activities and Events

<p dir="rtl" lang="ar">أنشطة وفعاليات المتطوعين</p>

List of volunteering activities and events, with titles in Arabic and English, organiser names, dates, locations, categories, event type and map coordinates.

| | |
|---|---|
| Publisher | Community Development Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Every Sunday at 12:00 am for the previous week”) |
| Format stated | txt |
| Columns | 15 |
| Official page | [https://data.dubai/en/l/470920](https://data.dubai/en/l/470920) |
| API address | `https://apis.data.dubai/open/cda/cda_volunteers_activities_and_events-open-api` (needs a key from the portal) |
| Dataset key | `cda_volunteers_activities_and_events` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/cda-events/cda_volunteers_activities_and_events-open` (now opens the portal's home page) |
| First published | 2020-04-25 |

**The publisher's description, first sentence:**

> This dataset lists volunteering activities and events in Dubai, including event titles in Arabic and English, organizer names, dates, locations, categories, event type, and map coordinates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `eventenglishtitle` | nvarchar | 200 | english |  | eventenglishtitle |
| 2 | `eventarabictitle` | nvarchar | 200 | arabic |  | event arabic title |
| 3 | `eventarabicorganizername` | nvarchar | 200 | arabic |  | event arabic organizer name |
| 4 | `eventenglishorganizername` | nvarchar | 200 | english |  | event english organizer name |
| 5 | `eventstartingdate` | date | 50 | mix |  | event starting date |
| 6 | `eventendingdate` | date | 50 | mix |  | event ending date |
| 7 | `introductiondate` | date | 50 | mix |  | introduction date |
| 8 | `locationinarabic` | nvarchar | 200 | arabic |  | locationin arabic |
| 9 | `locationinenglish` | nvarchar | 100 | english |  | locationin english |
| 10 | `eventlogo` | nvarchar | 2000 | mix |  | event logo |
| 11 | `eventcategory` | nvarchar | 30 | mix |  | event category |
| 12 | `maplocationlongitude` | nvarchar | 50 | mix |  | map location longitude |
| 13 | `maplocationlatitude` | nvarchar | 50 | mix |  | map location latitude |
| 14 | `createddate` | date | 50 | mix |  | created date |
| 15 | `typeofevent` | nvarchar | 30 | mix |  | type of event |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
