# Higher Education Institutions Programs in Free Zones

<p dir="rtl" lang="ar">برامج التعليم العالي في المناطق الحرة</p>

Higher education programmes offered by institutions in Dubai free zones, with programme and specialisation names, degree level and accreditation by a professional body.

| | |
|---|---|
| Publisher | Knowledge and Human Development Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 23 |
| Official page | [https://data.dubai/en/l/464486](https://data.dubai/en/l/464486) |
| API address | `https://apis.data.dubai/open/khda/khda_hep_programs-open-api` (needs a key from the portal) |
| Dataset key | `khda_hep_programs` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/khda-schools/khda_hep_programs-open` (now opens the portal's home page) |
| First published | 2019-03-19 |

**The publisher's description, first sentence:**

> This dataset provides information on higher education programmes offered by institutions located in Dubai’s free zones, including programme and specialisation names (English/Arabic), degree level, language of instruction, duration, and fee details such as annual fees and total programme cost.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `accreditedbyprofessionalbody` | nvarchar | 250 | english |  | the name of the professional body accrediting this program in english |
| 2 | `degreeid` | numeric | 10 | english |  | the id of the degree. this field is for internal use |
| 3 | `degree_en` | nvarchar | 250 | english |  | the degree name in english |
| 4 | `degree_ar` | nvarchar | 250 | arabic |  | the degree name in arabic |
| 5 | `orderby_en` | numeric | 10 | english |  | this field is for internal use |
| 6 | `orderby_ar` | numeric | 10 | english |  | this field is for internal use |
| 7 | `specilizationid` | numeric | 10 | english |  | the id of the specilization. this field is for internal use |
| 8 | `specilization_en` | nvarchar | 250 | english |  | the specialization name in english |
| 9 | `specilization_ar` | nvarchar | 250 | english |  | the specialization name in english |
| 10 | `sp_orderby_en` | numeric | 10 | english |  | this field is for internal use |
| 11 | `sp_orderby_ar` | numeric | 10 | english |  | this field is for internal use |
| 12 | `educationcenterid` | numeric | 10 | english |  | the education center id. in this dataset it is the higher education institution id. |
| 13 | `fullprogramen` | nvarchar | 250 | english |  | the full program name in english |
| 14 | `fullprogramar` | nvarchar | 250 | arabic |  | the full program name in arabic |
| 15 | `anualfee` | decimal | 10,2 | english |  | the annual fees for the program in aed |
| 16 | `lengthofprogramnoofyears` | decimal | 10,2 | english |  | the length of the program in years |
| 17 | `languageofinstruction` | nvarchar | 250 | english |  | the language of instruction for this program |
| 18 | `programmetypeid` | numeric | 10 | english |  | this field is for internal use |
| 19 | `program_home` | nvarchar | 250 | english |  | the name of the program used in home campus in english |
| 20 | `noofinstallment` | numeric | 10 | english |  | the number of instalments for this program |
| 21 | `totalcostfullprogramme` | numeric | 10 | english |  | the total cost for the full program |
| 22 | `minfee` | numeric | 10 | english |  | field not in use. this field for internal use |
| 23 | `maxfee` | numeric | 10 | english |  | field not in use. this field for internal use |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
