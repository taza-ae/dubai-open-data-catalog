# Licence Members

<p dir="rtl" lang="ar">أعضاء التراخيص</p>

Register of licence members, linking legal entities to licences with status, dates added and cancelled, and member role.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/558987545](https://data.dubai/en/l/558987545) |
| API address | `https://apis.data.dubai/open/det/det_licencemembers-open-api` (needs a key from the portal) |
| Dataset key | `det_licencemembers` |

**The publisher's description, first sentence:**

> License members information with regards to legal entities, the adding date, or cancel date, and member role.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | int | 10 | english | primary | id |
| 2 | `legalentity` | int | 10 | english |  | legal entity. fk to legal entity |
| 3 | `licence` | int | 10 | english |  | licence . fk to license |
| 4 | `status` | int | 10 | english |  | status |
| 5 | `adddate` | nvarchar | 30 | english |  | add date |
| 6 | `canceldate` | nvarchar | 30 | english |  | cancel date |
| 7 | `memberrole` | int | 10 | english |  | member role |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
