# Licensed Advocacy Firms

<p dir="rtl" lang="ar">مكاتب المحاماة المرخصة</p>

Register of licensed advocacy firms, with managing partners, licence numbers, issuing authority, issue and expiry dates, contact details and the number of advocates registered.

| | |
|---|---|
| Publisher | The Government of Dubai Legal Affairs Department |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 13 |
| Official page | [https://data.dubai/en/l/458903](https://data.dubai/en/l/458903) |
| API address | `https://apis.data.dubai/open/lad/lad_advocacy_firms-open-api` (needs a key from the portal) |
| Dataset key | `lad_advocacy_firms` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/lad-registration/lad_advocacy_firms-open` (now opens the portal's home page) |
| First published | 2018-03-18 |

**The publisher's description, first sentence:**

> This dataset provides a register of currently licensed advocacy firms in Dubai, including firm name, managing partner(s), licence identifiers, licensing authority, issue and expiry dates, contact details, address, and counts of registered advocates and legal consultants.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `firm_name` | nvarchar | 100 | mix |  | firm name as per the licence issued by the department |
| 2 | `managing_partner_names` | nvarchar | 100 | mix |  | name as per registered managing partner on the departments issued licence |
| 3 | `type` | nvarchar |  | mix |  | entity as per the licence of the relevent licensing authority in the emirate. (sole establishment, or company established in the emirate) |
| 4 | `licensing_authority` | nvarchar |  | mix |  | the organization that issued the commercial license |
| 5 | `authority_license_number` | nvarchar | 45 | english |  | the license number |
| 6 | `license_number` | nvarchar | 100 | english |  | unique identification number given to each advocacy firm |
| 7 | `issue_date` | datetime |  | mix |  | date of the initial approval of the firm first accquired a licence from the department |
| 8 | `expiry_date` | datetime |  | mix |  | the end of the annual licence period as per term of licensing |
| 9 | `address` | nvarchar | 45 | mix |  | the address submitted by the advocacy firm to the department |
| 10 | `email_address` | nvarchar | 100 | english |  | the offical email address submitted by the advocacy firm |
| 11 | `phone_number` | nvarchar | 15 | mix |  | the landline telephone number submitted by the advocacy firm to the department |
| 12 | `number_of_registered_advocates` | int |  | mix |  | the qunatity of the advocates whom are ptactiscing through the advocacy firm |
| 13 | `number_of_registered_legal_consultants` | int |  | mix |  | the qunatity of the legal consultants whom are ptactiscing through the advocacy firm |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
