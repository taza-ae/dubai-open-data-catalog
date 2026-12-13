# Legal Consultancy Firms

<p dir="rtl" lang="ar">شركات ومكاتب الاستشارات القانونية</p>

List of registered legal consultancy firms licensed by the Government of Dubai Legal Affairs Department, with managing partner, licence number, dates, number of consultants, address and phone.

| | |
|---|---|
| Publisher | The Government of Dubai Legal Affairs Department |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 12 |
| Official page | [https://data.dubai/en/l/465412](https://data.dubai/en/l/465412) |
| API address | `https://apis.data.dubai/open/lad/lad_legal_consultancy_firms-open-api` (needs a key from the portal) |
| Dataset key | `lad_legal_consultancy_firms` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/lad-registration/lad_legal_consultancy_firms-open` (now opens the portal's home page) |
| First published | 2018-03-16 |

**The publisher's description, first sentence:**

> This dataset lists all currently registered legal consultancy firms licensed by the Government of Dubai Legal Affairs Department, including key licensing and contact details.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `firm_name` | nvarchar | 100 | mix |  | firm name as per the licence issued by the department |
| 2 | `name_of_managing_partner` | nvarchar | 100 | mix |  | name as per registered managing partner on the departments issued licence |
| 3 | `type` | nvarchar | 50 | mix |  | entity as per the licence of the relevent licensing authority in the emirate (including the freezones),  (sole establishment, or company established in the emirate) |
| 4 | `license_number` | nvarchar | 100 | english |  | unique identification number given to each legal consultancy firm |
| 5 | `issue_date` | datetime |  | mix |  | date in which the legal consultancy firm first accquired a licence from the department |
| 6 | `expiry_date` | datetime |  | mix |  | expiry date of the firm licence, term of licence is always one (1) calender year |
| 7 | `number_of_registered_legal_consultants` | int | 50 | english |  | number of consultants registered as practising legal consultants within that particular legal consultancy firm |
| 8 | `address` | nvarchar | 45 | mix |  | as per the address submitted by the legal consultancy firm to the department |
| 9 | `phone_number` | nvarchar | 15 | english |  | as per the telephone number submitted by the legal consultancy firm to the department |
| 10 | `licensing_authority` | nvarchar | 100 | mix |  | the organization that issues the commercial license |
| 11 | `authority_license_number` | nvarchar | 100 | english |  | the license number |
| 12 | `email_address` | nvarchar | 45 | english |  | email address submitted by the legal consultancy firm to the department |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
