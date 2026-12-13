#!/usr/bin/env python3
"""Build the Dubai open data catalogue from three inputs.

  1. The portal's dataset listing: JSON pages of https://data.dubai/o/c/datasets
     (public, no sign-in), saved as listing/p*.json.
  2. The portal's own catalogue dataset `dubai_pulse_data_catalog_open` (one row per
     column of every dataset), saved as catalog/*.csv.gz.
  3. A list of old dubaipulse.gov.ae addresses, one per line (we took them from the
     Internet Archive's CDX index), saved as pulse/urls.txt.

  python3 tools/build_catalog.py --src <folder with listing/, catalog/, pulse/> --summaries summaries.json --out .

Writes catalog.csv, catalog.json, columns.csv, pulse-links.csv, datasets/**.md and
datasets/README.md. Only metadata is written: no data rows of any dataset.
Standard library only. MIT licence (see LICENSE.md).
"""
import argparse, csv, glob, gzip, html, json, os, re, collections

PORTAL = 'https://data.dubai/en/l/'
GUIDE = 'https://github.com/taza-ae/dubai-open-property-data'
REPO = 'https://github.com/taza-ae/dubai-open-data-catalog'
CREDIT = 'Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0'

# Short codes used on the portal's API addresses -> folder names stay as they are.
# Publisher names come from the listing; this table only fills the few rows where the
# listing leaves the issuing entity empty.
FALLBACK_PUBLISHER = {
    'stats': 'Dubai Data and Statistics Establishment', 'rta': 'Roads and Transport Authority',
    'dm': 'Dubai Municipality',
}

# catalogue names whose dataset moved to a different key on the portal, checked by hand
MANUAL = {
}

FREQ = [  # (pattern on the published wording, normalised value)
    (r'real ?time|live', 'real time'), (r'hour', 'hourly'), (r'dai|day', 'daily'),
    (r'week', 'weekly'), (r'month', 'monthly'), (r'quarter', 'quarterly'),
    (r'semi.?annual|half', 'half-yearly'), (r'annual|year', 'yearly'),
    (r'demand|transaction|change|update|request|static|opened|closed', 'when changed'),
]


def norm_freq(raw):
    s = (raw or '').strip().lower()
    if not s:
        return ''
    for pat, val in FREQ:
        if re.search(pat, s):
            return val
    return 'other'


def pick_freq(*raws):
    vals = [norm_freq(r) for r in raws if r]
    good = [v for v in vals if v != 'other']
    return good[0] if good else (vals[0] if vals else '')


def text(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    return re.sub(r'\s+', ' ', s).strip()


def excerpt(s, words=40):
    s = text(s)
    m = re.match(r'(.+?[.!?])(\s|$)', s)
    first = m.group(1) if m else s
    w = first.split()
    return ' '.join(w[:words]) + (' …' if len(w) > words else '')


def api_key(endpoint):
    m = re.search(r'/(?:open|shared)/([^/]+)/([^/?#]+?)-(?:open-)?api', endpoint or '')
    return (m.group(1), m.group(2)) if m else (None, None)


def md_cell(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ').strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--summaries', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    items = []
    for f in sorted(glob.glob(os.path.join(a.src, 'listing', 'p*.json'))):
        items += json.load(open(f, encoding='utf-8'))['items']
    items = [i for i in items if i.get('isVisibleToUsers')
             and (i.get('classification') or {}).get('key', 'Open') == 'Open']
    summaries = json.load(open(a.summaries, encoding='utf-8'))

    cat_rows = []
    for f in sorted(glob.glob(os.path.join(a.src, 'catalog', '*.csv.gz'))):
        cat_rows += list(csv.DictReader(gzip.open(f, 'rt', encoding='utf-8')))
    cat = collections.defaultdict(list)
    for r in cat_rows:
        cat[(r['entity'], r['dataset'])].append(r)

    # entity codes of rows without an API address: take the code most used by the same publisher
    pub_code = collections.Counter()
    for i in items:
        code, _ = api_key(i.get('dataAPIEndpoints'))
        pub = ((i.get('r_issuingEntityOfDataset_c_issuingEntity') or {}).get('title') or '').strip()
        if code and pub:
            pub_code[(pub, code)] += 1
    best_code = {}
    for (pub, code), n in pub_code.most_common():
        best_code.setdefault(pub, code)

    recs = []
    for i in items:
        code, key = api_key(i.get('dataAPIEndpoints'))
        pub = re.sub(r'[\u200b-\u200d\u17b4\u17b5]', '', ((i.get('r_issuingEntityOfDataset_c_issuingEntity') or {}).get('title') or '')).strip()
        if not code:
            code = best_code.get(pub, 'other')
            key = f"{code}_{i['datasetName']}"
        if not pub:
            pub = FALLBACK_PUBLISHER.get(code, '')
        ds = key[len(code) + 1:] if key.startswith(code + '_') else i['datasetName']
        to_sdp = text(i.get('frequencyOfUpdateToSDP'))
        on_src = text(i.get('frequencyOfUpdateOnSource'))
        dissem = text(i.get('frequencyOfDissemination'))
        recs.append({
            'portal_id': i['id'], 'key': key, 'entity_code': code, 'dataset': ds,
            'publisher': pub, 'title': text(i.get('title')),
            'title_ar': text((i.get('title_i18n') or {}).get('ar_SA')),
            'kind': 'statistics table' if i.get('isStatistics') else 'dataset',
            'theme': text(i.get('themes')),
            'summary': summaries.get(str(i['id']), ''),
            'update_frequency': pick_freq(on_src, dissem, to_sdp),
            'frequency_at_source': on_src, 'frequency_to_portal': to_sdp, 'frequency_of_release': dissem,
            'format': text(i.get('format')),
            'first_published': (i.get('publishedDate') or '')[:10],
            'portal_url': PORTAL + str(i['id']),
            'api_endpoint': (i.get('dataAPIEndpoints') or '').strip(),
            '_desc': text(i.get('description') or i.get('aboutThisDataSet')),
        })

    # match catalogue columns: exact API key first, then a unique key ending in _<dataset>
    by_key = {r['key']: r for r in recs}
    matched, unmatched = {}, []
    for (ent, ds), rows in cat.items():
        r = by_key.get(MANUAL.get(f'{ent}_{ds}', f'{ent}_{ds}'))
        if not r:
            cands = [x for x in recs if x['key'].endswith('_' + ds) and x['portal_id'] not in matched]
            r = cands[0] if len(cands) == 1 else None
        if r and r['portal_id'] not in matched:
            matched[r['portal_id']] = (ent, ds)
        else:
            unmatched.append((ent, ds, len(rows), rows[0]['dataset_description']))
    for r in recs:
        m = matched.get(r['portal_id'])
        r['columns'] = len(cat[m]) if m else ''
        r['catalog_name'] = f'{m[0]}.{m[1]}' if m else ''

    # old Dubai Pulse addresses
    pat = re.compile(r'^https?://(?:www\.)?dubaipulse\.gov\.ae/data/(allresource/)?([a-z0-9_]+-[a-z0-9_\-]+)/([a-z0-9_]+)-open(?:[/?#].*)?$', re.I)
    olds = collections.defaultdict(set)
    for line in open(os.path.join(a.src, 'pulse', 'urls.txt'), encoding='utf-8'):
        m = pat.match(line.strip())
        if m:
            olds[m.group(3).lower()].add(m.group(2).lower())
    pulse_rows = []
    for old_key in sorted(olds):
        r = by_key.get(old_key)
        if not r:
            ent, _, ds = old_key.partition('_')
            cands = [x for x in recs if x['key'].endswith('_' + ds)] if ds else []
            r = cands[0] if len(cands) == 1 else None
        for group in sorted(olds[old_key]):
            old_url = f'https://www.dubaipulse.gov.ae/data/{group}/{old_key}-open'
            pulse_rows.append({
                'old_url': old_url, 'old_key': old_key, 'portal_id': r['portal_id'] if r else '',
                'title': r['title'] if r else '', 'new_url': r['portal_url'] if r else '',
                'new_api_endpoint': r['api_endpoint'] if r else '',
                'status': ('same key' if r['key'] == old_key else 'renamed') if r else 'not found on the new portal',
            })
        if r and not r.get('pulse_url'):
            r['pulse_url'] = f'https://www.dubaipulse.gov.ae/data/{sorted(olds[old_key])[0]}/{old_key}-open'

    # page paths
    seen = set()
    for r in sorted(recs, key=lambda x: x['portal_id']):
        p = f"datasets/{r['entity_code']}/{r['dataset']}.md"
        if p in seen:
            p = f"datasets/{r['entity_code']}/{r['dataset']}-{r['portal_id']}.md"
        seen.add(p)
        r['page'] = p
        r.setdefault('pulse_url', '')
    recs.sort(key=lambda x: (x['publisher'], x['title'].lower()))

    out = a.out
    fields = ['portal_id', 'key', 'entity_code', 'dataset', 'publisher', 'title', 'title_ar', 'kind', 'theme',
              'summary', 'update_frequency', 'frequency_at_source', 'frequency_to_portal', 'frequency_of_release', 'format', 'columns', 'first_published',
              'portal_url', 'api_endpoint', 'pulse_url', 'catalog_name', 'page']
    write_csv(os.path.join(out, 'catalog.csv'), fields, recs)
    write(os.path.join(out, 'catalog.json'), json.dumps(
        {'source': 'Dubai Data portal, https://data.dubai/', 'credit': CREDIT, 'count': len(recs),
         'datasets': [{k: r[k] for k in fields} for r in recs]}, ensure_ascii=False, indent=1) + '\n')

    col_fields = ['portal_id', 'key', 'catalog_name', 'order', 'column', 'description', 'datatype', 'size',
                  'language', 'is_primary_key', 'is_foreign_key', 'file_format']
    cols = []
    rec_by_cat = {r['catalog_name']: r for r in recs if r['catalog_name']}
    for (ent, ds), rows in sorted(cat.items()):
        r = rec_by_cat.get(f'{ent}.{ds}')
        for c in sorted(rows, key=lambda c: int(c['attribute_order_id'] or 0)):
            fk = c['attribute_foreign_key'].strip().lower()
            cols.append({
                'portal_id': r['portal_id'] if r else '', 'key': r['key'] if r else '',
                'catalog_name': f'{ent}.{ds}', 'order': c['attribute_order_id'],
                'column': c['attribute_name'], 'description': c['attribute_description'],
                'datatype': c['attribute_datatype'], 'size': c['attribute_size'],
                'language': c['attribute_language'],
                'is_primary_key': c['is_primary_key'],
                'is_foreign_key': {'y': 'yes', 'yes': 'yes', 'n': 'no', 'no': 'no'}.get(fk, ''),
                'file_format': c['attribute_format'],
            })
    write_csv(os.path.join(out, 'columns.csv'), col_fields, cols)
    write_csv(os.path.join(out, 'pulse-links.csv'),
              ['old_url', 'old_key', 'status', 'portal_id', 'title', 'new_url', 'new_api_endpoint'], pulse_rows)

    for r in recs:
        m = matched.get(r['portal_id'])
        write(os.path.join(out, r['page']), page(r, sorted(cat[m], key=lambda c: int(c['attribute_order_id'] or 0)) if m else []))
    write(os.path.join(out, 'datasets', 'README.md'), index(recs))
    json.dump({'datasets': len(recs), 'with_columns': sum(1 for r in recs if r['columns']),
               'columns': len(cols), 'catalog_unmatched': unmatched,
               'pulse_rows': len(pulse_rows),
               'pulse_status': collections.Counter(p['status'] for p in pulse_rows),
               'pulse_keys': len(olds)},
              open(os.path.join(a.src, 'build-stats.json'), 'w'), ensure_ascii=False, indent=1, default=str)


def page(r, cols):
    up = '../../'
    L = [f"# {r['title']}", '']
    if r['title_ar']:
        L += [f"<p dir=\"rtl\" lang=\"ar\">{html.escape(r['title_ar'])}</p>", '']
    if r['summary']:
        L += [r['summary'], '']
    L += ['| | |', '|---|---|',
          f"| Publisher | {md_cell(r['publisher'])} |",
          f"| Kind | {r['kind']} |"]
    if r['theme']:
        L.append(f"| Theme on the portal | {md_cell(r['theme'])} |")
    pub = [f'{lab} “{md_cell(r[k])}”' for lab, k in (('at source', 'frequency_at_source'),
           ('to the portal', 'frequency_to_portal'), ('release', 'frequency_of_release')) if r[k]]
    if pub:
        L.append(f"| Updated | {r['update_frequency']} (as published: {'; '.join(pub)}) |")
    if r['format']:
        L.append(f"| Format stated | {md_cell(r['format'])} |")
    if r['columns']:
        L.append(f"| Columns | {r['columns']} |")
    L.append(f"| Official page | [{r['portal_url']}]({r['portal_url']}) |")
    if r['api_endpoint']:
        L.append(f"| API address | `{r['api_endpoint']}` (needs a key from the portal) |")
    L.append(f"| Dataset key | `{r['key']}` |")
    if r['pulse_url']:
        L.append(f"| Old Dubai Pulse address | `{r['pulse_url']}` (now opens the portal's home page) |")
    if r['first_published']:
        L.append(f"| First published | {r['first_published']} |")
    L.append('')
    if r['_desc']:
        L += ["**The publisher's description, first sentence:**", '', '> ' + excerpt(r['_desc']), '']
    if cols:
        L += ['## Columns', '',
              'As listed in the portal\'s data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, '
              f'typos included; known slips are in [NOTES.md]({up}NOTES.md).', '',
              '| # | Column | Type | Size | Language | Key | Description |', '|---|---|---|---|---|---|---|']
        for c in cols:
            key = 'primary' if c['is_primary_key'].strip().lower() == 'yes' else ''
            if c['attribute_foreign_key'].strip().lower() in ('y', 'yes'):
                key = (key + ', foreign').strip(', ')
            L.append(f"| {c['attribute_order_id']} | `{md_cell(c['attribute_name'])}` | {md_cell(c['attribute_datatype'])} | "
                     f"{md_cell(c['attribute_size'])} | {md_cell(c['attribute_language'])} | {key} | {md_cell(c['attribute_description'])} |")
        L.append('')
    elif r['kind'] == 'statistics table':
        L += ['The portal shows this statistics table on its page; the data catalogue does not list its columns.', '']
    else:
        L += ['The portal\'s data catalogue does not list the columns of this dataset; see the official page.', '']
    L += ['---', '',
          f"Part of the [Dubai open data catalogue]({up}README.md) by [Taza](https://taza.ae/). "
          f"[All datasets by publisher]({up}datasets/README.md) · [Field guide to Dubai's property data]({GUIDE}) · "
          "[Taza research](https://taza.ae/research/)", '',
          f'Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. {CREDIT}.', '']
    return '\n'.join(L)


def index(recs):
    by = collections.defaultdict(list)
    for r in recs:
        by[r['publisher'] or 'Publisher not stated'].append(r)
    L = ['# Datasets by publisher', '',
         f'{len(recs)} open datasets and statistics tables of the [Dubai Data portal](https://data.dubai/), '
         'one page each. The same list is in [`catalog.csv`](../catalog.csv).', '']
    pubs = sorted(by, key=lambda p: (-len(by[p]), p))
    L += ['| Publisher | Entries |', '|---|---|']
    for p in pubs:
        L.append(f"| [{p}](#{slug(p)}) | {len(by[p])} |")
    L.append('')
    for p in pubs:
        L += [f'## {p}', '', '| Title | Kind | Updated | Columns |', '|---|---|---|---|']
        for r in by[p]:
            L.append(f"| [{md_cell(r['title'])}]({r['page'][len('datasets/'):]}) | {r['kind']} | "
                     f"{r['update_frequency'] or '–'} | {r['columns'] or '–'} |")
        L.append('')
    L += ['---', '', f'Metadata from the Dubai Data portal, used under its Open Data Licence. {CREDIT}.', '']
    return '\n'.join(L)


def slug(s):
    return re.sub(r'[^a-z0-9 -]', '', s.lower()).replace(' ', '-')


def write_csv(path, fields, rows):
    import io
    b = io.StringIO()
    w = csv.DictWriter(b, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    write(path, b.getvalue())


def write(path, s):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    if os.path.exists(path) and open(path, encoding='utf-8').read() == s:
        return
    open(path, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    main()
