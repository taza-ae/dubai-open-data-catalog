# Dubai Immigration Entry and Exit Ports

<p dir="rtl" lang="ar">المنافذ الجمركية المعتمدة لدخول وخروج المسافرين في إمارة دبي</p>

Reference list of immigration entry and exit ports in Dubai, with a port ID and Arabic and English descriptions.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Others”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/463092](https://data.dubai/en/l/463092) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_dubai_ports-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_dubai_ports` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-location/gdrfa_dubai_ports-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides a reference list of Dubai immigration entry and exit ports, including each port’s General Directorate of Identity and Foreigners Affairs Dubai-specific PortID, and its Arabic and English descriptions.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `portid` | number | 9 |  | primary | id of the port (gdrfa specific) |
| 2 | `portdescen` | nvarchar | 150 | english |  | latin description |
| 3 | `portdescar` | nvarchar | 150 | arabic |  | arabic description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
