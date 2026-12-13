# Registered Suppliers on M-Supplier Portal

<p dir="rtl" lang="ar">الموردون المسجلون في بوابة التوريد الإلكتروني</p>

Register of suppliers signed up to a free zone supplier portal, with company name, status, licence number and expiry, contact details, country and tax certificate number.

| | |
|---|---|
| Publisher | Dubai Airport Freezone |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “Quarterly”) |
| Format stated | csv |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/468560](https://data.dubai/en/l/468560) |
| API address | `https://apis.data.dubai/open/dafz/dafz_registered_suppliers-open-api` (needs a key from the portal) |
| Dataset key | `dafz_registered_suppliers` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dafza-contractors/dafz_registered_suppliers-open` (now opens the portal's home page) |
| First published | 2020-02-11 |

**The publisher's description, first sentence:**

> This dataset provides details of suppliers registered on Dubai Airport Freezone’s M Supplier Portal, including company name, registration status, license number, expiry date, contact information, and value added tax (VAT) certificate number.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `no` | nvarchar | 50 | english | primary | serial number |
| 2 | `company_name` | nvarchar | 255 | english | primary | company name |
| 3 | `status` | nvarchar | 100 | english | primary | suppliers registration status on msupplier portal |
| 4 | `license_no` | nvarchar | 50 | english | primary | license number as per ded |
| 5 | `expiry_date` | date | 29 | english |  | date expiry |
| 6 | `address` | nvarchar | 255 | english |  | location of the company |
| 7 | `country` | nvarchar | 100 | english |  | location of the company |
| 8 | `email` | nvarchar | 255 | english | primary | email id |
| 9 | `phone_no` | nvarchar | 100 | english | primary | phone number |
| 10 | `vat_certificate` | nvarchar | 100 | english | primary | vat number |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
