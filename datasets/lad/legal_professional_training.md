# Legal Professional Training

<p dir="rtl" lang="ar">التدريب المهني القانوني</p>

Records of continuing professional training courses attended by legal consultants, with course name, provider, schedule, status, location and the attendee's registration number.

| | |
|---|---|
| Publisher | The Government of Dubai Legal Affairs Department |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/465450](https://data.dubai/en/l/465450) |
| API address | `https://apis.data.dubai/open/lad/lad_legal_professional_training-open-api` (needs a key from the portal) |
| Dataset key | `lad_legal_professional_training` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/lad-records/lad_legal_professional_training-open` (now opens the portal's home page) |
| First published | 2019-06-10 |

**The publisher's description, first sentence:**

> This dataset provides records of continuous professional development and training courses attended by legal consultants in the Emirate of Dubai, including course name, provider, schedule, status, location, and lawyer registration details.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `course_name` | nvarchar | 256 | mix |  | name of the course |
| 2 | `provider_name` | nvarchar | 256 | mix |  | name of the provider who providing the course |
| 3 | `course_schedule` | varchar | 500 | english |  | date that the course is scheduled for |
| 4 | `course_status` | varchar | 250 | english |  | status of the course |
| 5 | `location` | nvarchar | 256 | mix |  | the location of where the course is delivered |
| 6 | `lawyer` | nvarchar | 256 | mix |  | lawyer who is attending the course |
| 7 | `lawyer_registration_number` | varchar | 256 | english |  | unique identification number given to each lawyer |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
