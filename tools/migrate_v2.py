#!/usr/bin/env python3
"""One-off: bring the two existing datasets to the standard format (see README, 'Format'). Run from the repo root."""
import csv, json, os, re, sys
csv.field_size_limit(10**9)
ISO = {'United Kingdom':'GB','United States':'US','Germany':'DE','France':'FR','Netherlands':'NL','Switzerland':'CH','Sweden':'SE','Spain':'ES','Finland':'FI','Denmark':'DK','Belgium':'BE','Italy':'IT','EU':'EU','Austria':'AT','Singapore':'SG','Luxembourg':'LU','Norway':'NO','Estonia':'EE','Czechia':'CZ','Czech Republic':'CZ','Portugal':'PT','Lithuania':'LT','Ireland':'IE','Japan':'JP','Canada':'CA','Australia':'AU','Poland':'PL','China':'CN','Hungary':'HU','Cayman Islands':'KY','South Korea':'KR','Greece':'GR','Latvia':'LV','Bulgaria':'BG','Romania':'RO','Iceland':'IS','Israel':'IL','Saudi Arabia':'SA','Bermuda':'BM','Brazil':'BR','United Arab Emirates':'AE','Guernsey':'GG','Russia':'RU','Turkey':'TR','Qatar':'QA','Taiwan':'TW','Liechtenstein':'LI','El Salvador':'SV','Thailand':'TH','Slovakia':'SK','Cyprus':'CY','Andorra':'AD','India':'IN','Serbia':'RS','Croatia':'HR','New Zealand':'NZ','Azerbaijan':'AZ','Ukraine':'UA','Jersey':'JE','Egypt':'EG','Hong Kong':'HK','South Africa':'ZA','Morocco':'MA','Slovenia':'SI','Malta':'MT'}

def funding(src_clean):
    d = 'europe-funding-2024-26'
    old = list(csv.DictReader(open(f'{d}/rounds.csv')))
    ids = {}
    for r in csv.DictReader(open(src_clean)):
        ids.setdefault((r['company'], r['round_date'], r['amount_clean_usd'], r['source_urls']), []).append(r['round_id'])
    out = []
    for r in old:
        k = (r['company'], r['round_date'], r['amount_clean_usd'], r['source_urls'])
        rid = ids[k].pop(0)
        ic = sorted({ISO[c] for c in r['investor_countries'].split('; ') if c})
        out.append({
            'id': rid, 'company': r['company'], 'city': r['hq_city'], 'country': ISO[r['hq_country']],
            'date': r['round_date'], 'stage': r['stage'], 'amount_usd': int(round(float(r['amount_clean_usd']))),
            'investors': r['investors'], 'lead_investors': r['lead_investors'],
            'investor_countries': '; '.join(ic), 'n_investors_placed': int(r['n_known']),
            'has_us_investor': r['has_us'] if int(r['n_known']) else '',
            'has_non_european_investor': r['has_non_eu'] if int(r['n_known']) else '',
            'lead_placed': r['lead_known'], 'lead_us': r['lead_us'] if r['lead_known'] == '1' else '',
            'quality_flags': r['quality_flags'], 'source_names': r['source_names'],
            'source_urls': '; '.join(u.strip() for u in r['source_urls'].split(' ; ') if u.strip()),
        })
    w = csv.DictWriter(open(f'{d}/data.csv', 'w', newline=''), fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    os.remove(f'{d}/rounds.csv'); os.rename(f'{d}/chart.png', f'{d}/image.png')
    s = list(csv.DictReader(open(f'{d}/summary.csv')))
    for r in s:
        r['id'] = {'under $5M':'lt5m','$5–20M':'5m-20m','$20–100M':'20m-100m','$100M–1B':'100m-1b','$1B and up':'gte1b'}[r['round_size']]
    cols = ['id'] + [c for c in s[0] if c != 'id']
    w = csv.DictWriter(open(f'{d}/summary.csv', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(s)

def papers():
    d = 'europe-ai-papers-2026'
    old = list(csv.DictReader(open(f'{d}/papers.csv')))
    out = []
    for r in old:
        m = re.search(r'arxiv\.org/abs/([\w.\-/]+)', r['source_url'])
        out.append({'id': 'arxiv:' + m.group(1) if m else 'rank:' + r['rank'], **{k: r[k] for k in r}})
    assert len({r['id'] for r in out}) == len(out)
    w = csv.DictWriter(open(f'{d}/data.csv', 'w', newline=''), fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    os.remove(f'{d}/papers.csv'); os.remove(f'{d}/papers.json')
    os.rename(f'{d}/map.png', f'{d}/image.png'); os.rename(f'{d}/map-detailed.png', f'{d}/image-detailed.png')

if __name__ == '__main__':
    funding(sys.argv[1]); papers()
