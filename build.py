#!/usr/bin/env python3
"""Build trbf-data: validate every dataset against its dataset.json, then write
<slug>/data.json, <slug>/index.html, <slug>/README.md, index.html, datasets.json and README.md.

    python3 build.py          # validate + build
    python3 build.py --check  # validate only

The format is described in README.md ("Format"). A dataset that breaks it fails the build.
"""
import csv, json, re, sys, html, pathlib, datetime
csv.field_size_limit(10**9)
ROOT = pathlib.Path(__file__).parent
BASE = 'https://trbf.github.io/trbf-data/'
REPO = 'https://github.com/TRBF/trbf-data'
AUTHOR = 'Tudor-Florin Râpă-Bălan'
TYPES = {'id', 'string', 'int', 'usd', 'date', 'country', 'countries', 'flag', 'url', 'urls', 'list', 'enum'}
REQUIRED = ['slug', 'title', 'headline', 'summary', 'topic', 'geography', 'period', 'published', 'updated',
            'version', 'stats', 'image', 'table', 'method', 'caveats', 'columns', 'sources', 'licence', 'changelog']
COUNTRY = {'AT':'Austria','BE':'Belgium','BG':'Bulgaria','CH':'Switzerland','CY':'Cyprus','CZ':'Czechia','DE':'Germany','DK':'Denmark','EE':'Estonia','ES':'Spain','FI':'Finland','FR':'France','GB':'United Kingdom','GR':'Greece','HR':'Croatia','HU':'Hungary','IE':'Ireland','IS':'Iceland','IT':'Italy','LI':'Liechtenstein','LT':'Lithuania','LU':'Luxembourg','LV':'Latvia','MT':'Malta','NL':'Netherlands','NO':'Norway','PL':'Poland','PT':'Portugal','RO':'Romania','SE':'Sweden','SI':'Slovenia','SK':'Slovakia','UA':'Ukraine','US':'United States'}
e = lambda s: html.escape(str(s), quote=True)
ISO_DATE = re.compile(r'^\d{4}(-\d{2}(-\d{2})?)?$')

def md(s):
    """Tiny inline markup for dataset.json text: **bold**, `code`, [text](url)."""
    s = e(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return re.sub(r'\[(.+?)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', s)

def fail(slug, msg):
    sys.exit(f'FORMAT ERROR [{slug}]: {msg}')

def check_value(slug, col, v, i):
    t, name = col['type'], col['name']
    bad = lambda why: fail(slug, f'data.csv row {i + 2}, column {name}: {why} ({v!r})')
    if v == '':
        if col.get('required'): bad('empty but required')
        return ''
    if t in ('int', 'usd'):
        if not re.fullmatch(r'-?\d+', v): bad('not an integer')
        return int(v)
    if t == 'flag':
        if v not in ('0', '1'): bad('flag must be 0, 1 or empty')
        return int(v)
    if t == 'date' and not ISO_DATE.match(v): bad('date must be YYYY, YYYY-MM or YYYY-MM-DD')
    if t == 'country' and not re.fullmatch(r'[A-Z]{2}', v): bad('country must be ISO 3166-1 alpha-2')
    if t == 'countries' and not all(re.fullmatch(r'[A-Z]{2}', c) for c in v.split('; ')): bad('countries must be ISO codes joined by "; "')
    if t == 'url' and not re.match(r'https?://', v): bad('not a URL')
    if t == 'urls' and not all(re.match(r'https?://', u) for u in v.split('; ')): bad('urls must be joined by "; "')
    if t == 'enum' and v not in col['values']: bad(f'not one of {col["values"]}')
    return v

def load(d):
    slug = d.name
    try: meta = json.load(open(d / 'dataset.json'))
    except Exception as x: fail(slug, f'dataset.json: {x}')
    for k in REQUIRED:
        if k not in meta: fail(slug, f'dataset.json is missing "{k}"')
    if meta['slug'] != slug: fail(slug, 'slug does not match the folder name')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug): fail(slug, 'folder name must be lower-case words joined by hyphens')
    if len(meta['stats']) != 3: fail(slug, 'exactly three stats')
    for f in ['data.csv', meta['image']['file']] + [x['file'] for x in meta.get('extra_files', [])]:
        if not (d / f).exists(): fail(slug, f'missing file {f}')
    cols = meta['columns']
    for c in cols:
        if c['type'] not in TYPES: fail(slug, f'column {c["name"]}: unknown type {c["type"]}')
        if not re.fullmatch(r'[a-z][a-z0-9_]*', c['name']): fail(slug, f'column {c["name"]}: names are snake_case')
        if not c.get('description'): fail(slug, f'column {c["name"]}: no description')
    if cols[0]['name'] != 'id' or cols[0]['type'] != 'id': fail(slug, 'first column must be "id"')
    with open(d / 'data.csv', newline='', encoding='utf-8') as f:
        rd = csv.reader(f); head = next(rd); raw = list(rd)
    if head != [c['name'] for c in cols]: fail(slug, f'data.csv header {head} does not match dataset.json columns')
    rows = [{c['name']: check_value(slug, c, v, i) for c, v in zip(cols, r)} for i, r in enumerate(raw)]
    ids = [r['id'] for r in rows]
    if '' in ids or len(set(ids)) != len(ids): fail(slug, 'id must be present and unique')
    names = {c['name'] for c in cols}
    for c in meta['table']['columns']:
        for k in ('key', 'link', 'sub'):
            if c.get(k) and c[k] not in names: fail(slug, f'table refers to unknown column {c[k]}')
    if not any(c['type'] in ('url', 'urls') for c in cols): fail(slug, 'every dataset needs a source url column')
    meta['rows'] = len(rows)
    return meta, rows

def size(p):
    n = p.stat().st_size
    return f'{n / 1e6:.1f} MB' if n >= 1e6 else f'{max(1, round(n / 1e3))} KB'

HEAD = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark"><meta name="theme-color" content="#050607">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">{og}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23050607'/%3E%3Ccircle cx='8' cy='8' r='4' fill='%23ffe11a'/%3E%3Ccircle cx='7.4' cy='7.2' r='1.6' fill='%23fffbe0'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{up}assets/style.css">{extra}
</head><body>{open}
'''
NAV = '<nav class="top"><a class="home" href="{up}"><i class="lamp"></i>TRBF-DATA</a><span><a href="{up}#format">Format</a><a href="{up}datasets.json">Catalogue</a><a href="' + REPO + '">GitHub</a></span></nav>\n'
FOOT = '<div class="foot"><span>' + AUTHOR + '</span><span>Built {built} · <a href="' + REPO + '">github.com/TRBF/trbf-data</a></span></div>\n</div>{script}</body></html>\n'

def summary_table(d, meta):
    st = meta.get('summary_table')
    if not st: return ''
    rows = list(csv.DictReader(open(d / st['file'], encoding='utf-8')))
    th = ''.join(f'<th{"" if i == 0 else " class=r"}>{e(c["label"])}</th>' for i, c in enumerate(st['columns']))
    def fmt(c, v):
        if c.get('fmt') == 'pct': return v + '%'
        if c.get('fmt') == 'int': return f'{int(v):,}'
        return e(v)
    body = ''.join('<tr>' + ''.join(f'<td{"" if i == 0 else " class=r"}>{fmt(c, r[c["key"]])}</td>' for i, c in enumerate(st['columns'])) + '</tr>' for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>' + (f'<figcaption>{md(st["note"])}</figcaption>' if st.get('note') else '')

def files_of(d, meta):
    out = [('data.csv', 'all rows'), ('data.json', 'same rows, typed')]
    if meta.get('summary_table'): out.append((meta['summary_table']['file'], 'the table above'))
    out.append((meta['image']['file'], 'image from the post'))
    out += [(x['file'], x['label']) for x in meta.get('extra_files', [])]
    out.append(('dataset.json', 'metadata and column definitions'))
    return out

def page(d, meta, built):
    slug, t = meta['slug'], meta['table']
    url = BASE + slug + '/'
    ld = {'@context': 'https://schema.org', '@type': 'Dataset', 'name': meta['title'], 'description': meta['summary'], 'url': url,
          'creator': {'@type': 'Person', 'name': AUTHOR}, 'datePublished': meta['published'], 'dateModified': meta['updated'],
          'version': meta['version'], 'temporalCoverage': meta['period'], 'spatialCoverage': meta['geography'],
          'distribution': [{'@type': 'DataDownload', 'encodingFormat': f, 'contentUrl': url + n} for f, n in (('text/csv', 'data.csv'), ('application/json', 'data.json'))]}
    extra = '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    h = HEAD.format(title=e(meta['title']), desc=e(meta['summary']), up='../', extra=extra, open='<div class="wrap">' + NAV.format(up='../'),
                    og=f'<meta property="og:image" content="{url}{meta["image"]["file"]}"><meta property="og:url" content="{url}">')
    h += f'<header class="hero"><div class="kicker">{e(meta["topic"])} · {e(meta["geography"])} · {e(meta["period"])}</div>\n<h1>{md(meta["headline"]).replace("&lt;em&gt;", "<em>").replace("&lt;/em&gt;", "</em>")}</h1>\n<p class="sub">{md(meta["summary"])}</p>\n'
    h += f'<div class="meta"><span>Rows <b>{meta["rows"]:,}</b></span><span>Published <b>{meta["published"]}</b></span><span>Updated <b>{meta["updated"]}</b></span><span>Version <b>{meta["version"]}</b></span><span>Sources <b>{len(meta["sources"])}</b></span></div></header>\n'
    h += '<div class="stats">' + ''.join(f'<div class="stat"><div class="v">{e(s["value"])}</div><div class="l">{md(s["label"])}</div></div>' for s in meta['stats']) + '</div>\n'
    fig = f'<figure><a href="{meta["image"]["file"]}"><img src="{meta["image"]["file"]}" alt="{e(meta["image"]["alt"])}" loading="lazy"></a></figure>'
    right = (f'<h2>{e(meta["summary_table"]["title"])}</h2>' + summary_table(d, meta) if meta.get('summary_table') else '')
    for b in meta.get('breakdowns', []):
        right += f'<h2 style="margin-top:28px">{e(b["title"])}</h2><div class="tbl"><table><tbody>' + ''.join(f'<tr><td>{e(k)}</td><td class="r">{e(v)}</td></tr>' for k, v in b['rows']) + '</tbody></table></div>'
    right += '<h2 style="margin-top:28px">Download</h2><div class="btns">' + ''.join(f'<a class="btn{" solid" if i == 0 else ""}" href="{f}">{f}<small>{size(d / f) if (d / f).exists() else ""}</small></a>' for i, (f, _) in enumerate(files_of(d, meta))) + '</div>'
    h += f'<section class="split">{fig}<div>{right}</div></section>\n'
    ths = ''.join(f'<th data-k="{c["key"]}"{" class=r" if c["type"] in ("usd", "int") else ""}>{e(c["label"])}</th>' for c in t['columns'])
    flt = f'<select id="f" aria-label="{e(t["filter"]["all"])}"></select>' if t.get('filter') else ''
    h += f'<section id="data"><h2>Explore the data</h2><div class="tools"><input id="q" type="search" placeholder="{e(t["placeholder"])}" aria-label="Search">{flt}<span class="count" id="count">Loading…</span></div>\n<div class="tbl"><table><thead><tr>{ths}</tr></thead><tbody id="tb"></tbody></table></div><div class="pager"><span id="pg"></span><button id="prev">Previous</button><button id="next">Next</button></div></section>\n'
    h += '<section id="method"><h2>Method</h2><div class="prose"><ul>' + ''.join(f'<li>{md(x)}</li>' for x in meta['method']) + '</ul></div></section>\n'
    h += '<section id="caveats"><h2>Caveats</h2><div class="prose"><ul>' + ''.join(f'<li>{md(x)}</li>' for x in meta['caveats']) + '</ul></div></section>\n'
    h += '<section id="columns"><h2>Columns in data.csv</h2><dl class="cols">' + ''.join(f'<dt>{c["name"]}</dt><dd class="t">{c["type"]}</dd><dd>{md(c["description"])}</dd>' for c in meta['columns']) + '</dl></section>\n'
    h += '<section id="sources"><h2>Sources</h2><div class="tbl"><table><thead><tr><th>Source</th><th>Used for</th><th>Terms</th></tr></thead><tbody>' + ''.join(f'<tr><td><a href="{e(s["url"])}">{e(s["name"])}</a></td><td>{md(s["used_for"])}</td><td>{e(s.get("terms", ""))}</td></tr>' for s in meta['sources']) + '</tbody></table></div></section>\n'
    cite = f'{AUTHOR} ({meta["published"][:4]}). {meta["title"]}. Version {meta["version"]}. trbf-data. {url}'
    h += f'<section id="cite"><h2>Use and cite</h2><div class="prose"><p>{md(meta["licence"])}</p></div><pre class="cite">{e(cite)}</pre></section>\n'
    h += '<section id="changelog"><h2>Changelog</h2><div class="tbl"><table><tbody>' + ''.join(f'<tr><td class="num">{c["date"]}</td><td class="num">{c["version"]}</td><td>{md(c["note"])}</td></tr>' for c in meta['changelog']) + '</tbody></table></div></section>\n'
    t = dict(t); t['filter'] = dict(t['filter'], names=COUNTRY) if t.get('filter', {}).get('names') == 'country' else t.get('filter')
    h += FOOT.format(built=built, script='<script>window.TABLE=' + json.dumps(t, ensure_ascii=False) + '</script><script src="../assets/table.js"></script>')
    (d / 'index.html').write_text(h, encoding='utf-8')
    r = f'# {meta["title"]}\n\n**{re.sub("</?em>", "", meta["headline"])}** {meta["summary"]}\n\nPage: {url}\n\n| | |\n|---|---|\n| Rows | {meta["rows"]:,} |\n| Period | {meta["period"]} |\n| Published | {meta["published"]} |\n| Updated | {meta["updated"]} |\n| Version | {meta["version"]} |\n\n## Files\n\n' + ''.join(f'- `{f}`: {l}\n' for f, l in files_of(d, meta))
    r += '\n## Columns\n\n| Column | Type | Description |\n|---|---|---|\n' + ''.join(f'| `{c["name"]}` | {c["type"]} | {c["description"]} |\n' for c in meta['columns'])
    r += '\n## Method\n\n' + ''.join(f'- {x}\n' for x in meta['method']) + '\n## Caveats\n\n' + ''.join(f'- {x}\n' for x in meta['caveats'])
    r += '\n## Sources\n\n' + ''.join(f'- [{s["name"]}]({s["url"]}): {s["used_for"]}' + (f' ({s["terms"]})' if s.get('terms') else '') + '\n' for s in meta['sources'])
    r += f'\n## Use and cite\n\n{meta["licence"]}\n\n> {cite}\n\n## Changelog\n\n' + ''.join(f'- {c["date"]} (v{c["version"]}): {c["note"]}\n' for c in meta['changelog'])
    (d / 'README.md').write_text(r, encoding='utf-8')

FORMAT_MD = '''## Format

Every dataset is one folder with the same files, and `build.py` refuses to build if one of them breaks the rules.

| File | What it is |
|---|---|
| `data.csv` | All rows. UTF-8, comma-separated, one header row. |
| `data.json` | The same rows as a JSON array, numbers as numbers. Generated. |
| `dataset.json` | Title, method, caveats, sources, changelog and a definition for every column. Written by hand. |
| `summary.csv` | The aggregate table shown on the page, when there is one. |
| `image.png` | The image from the post. |
| `index.html`, `README.md` | The page and its plain-text twin. Generated. |

Rules for `data.csv`:

- Column names are `snake_case`. The first column is `id`, unique and stable across versions.
- Dates are ISO 8601 (`2026-11-17`). Countries are ISO 3166-1 alpha-2 (`GB`); `EU` marks an EU institution.
- Money is whole US dollars in a column ending `_usd`. Counts are integers.
- Yes/no columns are `1`/`0`; empty means unknown, never "no".
- Lists inside a cell are joined by `; `.
- Every row carries at least one source URL.
- A change to rows or columns gets a new version and a changelog line. Folder names are `region-topic-period` and never change once published.

To add a dataset: create the folder, add `data.csv`, `image.png` and `dataset.json` (copy one from an existing folder), run `python3 build.py`.
'''

def is_dark(p):
    """True when the post image is a dark canvas; only those are shown on the index."""
    try:
        from PIL import Image
        im = Image.open(p).convert('L').resize((32, 40))
        return sum(im.tobytes()) / (32 * 40) < 70
    except Exception:
        return False

def index(metas, built):
    h = HEAD.format(title='trbf-data: the data behind the posts', desc=f'Datasets behind {AUTHOR}\'s data posts. A source on every row, the method written out, one format everywhere.', up='', extra='', og=f'<meta property="og:url" content="{BASE}">', open='')
    total = sum(m['rows'] for m in metas)
    sources = sum(len(m['sources']) for m in metas)
    h += '<div class="sky"><div class="wrap">' + NAV.format(up='')
    h += f'<header class="hero"><div class="kicker">Open data · updated {metas[0]["updated"]}</div>\n<h1>Every number <em>has a row.</em></h1>\n<p class="sub">Each chart I post comes from a table you can download and check. A source on every row, the method and its weak points written out, the same format in every folder.</p>\n'
    h += f'<div class="count-row"><div><b>{len(metas)}</b>datasets</div><div><b>{total:,}</b>rows</div><div><b>{sources}</b>sources named</div></div></header></div>\n<img class="horizon" src="assets/mountains.svg" alt=""></div>\n'
    for i, m in enumerate(metas):
        img = m['image']['file']
        pic = is_dark(ROOT / m['slug'] / img)
        head = e(m['headline']).replace('&lt;em&gt;', '<em>').replace('&lt;/em&gt;', '</em>')
        if '<em>' not in head and '. ' in head:
            first, rest = head.split('. ', 1); head = f'{first}. <em>{rest}</em>'
        no = f'{len(metas) - i:02d}' + ('<i class="lamp" title="Latest"></i>' if i == 0 else '')
        h += f'<a class="plate{" pic" if pic else ""}" href="{m["slug"]}/"><div class="wrap"><div class="no">{no}</div><div><div class="kicker">{e(m["topic"])} · {e(m["geography"])} · {e(m["period"])}</div><h3>{head}</h3><p>{e(m["title"])}. {e(m["card"])}</p><div class="meta"><span><b>{m["rows"]:,}</b> rows</span><span><b>{len(m["sources"])}</b> sources</span><span>updated <b>{m["updated"]}</b></span></div><span class="go">Open the data →</span></div>' + (f'<img src="{m["slug"]}/{img}" alt="{e(m["image"]["alt"])}" loading="lazy">' if pic else '') + '</div></a>\n'
    h += '<div class="band"><div class="wrap"><section id="format" style="margin-top:0"><h2>Format</h2><div class="three"><div><h3>Same files in every folder</h3><p><code>data.csv</code>, <code>data.json</code>, <code>dataset.json</code>, <code>image.png</code> and a page. Know one dataset and you know them all.</p></div><div><h3>Same conventions in every table</h3><p>An <code>id</code> first, ISO dates, ISO country codes, whole US dollars, 1/0 flags with empty for unknown, and a source URL on every row.</p></div><div><h3>Checked on every build</h3><p>A script validates each table against its column definitions before the pages are written. Changes get a version and a changelog line.</p></div></div>'
    h += f'<div class="btns" style="margin-top:30px"><a class="btn" href="datasets.json">datasets.json<small>machine-readable catalogue</small></a><a class="btn" href="{REPO}#format">Full format rules</a></div></section>\n'
    h += FOOT.format(built=built, script='')
    (ROOT / 'index.html').write_text(h, encoding='utf-8')
    cat = [{'slug': m['slug'], 'title': m['title'], 'headline': re.sub('</?em>', '', m['headline']), 'summary': m['summary'], 'topic': m['topic'], 'geography': m['geography'], 'period': m['period'], 'rows': m['rows'], 'published': m['published'], 'updated': m['updated'], 'version': m['version'],
            'page': BASE + m['slug'] + '/', 'csv': BASE + m['slug'] + '/data.csv', 'json': BASE + m['slug'] + '/data.json', 'metadata': BASE + m['slug'] + '/dataset.json'} for m in metas]
    (ROOT / 'datasets.json').write_text(json.dumps(cat, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    r = f'# trbf-data\n\nThe data behind my posts. A source on every row, the method written out, one format everywhere.\n\nSite: {BASE}\n\n| Dataset | Rows | Updated | Page | Data |\n|---|---|---|---|---|\n'
    r += ''.join(f'| {m["title"]} | {m["rows"]:,} | {m["updated"]} | [page]({BASE}{m["slug"]}/) | [csv]({m["slug"]}/data.csv) · [json]({m["slug"]}/data.json) · [metadata]({m["slug"]}/dataset.json) |\n' for m in metas)
    r += '\n' + FORMAT_MD + f'\n{AUTHOR}\n'
    (ROOT / 'README.md').write_text(r, encoding='utf-8')

def main():
    check = '--check' in sys.argv
    built = datetime.date.today().isoformat()
    metas = []
    for d in sorted(p for p in ROOT.iterdir() if (p / 'dataset.json').exists()):
        meta, rows = load(d)
        print(f'ok  {d.name}: {len(rows):,} rows, {len(meta["columns"])} columns')
        if not check:
            (d / 'data.json').write_text('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows) + '\n]\n', encoding='utf-8')
            page(d, meta, built)
        metas.append(meta)
    metas.sort(key=lambda m: m['published'], reverse=True)
    if not check: index(metas, built)

if __name__ == '__main__':
    main()
