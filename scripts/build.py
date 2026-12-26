#!/usr/bin/env python3
"""Build data/*.csv from two European Commission workbooks (standard library only).

python3 scripts/build.py          rebuild from the copies in archive/ (26 December 2026)
python3 scripts/build.py --fetch  download today's workbooks to a temporary folder and build from those
"""
import csv, datetime, os, re, sys, tempfile, time, urllib.error, urllib.request, zipfile
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = 'DataHub (+https://datahub.io)'
SITE = 'https://agriculture.ec.europa.eu'
# (file name, page that links to it, address when this was written)
FILES = [
    ('olive-oil-market-prices_en.xlsx',
     SITE + '/data-and-analysis/markets/price-data/price-monitoring-sector/olive-oil_en',
     '/document/download/159086d1-4f6a-4c56-97d2-30c57ad867a3_en?filename=olive-oil-market-prices_en.xlsx'),
    ('eu-milk-historical-price-series_en.xlsx',
     SITE + '/data-and-analysis/markets/overviews/market-observatories/milk_en',
     '/document/download/62d01488-33a0-4601-a841-ca48fa11d999_en?filename=eu-milk-historical-price-series_en.xlsx'),
]
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RID = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'


def get(url):
    """The site answers 429 or 5xx now and then: wait and ask again, one request at a time."""
    for attempt in range(6):
        time.sleep(20 if attempt == 0 else 60 * attempt)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=120) as r:
                return r.read()
        except (urllib.error.URLError, OSError) as e:
            code = getattr(e, 'code', None)
            if code is not None and code != 429 and code < 500:
                raise
            print('retry', url, e, file=sys.stderr)
    raise SystemExit('gave up on ' + url)


def fetch(folder):
    for name, page, known in FILES:
        found = re.findall(r'href="([^"]*filename=' + re.escape(name) + ')"', get(page).decode('utf-8', 'replace'))
        url = (found[0] if found else known).replace('&amp;', '&')
        body = get(url if url.startswith('http') else SITE + url)
        assert body[:2] == b'PK', name + ' is not a workbook'
        with open(os.path.join(folder, name), 'wb') as f:
            f.write(body)


def column(ref):
    n = 0
    for c in re.match('[A-Z]+', ref)[0]:
        n = n * 26 + ord(c) - 64
    return n - 1


def workbook(path):
    """{sheet name: {row number: {column index: (text, fill colour)}}}"""
    z = zipfile.ZipFile(path)
    strings = [''.join(t.text or '' for t in s.iter(N + 't')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    styles = ET.fromstring(z.read('xl/styles.xml'))
    fills = []
    for f in styles.find(N + 'fills'):
        fg = f.find('.//' + N + 'fgColor')
        fills.append('' if fg is None else fg.get('rgb') or '/'.join(k + fg.get(k) for k in ('indexed', 'theme', 'tint') if fg.get(k)))
    xfs = [fills[int(x.get('fillId'))] for x in styles.find(N + 'cellXfs')]
    rel = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out = {}
    for s in ET.fromstring(z.read('xl/workbook.xml')).iter(N + 'sheet'):
        t = rel[s.get(RID)]
        rows = out[s.get('name')] = {}
        for r in ET.fromstring(z.read(t.lstrip('/') if t.startswith('/') else 'xl/' + t)).iter(N + 'row'):
            for c in r.iter(N + 'c'):
                v = c.find(N + 'v')
                if v is not None and v.text is not None:
                    text = strings[int(v.text)] if c.get('t') == 's' else v.text
                    rows.setdefault(int(r.get('r')), {})[column(c.get('r'))] = (text.strip(), xfs[int(c.get('s', 0))])
    return out


def day(serial):
    return datetime.date(1899, 12, 30) + datetime.timedelta(int(float(serial)))


def num(x, places=2):
    return format(round(float(x), places), 'f').rstrip('0').rstrip('.')


def write(name, header, rows):
    rows = sorted(rows)
    with open(os.path.join(ROOT, 'data', name + '.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), 'rows')


ISO = dict(be='BEL', bg='BGR', cz='CZE', dk='DNK', de='DEU', ee='EST', ie='IRL', gr='GRC', el='GRC', es='ESP', fr='FRA', hr='HRV',
           it='ITA', cy='CYP', lv='LVA', lt='LTU', lu='LUX', hu='HUN', mt='MLT', nl='NLD', at='AUT', pl='POL', pt='PRT', ro='ROU',
           si='SVN', sk='SVK', fi='FIN', se='SWE', gb='GBR')
GRADES = {'Extra virgin olive oil', 'Virgin olive oil', 'Lampante olive oil', 'Refined olive oil', 'Crude olive-pomace oil',
          'Olive-pomace oil', 'Refined olive-pomace oil'}
GREEK = {'Ηράκλειο': 'Heraklion', 'Λακωνία': 'Laconia', 'Μεσσηνία': 'Messinia', 'Χανιά': 'Chania', 'Κέρκυρα': 'Corfu'}
WHOLE = {'HRVATSKA': 'Croatia', 'FRANCE': 'France', 'GREECE': 'Greece', 'MALTA': 'Malta', 'SLOVENIJA': 'Slovenia'}  # one market for the country, but not the national average


def olive_oil(path):
    rows = workbook(path)['Data']
    head = [rows[1][i][0] for i in range(9)]
    assert head == ['MemberState', 'Member State', 'Product', 'Category', 'ReferenceFrom', 'ReferenceTo', 'Price', 'Market', 'Prod'], head
    national, markets = {}, {}
    for n, r in rows.items():
        if n == 1 or 6 not in r or r[6][0] in ('', '#N/A'):
            continue
        country, code, _, _, start, end, price, market, grade = [r[i][0] for i in range(9)]
        start, end, price = day(start), day(end), num(price)
        assert start.weekday() == 0 and (end - start).days == 6, (n, start, end)
        assert grade in GRADES and 0 < float(price) < 5000, (n, grade, price)
        whole = market == 'National'
        assert market in WHOLE or not market.isupper(), market
        key = (start.isoformat(), end.isoformat(), country, ISO[code.lower()]) + (() if whole else ({**GREEK, **WHOLE}.get(market, market), market)) + (grade,)
        store = national if whole else markets
        # the source lists the week that straddles two marketing years twice, at the same price
        assert store.get(key, price) == price, ('two prices', key, price, store.get(key))
        store[key] = price
    kg = lambda d: [k + (p, num(float(p) / 100, 4)) for k, p in d.items()]
    price = ['price_eur_per_100kg', 'price_eur_per_kg']
    write('olive-oil-national', ['week_start', 'week_end', 'country', 'country_code', 'grade'] + price, kg(national))
    write('olive-oil-markets', ['week_start', 'week_end', 'country', 'country_code', 'market', 'market_in_source', 'grade'] + price, kg(markets))


DAIRY = {'BUTTER': 'Butter', 'SMP': 'Skimmed milk powder', 'WMP': 'Whole milk powder', 'CHEDDAR': 'Cheddar', 'EDAM': 'Edam',
         'GOUDA': 'Gouda', 'EMMENTAL': 'Emmental', 'WHEYPOWDER': 'Whey powder'}


def dairy(path):
    book = workbook(path)
    rows = book['Dairy Products Prices']
    top = next(n for n in rows if rows[n].get(1, ('',))[0] == 'BUTTER')
    names = {c: DAIRY[v[0]] for c, v in rows[top].items()}
    assert len(names) == 8 and any('EUR/100 kg' in v[0] for v in rows[top - 1].values())
    out = []
    for n, r in rows.items():
        if n <= top or not re.match(r'^\d{5}$', r.get(0, ('',))[0]):
            continue
        end = day(r[0][0])
        assert end.weekday() == 6, end
        for c, name in names.items():
            if c in r and re.match(r'^[\d.]+$', r[c][0]):
                p = num(r[c][0])
                assert 10 < float(p) < 2000, (end, name, p)
                out.append((end.isoformat(), name, p, num(float(p) / 100, 4), 'false' if end.year >= 2016 else 'true'))
    write('dairy-products-eu', ['week_ending', 'product', 'price_eur_per_100kg', 'price_eur_per_kg', 'average_includes_uk'], out)

    rows = book['Raw Milk Prices']
    codes, names = {c: v[0] for c, v in rows[5].items()}, {c: v[0] for c, v in rows[7].items()}
    assert 'EURO/100 kg' in rows[3][0][0] and codes[28] == 'EU27_2020' and codes[1] == 'be' and names[27] == 'Sweden'
    legend = next(r for n, r in rows.items() if n > 100 and 'confidential' in r.get(16, ('',))[0])
    assert 'Last available' in legend[2][0] and 'estimated' in legend[20][0], legend
    latest = max(n for n, r in rows.items() if re.match(r'^\d{4}m\d\d$', r.get(0, ('',))[0]))
    country, eu = [], []
    for n, r in rows.items():
        m = re.match(r'^(\d{4})m(\d\d)$', r.get(0, ('',))[0])
        if not m:
            continue
        month = '%s-%s-01' % m.groups()
        for c, (value, fill) in r.items():
            if not 1 <= c <= 28 or value.startswith('#'):
                continue
            # the legend under the table: grey is an estimate, yellow is the last available price carried forward
            status = {'FFBFBFBF': 'estimate', 'FFFFFF00': 'last available price'}.get(fill, '') if n > latest - 12 else ''
            if value == 'c':
                value, status = '', 'confidential'
            else:
                assert 2 < float(value) < 120, (month, c, value)
                value = num(value)
            if c == 28:
                eu.append((month, value, status))
            else:
                country.append((month, names[c], ISO[codes[c]], value, status))
    write('raw-milk-by-country', ['month', 'country', 'country_code', 'price_eur_per_100kg', 'status'], country)
    write('raw-milk-eu', ['month', 'price_eur_per_100kg', 'status'], eu)


def main():
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        folder = os.path.join(ROOT, 'archive')
        if '--fetch' in sys.argv:
            folder = tmp
            fetch(tmp)
        olive_oil(os.path.join(folder, FILES[0][0]))
        dairy(os.path.join(folder, FILES[1][0]))


if __name__ == '__main__':
    main()
