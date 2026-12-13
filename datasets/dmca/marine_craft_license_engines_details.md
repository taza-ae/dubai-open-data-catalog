# Engines Details of Marine Crafts Licenses

<p dir="rtl" lang="ar">تفاصيل محركات رخص الوسائط البحرية</p>

Engine details linked to marine craft licences, with serial number, model, type, power, strokes, cylinders and manufacturer.

| | |
|---|---|
| Publisher | Dubai Maritime City Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | xml |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/465684](https://data.dubai/en/l/465684) |
| API address | `https://apis.data.dubai/open/dmca/dmca_marine_craft_license_engines_details-open-api` (needs a key from the portal) |
| Dataset key | `dmca_marine_craft_license_engines_details` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dmca-licenses/dmca_marine_craft_license_engines_details-open` (now opens the portal's home page) |
| First published | 2018-12-13 |

**The publisher's description, first sentence:**

> This dataset provides engine details linked to marine craft licenses in Dubai, including manufacturer information, manufacture date, engine type/model, serial number, and technical specifications such as power, cylinders, and strokes.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `engineserialnumber` | nstring | 50 | english | primary | engine serial number |
| 2 | `enginemodel` | nstring | 160 | english |  | engine model |
| 3 | `enginepowerunit` | nstring | 20 | english |  | engine power unit |
| 4 | `enginepower` | nstring | 10 | english |  | engine power |
| 5 | `enginetype` | nstring | 120 | english |  | engine type |
| 6 | `numberofstrokes` | nstring | 10 | english |  | number of strokes |
| 7 | `numberofcylinders` | nstring | 10 | english |  | number of cylinders |
| 8 | `enginemanufacturer` | nstring | 160 | english |  | engine manufacturer |
| 9 | `manufacturername` | nstring | 160 | english |  | manufacturer name |
| 10 | `manufactuedate` | nstring |  | english |  | manufacturer date |
| 11 | `marinecraftlicenseid` | nstring | 30 | english |  | marine craft license id |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
