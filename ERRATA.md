# Errata: known defects in portal files

[`NOTES.md`](NOTES.md) is about the portal's metadata: descriptions, frequencies and the column catalogue. This page is
about the data files themselves. It lists defects we found while reading them, so that others do not count them twice.

Each entry gives:
- the dataset and the file edition we read;
- the columns concerned and an example;
- a way to work around the defect.

The portal may fix a defect in a later file. If you find one fixed, or a new one,
[open an issue](https://github.com/taza-ae/dubai-open-data-catalog/issues/new/choose).

The counts are from the editions named. Files are open data from the Dubai Data portal; this page quotes only short
field values, never rows.

## Roads and Transport Authority

### Metro and tram trips by station: the "monthly" files hold days from mid-2024

**Datasets:**
- [`rta.metro_passengers_trips_by_station_monthly`](datasets/rta/metro_passengers_trips_by_station_monthly.md)
  ([portal](https://data.dubai/en/l/466393));
- [`rta.tram_passengers_trips_by_station_monthly`](datasets/rta/tram_passengers_trips_by_station_monthly.md)
  ([portal](https://data.dubai/en/l/470009)).

**Files read:** metro file of 28 September 2026, tram file of 22 November 2026.

**Columns:** `metro_station` or `tram_station`, `year`, `month`, `trips`, `load_timestamp`.

**What happens:**
- **One day per load.** Up to May 2024 each load (one `load_timestamp`) holds one month's trips per station. From the
  load of 12 June 2024 on, each load holds a single day.
  - A day is labelled only with `year` and `month`. The file has no day column.
  - A month therefore appears in about 30 loads. For example, metro January 2025 has 30 loads and May 2025 has 30.
  - A sum over `year` and `month` adds days. It counts each day as often as it was loaded.
- **Repeated loads.** Some days were loaded more than once with identical figures: 5 repeats in the metro file and 10
  in the tram file.
- **Repeated rows inside one load.** In the metro load of 26 March 2026 (labelled February 2026), each station appears
  22 times with the same figure.
- **Partial loads.** Some loads are far smaller than a normal day for the same month. They look like loads that stopped
  part-way.
- **Missing months.** The metro file has no rows for September, October and November 2023.

**Work around:**
1. Group by `load_timestamp`.
2. Keep one row per station within a load.
3. Drop loads whose station-by-station figures repeat an earlier load of the same month.
4. Compare each load's total with the median day of its month, and treat a load far below it as partial.
5. Report how many days each month stands on before you scale up to a monthly figure.

For yearly network totals, quote the Authority's own published ridership rather than a sum of these files.

## Dubai Land Department

### `transactions`: usage in English and Arabic swapped on some rows

**Dataset:** [`dld.transactions`](datasets/dld/transactions.md) ([portal](https://data.dubai/en/l/470061)).

**File read:** edition of 23 November 2026, 1,822,518 rows.

**Columns:** `property_usage_en`, `property_usage_ar`.

**What happens:** on 6,360 rows `property_usage_en` is `أخرى` and `property_usage_ar` is `Other`. The two fields are
swapped. It happens in every year from 2019 to 2026.

**Work around:** before grouping by usage, treat `أخرى` in `property_usage_en` as `Other`. Or test each field for Arabic
script and swap the pair.

### `transactions`: Arabic names lost to question marks

**Dataset:** `dld.transactions`, same file.

**Columns:** `project_name_ar` (888 rows), `building_name_ar` (324 rows).

**What happens:** the value is a run of `?` characters, such as `??????`. The Arabic text was lost when the file was
encoded. The `_en` field on the same row is usually filled.

**Work around:** treat a value made only of `?` as empty, and fall back to the `_en` field.

### `transactions`, `land_registry`, `rent_contracts`: English text in `_ar` fields and Arabic in `_en`

**Datasets:**
- [`dld.transactions`](datasets/dld/transactions.md);
- [`dld.land_registry`](datasets/dld/land_registry.md) ([portal](https://data.dubai/en/l/465348));
- [`dld.rent_contracts`](datasets/dld/rent_contracts.md).

**Files read:** editions of 23 November 2026.

**What happens:**
- **`land_registry`:** `land_type_ar` holds the English value on 6,971 of 246,526 filled rows (2.8%). Examples are
  `Open Space`, `Utility`, `Public Facility` and `Facilities`. On those rows `land_type_en` holds the same English value.
- **`land_registry`:** `property_sub_type_en` holds Arabic text on a few dozen rows. Examples are a heritage-buildings
  category and `مجلس`.
- **`rent_contracts`:** `ejari_property_sub_type_ar` reads `Hotel`, in English, on some rows.
- **Building and project names:** in `transactions`, `building_name_ar` repeats the English name on about 5% of filled
  rows, and `project_name_ar` on fewer. This is not an error to correct, but it means `_ar` is not always Arabic.

**Work around:**
- Do not assume the suffix tells the script.
- For category fields (land type, usage, sub-type), join on the matching `_id` column where the file has one and take
  a single label for each id (for example from the rows where both languages look right).
- Otherwise test for Arabic script and fall back to the other language.

## Column descriptions in the catalogue

Where the portal's column catalogue names the wrong language for a column, the column is listed in
[`NOTES.md`](NOTES.md#column-descriptions-that-name-the-wrong-language). For example, `rent_contracts.area_name_ar` is
described as the community name in English. In the files we read, `area_name_ar` does hold Arabic and `area_name_en`
holds English. The defect is in the description, not the data.
