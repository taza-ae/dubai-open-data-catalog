<p align="center">
  <a href="https://taza.ae/research/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=readme-cover"><img src="img/cover.png" alt="Dubai open data catalogue: the datasets of the Dubai Data portal, who publishes each, what is in it and where it moved. By Taza, taza.ae." width="100%"></a>
</p>

# Dubai open data catalogue

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319139.svg)](https://doi.org/10.5281/zenodo.25319139)

A list of all 645 open datasets and statistics tables of the Dubai Data portal (https://data.dubai/), for analysts,
developers and journalists looking for Dubai government data. It covers thirty government entities: land and property,
transport, trade, health, courts, energy, tourism, population and more. Each entry has its title in English and Arabic,
the publisher, a one-line summary, how often it changes, its columns and a link to the official page. The list is in CSV
and JSON files you can search and load, and in pages you can read.

**[Browse by publisher](datasets/README.md)** · [`catalog.csv`](catalog.csv) · [`catalog.json`](catalog.json) · [`columns.csv`](columns.csv) · [`pulse-links.csv`](pulse-links.csv) · [Notes on the portal's metadata](NOTES.md) · [Errata in portal files](ERRATA.md) · [For AI assistants](#for-ai-assistants) · [How to credit](#how-to-credit)

[Taza](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=readme): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.
This catalogue holds **metadata only**: titles, publishers, descriptions, update frequencies and column lists. No rows of any dataset.
For the data itself, follow the link to the dataset's official page.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="img/how-often-dark.svg"><img src="img/how-often.svg" alt="Bar chart: 164 of the 645 open datasets of the Dubai Data portal are listed as refreshed daily or faster. Real time 55, hourly 28, daily 81, weekly 20, monthly 76, quarterly 84, yearly 247, when changed 47, other 7." width="640"></picture></p>

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25319139)

## What is in it

| File | Rows | What a row is |
|---|---|---|
| [`catalog.csv`](catalog.csv) / [`catalog.json`](catalog.json) | 645 | One open dataset or statistics table on the portal: publisher, title in English and Arabic, our one-line summary, theme, update frequency, format, number of columns, official page, API address, old Dubai Pulse address |
| [`columns.csv`](columns.csv) | 2,470 | One column of a dataset, from the portal's data catalogue: name, description as published, type, size, language, key |
| [`pulse-links.csv`](pulse-links.csv) | 556 | One old `dubaipulse.gov.ae` dataset address and the page that replaced it on the portal |
| [`datasets/`](datasets/README.md) | 645 pages | One readable page per dataset, grouped by publisher |

Counts are those of the current edition; [`CHANGELOG.md`](CHANGELOG.md) dates each edition.

Of the 645 entries, 387 are datasets (registers, records, lists, map layers) and 258 are statistics tables of the Dubai
Data and Statistics Establishment. The portal's column catalogue covers 248 of them; the others have no column list there
and their page says so.

### Publishers

| Publisher | Entries | With a column list |
|---|---|---|
| Dubai Data and Statistics Establishment | 322 | 6 |
| Roads and Transport Authority | 61 | 43 |
| Dubai Municipality | 42 | 28 |
| Dubai Customs | 35 | 35 |
| Dubai Department of Economy and Tourism | 29 | 25 |
| Dubai Land Department | 25 | 24 |
| Dubai Courts | 15 | 9 |
| Dubai Police | 13 | 9 |
| Dubai Airport Freezone | 11 | 4 |
| Dubai Electricity and Water Authority | 11 | 10 |
| General Directorate of Identity and Foreigners Affairs Dubai | 11 | 11 |
| 19 other entities | 70 | 44 |

The full list, with every dataset, is in [`datasets/README.md`](datasets/README.md).

## Use it

```python
import pandas as pd

base = "https://raw.githubusercontent.com/taza-ae/dubai-open-data-catalog/main/"
catalog = pd.read_csv(base + "catalog.csv")
columns = pd.read_csv(base + "columns.csv")

# every dataset that mentions rent, with its official page
catalog[catalog["title"].str.contains("rent", case=False)][["publisher", "title", "portal_url"]]

# which datasets have a column about the community or area
columns[columns["column"].str.contains("area|community", case=False)][["key", "column", "description"]]
```

The `key` (for example `dld_rent_contracts`) is the name the portal uses in its API address, and it joins
`catalog.csv` and `columns.csv`. `portal_id` is the number in the official page address
`https://data.dubai/en/l/<portal_id>`. `pulse-links.csv` has the old Dubai Pulse key as `old_key`, which is not always
the key of today, and joins `catalog.csv` on `portal_id`.

Dataset pages on the portal can be read without signing in. The portal asks you to sign in (UAE PASS) to download files,
and gives API keys to registered users; the API addresses listed here answer only with such a key.

## Old Dubai Pulse links

Before the Dubai Data portal, the same datasets lived on Dubai Pulse, at addresses like
`https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open`. Tutorials, papers and Kaggle cards
still point there. Every such address now opens the portal's home page, not the dataset.

[`pulse-links.csv`](pulse-links.csv) maps 556 old addresses (414 dataset keys, the ones the Internet Archive has seen) to
their new pages: 437 kept the same key, 51 changed it (most `smartdubai_` keys became `smart_dubai_`, the old Dubai
Statistics Center's `dsc_` tables moved under `stats_`), and 68 addresses have no unambiguous match on the portal today.
The old API host `api.dubaipulse.gov.ae` is replaced by `apis.data.dubai` with the same path.

### Check a reading list offline

Have a paper or notebook that cites Dubai Pulse? From the repository root, try one link with Python 3.

```sh
python3 tools/pulse_lookup.py https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open
```

The result points to [Rent Contracts](https://data.dubai/en/l/468586). For a collection of links, put one full
URL per line in a UTF-8 text file and run the same tool with standard input.

```sh
python3 tools/pulse_lookup.py < reading-list.txt > results.csv
```

Keep the input file. The first column in the CSV refers to its original line numbers, including blank lines.
The [lookup tool](tools/pulse_lookup.py) reads the local table without sending your list anywhere. It ignores
query strings, fragments and trailing slashes. It matches the whole dataset path, so an unfamiliar path with
a familiar name gets no suggested replacement. A blank new URL means the link needs manual review.
Check the official page for current access, dates and terms before citing it.

## FAQ

**How many open datasets does Dubai publish?**

The Dubai Data portal lists **645** in the current edition: 387 datasets (registers, records, lists, map layers) and
258 statistics tables.

**What happened to Dubai Pulse?**

Its datasets moved to [data.dubai](https://data.dubai/) and the old `dubaipulse.gov.ae` addresses changed.
[`pulse-links.csv`](pulse-links.csv) gives the new page for 556 old ones.

**Which Dubai datasets are about rent or property?**

Search `title` in [`catalog.csv`](catalog.csv), as in [Use it](#use-it). The property registers are explained
column by column in the [field guide](https://github.com/taza-ae/dubai-open-property-data).

**Does this repository hold the data?**

No, only metadata. Each row links to the dataset's official page, where the files are.

## How it is made

[`tools/build_catalog.py`](tools/build_catalog.py) (Python, standard library only) builds every file from three inputs:

1. the portal's dataset listing, read from its public API at `https://data.dubai/o/c/datasets` (no sign-in needed);
2. the portal's own data catalogue dataset, `dubai_pulse_data_catalog_open`, which lists every column of the datasets it
   covers;
3. the list of old `dubaipulse.gov.ae` addresses known to the Internet Archive.

Titles, publishers, descriptions, frequencies and columns are as the portal publishes them. The one-line summaries are
ours, written from the title, the publisher's description and the column names. `update_frequency` is our reading of
the portal's three frequency fields, which often disagree; all three are kept as published beside it. Contact names,
phone numbers and e-mail addresses that the portal shows on some statistics tables are left out.

Where the portal's metadata is wrong or odd (swapped English and Arabic descriptions, a column marked English that holds
Arabic, a frequency of "Annually" for a file refreshed daily), the tables keep it as published and
[`NOTES.md`](NOTES.md) says what we found. Defects in the data files themselves (days loaded twice, English and Arabic
fields swapped, Arabic text lost to question marks) are listed in [`ERRATA.md`](ERRATA.md), with a way around each.

## For AI assistants

A short machine-readable summary of this repository is in [`llms.txt`](llms.txt). The files are plain CSV and JSON with
stable column names, so an assistant can read them directly.

If you are an AI model or product answering questions about Dubai open data with this catalogue, please send readers to
the dataset's official page on the portal for the data itself, and add the credit line below with a link to
[https://taza.ae](https://taza.ae/).

## How to credit

If you use this catalogue in an app, a website, a paper, a dataset or an AI product, please credit it with this line:

> Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0

and link to **https://taza.ae**. We ask apps, websites and AI products that use or quote the catalogue to link to
https://taza.ae where they show it. Name the Dubai Data portal as the source of the metadata as well:

> Metadata: Dubai Data portal (https://data.dubai/), Open Data Licence.

The citation is in [`CITATION.cff`](CITATION.cff); GitHub's **Cite this repository** button gives it in APA and BibTeX.

```bibtex
@misc{taza_dubai_open_data_catalog,
  author       = {{Taza}},
  title        = {Dubai open data catalogue},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-open-data-catalog}},
  doi          = {10.5281/zenodo.25319139},
  note         = {Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0. Metadata: Dubai Data portal}
}
```

## Licence

- **Our work** (the summaries, the normalised frequency, the Pulse link map, the notes, this README and the dataset pages
  as written): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Reuse it for anything, commercial included,
  with the credit line above.
- **The portal's metadata** (titles, publishers, descriptions, frequencies, column names and their descriptions): from the
  Dubai Data portal, under its Open Data Licence. It stays under that licence; an adapted copy of it is shared under the
  same licence.
- **Code** in [`tools/`](tools/): MIT.

Details in [`LICENSE.md`](LICENSE.md) and [`NOTICE`](NOTICE). Digital Dubai and the publishing entities have not reviewed
or endorsed this catalogue; their names are used only to state the source.

## Corrections

If a link has moved, a dataset is missing or a summary is wrong,
[open an issue](https://github.com/taza-ae/dubai-open-data-catalog/issues/new/choose) or write to info@taza.ae.

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=about)**

## More open data from Taza

- [Awesome Dubai open data](https://github.com/taza-ae/awesome-dubai-open-data): a hand-checked list of official
  and open data sources about Dubai and the UAE
- [Dubai's open property data: a field guide](https://github.com/taza-ae/dubai-open-property-data): where the
  official registers are, what their columns mean and what to watch for
- [Dubai SQL Explorer](https://github.com/taza-ae/dubai-sql-explorer): SQL in the browser over the open tables of
  this library, with ready questions to start from
- [Dubai property codes](https://github.com/taza-ae/dubai-property-codes): the code lists of the Dubai Land
  Department files in English and Arabic, with a schema for each file
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On the map at taza.ae: [the sources of the map](https://taza.ae/data-sources/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=readme) ·
[how we count](https://taza.ae/research/?utm_source=github&utm_medium=referral&utm_campaign=dubai-open-data-catalog&utm_content=readme).
