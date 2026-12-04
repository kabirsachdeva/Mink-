"""Rebuild my-work/growth-analyst/dashboard.html from the newest data.

Scope: All Scents, All Shades and All Bling kiosks only (see store_master.json).

Inputs (newest file wins, all auto-found):
  Downloads/TheMink_MIS_*.xlsx            -> rent, staff, other costs + official monthly gross ('Stores Data')
  Downloads/Sales Data Official_rows*.csv -> POS bills (weekly view, counter metrics, gross after the MIS)
  all-shades/AllShades_MIS.xlsx           -> All Shades costs ('Monthly Data')
  Downloads/cloud-sales/*.xlsx              -> SALES (source of truth): allscents.themink.cloud/sales, All time, By Location, Export Excel, one per store brand
    or auto-found in Downloads -> gross by location x month for months the MIS does not cover yet

Rules: net = gross / 1.18; CM1 = rate x net (55% MIS flat, 53% toggle); CM2 = CM1 - OPEX.
Months after the last MIS month carry the last known costs forward, marked estimated.
The current, unfinished month gets costs prorated to the days covered, marked MTD.

Run:  python refresh.py            (add --site PATH to force a site export file)
"""
import argparse, calendar, collections, csv, datetime as dt, glob, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
GA = os.path.dirname(HERE)                                   # my-work/growth-analyst
ROOT = os.path.dirname(os.path.dirname(GA))                  # repo root
DL = os.path.join(os.path.expanduser('~'), 'Downloads')
CFG = json.load(open(os.path.join(HERE, 'store_master.json'), encoding='utf-8'))
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
warn = []


def mkey(d):  # date -> 'Nov-26'
    return '%s-%02d' % (MON[d.month - 1], d.year % 100)


def kdate(k):  # 'Nov-26' -> first of month
    m, y = k.split('-')
    return dt.date(2000 + int(y), MON.index(m) + 1, 1)


def newest(pattern):
    fs = [f for f in glob.glob(pattern) if not os.path.basename(f).startswith('~$')]
    return max(fs, key=os.path.getmtime) if fs else None


def fdate(f):
    return dt.datetime.fromtimestamp(os.path.getmtime(f)).strftime('%d %b %Y, %H:%M')


def num(x):
    try:
        return float(x or 0)
    except (TypeError, ValueError):
        return 0.0


# ---------------------------------------------------------------- inputs
ap = argparse.ArgumentParser()
ap.add_argument('--site', help='site Export Excel (By Location)')
ap.add_argument('--no-archive', action='store_true')
args = ap.parse_args()

import openpyxl  # noqa: E402

mis_f = newest(os.path.join(DL, 'TheMink_MIS_*.xlsx'))
pos_f = newest(os.path.join(DL, 'Sales Data Official_rows*.csv'))
shades_f = os.path.join(ROOT, 'all-shades', 'AllShades_MIS.xlsx')
if not mis_f or not pos_f:
    sys.exit('Missing input: need TheMink_MIS_*.xlsx and Sales Data Official_rows*.csv in Downloads')
pos_x = newest(os.path.join(DL, 'Sales Data Official_rows*.xlsx'))
if pos_x and os.path.getmtime(pos_x) > os.path.getmtime(pos_f) + 600:
    warn.append('A newer POS Excel exists (%s, %s) than the CSV used (%s). Save it as CSV to use it.'
                % (os.path.basename(pos_x), fdate(pos_x), fdate(pos_f)))

# ---------------------------------------------------------------- MIS (All Scents + All Bling kiosks)
wb = openpyxl.load_workbook(mis_f, read_only=True, data_only=True)
rows = list(wb['Stores Data'].iter_rows(values_only=True))
h = list(rows[0])
mis_months = [x.replace(' Gross', '') for x in h if isinstance(x, str) and x.endswith(' Gross')]
ci = {k: i for i, k in enumerate(h) if isinstance(k, str)}
stores = {}  # canonical name -> store dict
for r in rows[1:]:
    if not r[0] or r[2] != 'Kiosk' or r[3] not in CFG['brands']:
        continue
    m = {}
    for k in mis_months:
        v = [num(r[ci[k + ' ' + c]]) for c in ('Gross', 'Rent', 'Staff', 'Logist', 'Elec', 'Billing')]
        if not any(v):   # a month with any cost (even billing alone) is kept, so costs match the MIS exactly
            continue
        m[k] = {'v': [round(x) for x in v], 'src': 'MIS'}
    op = r[5].strftime('%Y-%m-%d') if hasattr(r[5], 'strftime') else None
    stores[r[0]] = {'name': r[0], 'brand': r[3], 'open': op, 'm': m, 'costs': 'MIS'}
mis_last = max((k for s in stores.values() for k in s['m']), key=kdate)

# ---------------------------------------------------------------- All Shades MIS
if os.path.exists(shades_f):
    ws = openpyxl.load_workbook(shades_f, read_only=True, data_only=True)['Monthly Data']
    sh = {'name': 'Pacific Mall Jaipur, All Shades', 'brand': 'All Shades', 'open': '2026-10-21', 'm': {}, 'costs': 'All Shades MIS',
          'plan': {}}
    for r in list(ws.iter_rows(values_only=True))[1:]:
        r = list(r) + [None] * 15
        if not r[0] or not (hasattr(r[0], 'month') or re.match(r'^[A-Z][a-z]{2}-\d{2}$', str(r[0]))):
            continue
        k = r[0] if isinstance(r[0], str) else mkey(r[0])
        costs = [round(num(x)) for x in r[9:14]]
        if r[2] not in (None, ''):
            sh['m'][k] = {'v': [round(num(r[2]))] + costs, 'src': 'All Shades MIS'}
        else:
            sh['plan'][k] = costs  # budgeted costs for months with no gross yet
    stores[sh['name']] = sh
else:
    warn.append('all-shades/AllShades_MIS.xlsx not found: All Shades has no costs.')

# ---------------------------------------------------------------- manual cost overrides (store_master.json)
COST_IDX = {'rent': 1, 'staff': 2, 'logistics': 3, 'electricity': 4, 'billing': 5}
for ov in CFG.get('cost_overrides', []):
    e = stores.get(ov['store'], {}).get('m', {}).get(ov['month'])
    if not e:
        warn.append('Cost override not applied (no %s data for %s).' % (ov['month'], ov['store']))
        continue
    for f, i in COST_IDX.items():
        if f in ov:
            old, e['v'][i] = e['v'][i], round(ov[f])
            warn.append('Override: %s %s %s set to %s (source said %s). %s' % (ov['store'], ov['month'], f, f'{e["v"][i]:,}', f'{old:,}', ov.get('note', '')))
    e['ovr'] = 1

# ---------------------------------------------------------------- POS
alias = CFG['pos_to_mis']


def canon(login):
    if login in CFG['exclude_pos_logins'] or any(login.startswith(p) for p in CFG['exclude_pos_prefixes']) \
            or any(c in login for c in CFG['exclude_pos_contains']):
        return None
    return alias.get(login, login)


# ---------------------------------------------------------------- product mix (brand, SKU, price band, pack size)
MIXB = collections.defaultdict(lambda: [0.0, 0.0, 0.0])   # (login, month, brand) -> value, units, MRP
MIXS = collections.defaultdict(lambda: [0.0, 0.0])        # (login, month, sku, brand) -> value, units
MIXP = collections.defaultdict(float)                     # (login, month, price band) -> value
MIXZ = collections.defaultdict(float)                     # (login, month, pack size) -> value
BANDS = ['Under ₹500', '₹500–999', '₹1,000–1,499', '₹1,500–1,999', '₹2,000+']
BRAND_FIX = {'okami': 'Okami', 'la french': "La' French", "la' french": "La' French", 'bb': 'Bla Bli Blu'}
GENDERS = {'Men', 'Women', 'Unisex', 'Perfume', 'Body Care', 'Combo', ''}


def mix_brand(r):
    b = (r['Brand Name'] or '').strip()
    if not b:
        c = (r['Product Category'] or '').strip()
        b = c if c not in GENDERS else (r['ProDivision'] or 'Unknown').strip()
    b = BRAND_FIX.get(b.lower(), b)
    return b.title() if b.isupper() and len(b) > 4 else b


def pack(name):
    n = name.upper()
    if re.search(r'\d\s*[X\u00d7]\s*\d|GIFT|COMBO|(?<![A-Z])(SET|KIT)(?![A-Z])', n):
        return 'Gift set / combo'
    m = re.search(r'(\d+)\s*ML', n)
    if not m:
        return 'Other'
    ml = int(m.group(1))
    return 'Up to 20 ml' if ml <= 20 else '30 ml' if ml <= 30 else '50 ml' if ml <= 60 else '100 ml' if ml <= 120 else 'Over 100 ml'


def mixline(r, d, v, q):
    if not v:
        return
    k = (r['SourceName'], mkey(d))
    b = mix_brand(r)
    sign = 1 if v > 0 else -1
    x = MIXB[k + (b,)]; x[0] += v; x[1] += sign * q; x[2] += sign * num(r['TotalMRPValue']) if v > 0 else 0
    y = MIXS[k + ((r['ProductName'] or '').strip(), b)]; y[0] += v; y[1] += sign * q
    if v > 0 and q:
        u = v / q
        MIXP[k + (BANDS[0 if u < 500 else 1 if u < 1000 else 2 if u < 1500 else 3 if u < 2000 else 4],)] += v
    if r['ProDivision'] in ('Perfume', 'All Scents'):
        MIXZ[k + (pack(r['ProductName'] or ''),)] += v


orders = {}
seen_lines, n_dup, v_dup, n_nobill, v_nobill = set(), 0, 0.0, 0, 0.0
with open(pos_f, encoding='utf-8', errors='replace') as fh:
    for r in csv.DictReader(fh):
        try:
            d = dt.datetime.strptime(r['OrderDateTime'][:10], '%d/%m/%Y').date()
        except ValueError:
            continue
        # the export repeats some bill lines (same order, item, qty, value and time; a new row id): count each once
        lk_ = (r['Order_Id'], r['Variant_Id'], r['Quantity'], r['TotalValue'], r['OrderDateTime'])
        if lk_ in seen_lines:
            if canon(r['SourceName']):
                n_dup += 1; v_dup += num(r['TotalValue'])
            continue
        seen_lines.add(lk_)
        # orders with no bill number are drafts / held bills, not sales (the site leaves them out too)
        if not (r['BillNo'] or '').strip():
            if canon(r['SourceName']):
                n_nobill += 1; v_nobill += num(r['TotalValue'])
            continue
        o = orders.get(r['Order_Id'])
        if o is None:
            o = orders[r['Order_Id']] = {'s': r['SourceName'], 'd': d, 'ph': re.sub(r'\D', '', r['Client Phone'] or '')[-10:],
                                         'v': 0.0, 'mrp': 0.0, 'pb': 0.0, 'free': 0.0, 'brand': collections.Counter(), 'div': collections.Counter()}
        v, q = num(r['TotalValue']), num(r['Quantity'])
        o['v'] += v
        o['mrp'] += num(r['TotalMRPValue'])
        o['div'][r['ProDivision']] += max(v, 0) + 0.01
        mixline(r, d, v, q)
        if r['ProDivision'] in CFG['brands']:
            if v > 0:
                o['pb'] += q
                o['brand'][r['Brand Name']] += v
            elif v == 0:
                o['free'] += q

pos_end = max(o['d'] for o in orders.values())
if n_dup or n_nobill:
    warn.append('POS export clean-up: dropped %d repeated bill lines (₹%s) and %d lines with no bill number (₹%s) at the kiosks.' % (n_dup, format(round(v_dup), ','), n_nobill, format(round(v_nobill), ',')))
pos_mtime = dt.datetime.fromtimestamp(os.path.getmtime(pos_f)).date()
last_full_day = pos_end - dt.timedelta(days=1) if pos_end >= pos_mtime else pos_end

# keep only in-scope stores; add POS-only kiosks of the 3 brands
logins_div = collections.defaultdict(collections.Counter)
for o in orders.values():
    logins_div[o['s']].update(o['div'])
unmatched = []
for login, div in logins_div.items():
    c = canon(login)
    if c is None or c in stores:
        continue
    top = div.most_common(1)[0][0] if div else ''
    if top in CFG['brands'] and sum(1 for o in orders.values() if o['s'] == login and o['v'] > 0) >= 20:
        stores[c] = {'name': c, 'brand': top, 'open': None, 'm': {}, 'costs': None}
        unmatched.append(c)
if unmatched:
    warn.append('No MIS costs for: %s. They show gross only (no CM2) until added to the MIS.' % ', '.join(unmatched))

for o in orders.values():
    o['k'] = canon(o['s'])
O = [o for o in orders.values() if o['k'] in stores]

# phones: shared/dummy numbers = billed on more than 15 different days
pb = collections.defaultdict(set)
for o in O:
    if o['v'] > 0 and len(o['ph']) == 10 and o['ph'][0] in '6789':
        pb[o['ph']].add(o['d'])
shared = {p for p, ds in pb.items() if len(ds) > 15}
first = {p: min(ds) for p, ds in pb.items()}


def is_rep(o):
    p = o['ph']
    return p in first and p not in shared and first[p] < o['d']


# POS gross by store x month, store x day
pos_m = collections.defaultdict(float)
day = collections.defaultdict(lambda: collections.defaultdict(float))
bills_day = collections.defaultdict(lambda: collections.defaultdict(int))
units_day = collections.defaultdict(lambda: collections.defaultdict(float))
first_bill = {}
for o in O:
    if o['v'] <= 0:
        continue
    pos_m[(o['k'], mkey(o['d']))] += o['v']
    day[o['k']][o['d']] += o['v']
    bills_day[o['k']][o['d']] += 1
    units_day[o['k']][o['d']] += o['pb']
    first_bill[o['k']] = min(first_bill.get(o['k'], o['d']), o['d'])
for k, s in stores.items():
    if not s['open'] and k in first_bill:
        s['open'] = first_bill[k].isoformat()

# ---------------------------------------------------------------- cloud sales (source of truth for sales)
# allscents.themink.cloud/sales -> All time -> By Location -> Export Excel, once per store brand
# (All Scents, All Bling, All Shades). Files go in Downloads/cloud-sales/ (or anywhere in Downloads).
# Each location's latest file wins; locations that map to the same kiosk are added up.
MRE = re.compile(r"^([A-Z][a-z]{2})[ \-']+'?(\d{2,4})$")
CLOUD_DIR = os.path.join(DL, 'cloud-sales')


def mhdr(row):
    ks = []
    for x in row:
        mm = MRE.match(str(x).strip()) if isinstance(x, str) else None
        ks.append(mkey(x) if hasattr(x, 'month') else '%s-%s' % (mm.group(1), mm.group(2)[-2:]) if mm and mm.group(1) in MON else None)
    return ks


cand = ([args.site] if args.site else []) + glob.glob(os.path.join(CLOUD_DIR, '*.xlsx')) + glob.glob(os.path.join(DL, 'AllScents_Sales_location_*.xlsx'))
cloud_loc, cloud_lb, cloud_files = {}, {}, []   # location -> {month: value}; (location, brand) -> {month: value}
for f in sorted(set(cand), key=os.path.getmtime):
    try:
        wb_ = openpyxl.load_workbook(f, read_only=True, data_only=True)
    except Exception:
        continue
    if 'Location Summary' not in wb_.sheetnames:
        continue
    rows_ = list(wb_['Location Summary'].iter_rows(values_only=True))
    h_ = next((r for r in rows_ if r and len(r) > 1 and r[1] == 'Location'), None)
    if not h_:
        continue
    ks = mhdr(h_)
    got = 0
    for r in rows_[rows_.index(h_) + 1:]:
        if not r or not r[1] or str(r[1]).strip().upper() == 'TOTAL':
            continue
        cloud_loc[str(r[1]).strip()] = {k: num(r[n]) for n, k in enumerate(ks) if k and n < len(r)}
        got += 1
    if 'Store x Brand' in wb_.sheetnames:
        sb = list(wb_['Store x Brand'].iter_rows(values_only=True))
        if len(sb) > 2:
            brands_, lastb = [], None
            for x in sb[0]:
                lastb = x if x not in (None, '') else lastb
                brands_.append(lastb)
            ks2 = mhdr(sb[1])
            for r in sb[2:]:
                if not r or not r[0] or str(r[0]).strip().lower() == 'total':
                    continue
                for n, k in enumerate(ks2):
                    if k and n < len(r) and brands_[n] and brands_[n] != 'Total':
                        cloud_lb.setdefault((str(r[0]).strip(), mix_brand({'Brand Name': brands_[n], 'Product Category': ''})), {})[k] = num(r[n])
    if got:
        cloud_files.append(f)
site = collections.defaultdict(float)   # (kiosk, month) -> cloud gross
for loc, ms in cloud_loc.items():
    c = canon(loc)
    if c in stores:
        for k, v in ms.items():
            site[(c, k)] += v
site_f = cloud_files[-1] if cloud_files else None
if not cloud_files:
    warn.append('No cloud sales export found, so sales come from the POS export. Export By Location (All time) from allscents.themink.cloud/sales for each store brand into Downloads/cloud-sales.')
else:
    covered = {stores[k]['brand'] for (k, _) in site}
    miss = [b for b in CFG['brands'] if b not in covered]
    if miss:
        warn.append('Cloud sales export missing for: %s. Those kiosks use the POS export.' % ', '.join(miss))

# ---------------------------------------------------------------- month grid
cur = pos_end
months = []
d = kdate(mis_months[0])
while d <= dt.date(cur.year, cur.month, 1):
    months.append(mkey(d))
    d = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1)
cur_key = mkey(cur)
days_in_cur = calendar.monthrange(cur.year, cur.month)[1]
cur_days = last_full_day.day if mkey(last_full_day) == cur_key else 0
# Running month: if the cloud export is newer than the POS file, its month-to-date is the sales number.
# Days counted = full days before the export date (bills keyed on the export day itself ride along).
cloud_dt = dt.datetime.fromtimestamp(max(os.path.getmtime(f) for f in cloud_files)) if cloud_files else None
cloud_mtd = bool(cloud_dt and (cloud_dt.date() - dt.timedelta(days=1)) > last_full_day
                 and mkey(cloud_dt.date() - dt.timedelta(days=1)) == cur_key)
if cloud_mtd:
    cur_days = (cloud_dt.date() - dt.timedelta(days=1)).day
# Sales come from the cloud (allscents.themink.cloud/sales), else the POS export; the MIS only gives costs.
# MIS gross is kept as 'misg' for the cross-check. Months before the POS starts keep the MIS gross.
pos_from = mkey(min(o['d'] for o in O))
for s_ in stores.values():
    for k, e in s_['m'].items():
        if k == cur_key:
            continue
        if (s_['name'], k) in site:   # the cloud has this kiosk: its number wins, every closed month, even 0
            g, src_ = site[(s_['name'], k)], 'Cloud'
        elif kdate(k) > kdate(pos_from):
            g, src_ = pos_m.get((s_['name'], k), 0), 'POS'
        else:
            continue
        if g > 0 or src_ == 'Cloud':
            e['misg'] = e['v'][0]; e['v'][0] = round(g); e['src'] = src_
for s in stores.values():
    known = sorted(s['m'], key=kdate)
    base = s['m'][known[-1]]['v'][1:] if known else None
    for k in months:
        if k in s['m'] and s['m'][k]['v'][0] > 0:
            continue
        g = site.get((s['name'], k)) or pos_m.get((s['name'], k), 0)
        if k == cur_key and cur_days and cloud_mtd:  # MTD from the cloud export
            g = site.get((s['name'], k), 0)
        elif k == cur_key and cur_days:  # MTD: gross through last full day only
            g = sum(v for dd, v in day[s['name']].items() if dd.year == cur.year and dd.month == cur.month and dd <= last_full_day)
        elif k == cur_key:
            continue
        if g <= 0:
            continue
        plan = s.get('plan', {}).get(k)
        costs = plan or base
        src = 'Cloud' if site.get((s['name'], k)) and (k != cur_key or cloud_mtd) else 'POS'
        e = {'v': [round(g)] + (costs or [0] * 5), 'src': src}
        if not plan:
            e['est'] = 1
        if costs is None:
            e['nocost'] = 1
        if k == cur_key:
            e['mtd'] = cur_days
            e['v'] = [e['v'][0]] + [round(x * cur_days / days_in_cur) for x in e['v'][1:]]
        s['m'][k] = e

nocost = sorted(s['name'] for s in stores.values() if any(e.get('nocost') for e in s['m'].values()) and s['name'] not in unmatched)
if nocost:
    warn.append('No costs in the MIS yet for: %s. Gross shows, CM2 does not.' % ', '.join(nocost))

# ---------------------------------------------------------------- counter metrics, last 3 complete months
full =[k for k in months if kdate(k) < dt.date(last_full_day.year, last_full_day.month, 1)][-3:]
W = set(full)
st = collections.defaultdict(collections.Counter)
days_seen = collections.defaultdict(set)
for o in O:
    if mkey(o['d']) not in W:
        continue
    c = st[o['k']]
    if o['v'] <= 0:
        if o['free'] > 0:
            c['free_unpaid'] += o['free']
        continue
    days_seen[o['k']].add(o['d'])
    c['bills'] += 1; c['gross'] += o['v']; c['mrp'] += o['mrp']; c['pb'] += o['pb']; c['free_paid'] += o['free']
    for b, v in o['brand'].items():
        c['b_' + b] += v
    if o['v'] >= 2000:
        c['b2k'] += 1
        c['b2k_gift'] += o['free'] > 0
    if len(o['ph']) == 10 and o['ph'][0] in '6789' and o['ph'] not in shared:
        c['ph'] += 1
        c['rep'] += is_rep(o)
win_start, win_end = kdate(full[0]), kdate(full[-1]).replace(day=calendar.monthrange(kdate(full[-1]).year, kdate(full[-1]).month)[1])
for k, s in stores.items():
    c = st.get(k)
    if not c or c['bills'] < 30:
        s['pos'] = None
        continue
    g = c['gross']
    o_ = dt.date.fromisoformat(s['open']) if s['open'] else win_start
    possible = max(1, (win_end - max(o_, win_start)).days + 1)
    s['pos'] = dict(bills=c['bills'], gross=round(g), days=len(days_seen[k]), possible=possible,
                    bpd=round(c['bills'] / possible, 1), aov=round(g / c['bills']),
                    oud=round(100 * c['b_Oud Legacy'] / g, 1), bbb=round(100 * c['b_Bla Bli Blu'] / g, 1),
                    zero=round(100 * (c['free_unpaid'] + c['free_paid']) / max(c['pb'], 1), 1),
                    gift=round(100 * c['b2k_gift'] / c['b2k']) if c['b2k'] else None,
                    phone=round(100 * c['ph'] / c['bills']), rep=round(100 * c['rep'] / max(c['ph'], 1), 1))

# ---------------------------------------------------------------- weekly view
end = last_full_day
wk = [end - dt.timedelta(days=i) for i in range(7)]
pw = [end - dt.timedelta(days=i) for i in range(7, 14)]
four = [end - dt.timedelta(days=i) for i in range(7, 35)]


def agg(ds, keys=None):
    ds = set(ds)
    g = b = rep = ph = 0
    for o in O:
        if o['d'] in ds and o['v'] > 0 and (keys is None or o['k'] in keys):
            g += o['v']; b += 1
            if len(o['ph']) == 10 and o['ph'][0] in '6789' and o['ph'] not in shared:
                ph += 1; rep += is_rep(o)
    return {'g': round(g), 'b': b, 'aov': round(g / b) if b else 0, 'rep': round(100 * rep / ph, 1) if ph else None}


lfl = {k for k in stores if sum(day[k].get(x, 0) for x in pw) > 0 and sum(day[k].get(x, 0) for x in wk) > 0
       and first_bill.get(k, end) <= end - dt.timedelta(days=28)}
week = {'start': wk[-1].isoformat(), 'end': end.isoformat(), 'this': agg(wk), 'prior': agg(pw),
        'avg4': {k: round(v / 4) for k, v in agg(four).items() if k in ('g', 'b')},
        'lfl_n': len(lfl), 'lfl_this': agg(wk, lfl)['g'], 'lfl_prior': agg(pw, lfl)['g'],
        'dates': [x.isoformat() for x in sorted(set(wk) | set(four))],
        'lfl': sorted(lfl)}
for s in stores.values():  # last 35 days, oldest first: gross and bills per day
    s['sd'] = [round(day[s['name']].get(x, 0)) for x in sorted(set(wk) | set(four))]
    s['sb'] = [bills_day[s['name']].get(x, 0) for x in sorted(set(wk) | set(four))]
    s['posg'] = {k: round(pos_m.get((s['name'], k), 0)) for k in full}

# ---------------------------------------------------------------- daily history (any date range on the page)
d0 = min(first_bill.values())
ndays = (end - d0).days + 1
alld = [d0 + dt.timedelta(days=i) for i in range(ndays)]
for s in stores.values():
    k = s['name']
    s['dg'] = [round(day[k].get(x, 0)) for x in alld]
    s['db'] = [bills_day[k].get(x, 0) for x in alld]
    s['du'] = [round(units_day[k].get(x, 0)) for x in alld]

# ---------------------------------------------------------------- kiosk master (sq ft, ASM, city, region)
KM = os.path.join(HERE, 'kiosk_master.xlsx')
KM_COLS = ['Kiosk', 'Brand', 'POS login', 'City', 'Region', 'ASM', 'Sq ft', 'Opened', 'Notes', 'Fit-out cost (₹)']
inv_alias = {v: k for k, v in alias.items()}
km = {}
if os.path.exists(KM):
    for r in list(openpyxl.load_workbook(KM, read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True))[1:]:
        if r and r[0]:
            km[str(r[0]).strip()] = dict(zip(KM_COLS, list(r) + [None] * 10))
missing = [s for s in stores.values() if s['name'] not in km]
if missing:
    try:
        from openpyxl.styles import Font, PatternFill
        wbk = openpyxl.load_workbook(KM) if os.path.exists(KM) else openpyxl.Workbook()
        ws = wbk.worksheets[0]
        if ws.max_row <= 1 and not ws['A1'].value:
            ws.title = 'Kiosks'
            ws.append(KM_COLS)
            for c in ws[1]:
                c.font = Font(bold=True)
            for col, w in zip('ABCDEFGHI', (38, 12, 34, 16, 16, 18, 9, 12, 40)):
                ws.column_dimensions[col].width = w
            ws.freeze_panes = 'A2'
        for s in sorted(missing, key=lambda x: (x['brand'], x['name'])):
            cr = CFG['city'].get(s['name'], '|').split('|')
            ws.append([s['name'], s['brand'], inv_alias.get(s['name'], s['name']), cr[0] if cr[0] != '?' else None,
                       cr[1] if cr[1] != 'Unmapped' else None, None, None, s['open'], None])
            for c in ws[ws.max_row][5:7]:
                c.fill = PatternFill('solid', fgColor='FFF2CC')
            km[s['name']] = {'Kiosk': s['name']}
        wbk.save(KM)
        warn.append('Added %d kiosk(s) to pipeline/kiosk_master.xlsx. Fill in ASM and Sq ft there.' % len(missing))
    except PermissionError:
        warn.append('kiosk_master.xlsx is open in Excel, so new kiosks were not added. Close it and refresh.')

# ---------------------------------------------------------------- output
for s in stores.values():
    s['city'], s['region'] = CFG['city'].get(s['name'], '?|Unmapped').split('|')
    row = km.get(s['name'], {})
    if row.get('City'):
        s['city'] = str(row['City']).strip()
    if row.get('Region'):
        s['region'] = str(row['Region']).strip()
    s['asm'] = str(row['ASM']).strip() if row.get('ASM') else None
    s['sqft'] = num(row.get('Sq ft')) or None
    s['capex'] = num(row.get('Fit-out cost (₹)')) or None
    s['comp'] = CFG['competitors'].get(s['name'])
    s.pop('plan', None)
    s['m'] = {k: s['m'][k] for k in months if k in s['m']}
unmapped = [s['name'] for s in stores.values() if s['region'] == 'Unmapped' and s['city'] != 'Pop-up']
nosq = [s['name'] for s in stores.values() if not s['sqft']]
noasm = [s['name'] for s in stores.values() if not s['asm']]
nocap = [s['name'] for s in stores.values() if not s.get('capex')]
if nocap:
    warn.append('Fit-out cost missing for %s, so payback is blank there. Add it in the Fit-out cost column of pipeline/kiosk_master.xlsx.' % ', '.join(sorted(nocap)))
# ---------------------------------------------------------------- product mix output
def login_kiosk(login):
    c = canon(login)
    return c if c in stores else None


lk = {lg: login_kiosk(lg) for lg in {k[0] for k in MIXB}}
bidx, kidx = {}, {s: i for i, s in enumerate(sorted(stores))}
def ix(d, x):
    if x not in d:
        d[x] = len(d)
    return d[x]
agg = collections.defaultdict(lambda: [0.0, 0.0, 0.0])
for (lg, mo, b), x in MIXB.items():
    kk = lk.get(lg)
    if kk and mo in months:
        a = agg[(kk, mo, b)]; a[0] += x[0]; a[1] += x[1]; a[2] += x[2]
mix_rows = [[kidx[k], mo, ix(bidx, b), round(x[0]), round(x[1]), round(x[2])] for (k, mo, b), x in agg.items() if abs(x[0]) >= 1]
# SKUs: keep the top 250 per store brand (by value over all months); store brand comes from the kiosk
sk = collections.defaultdict(lambda: [0.0, 0.0])
for (lg, mo, name, b), x in MIXS.items():
    kk = lk.get(lg)
    if kk and mo in months:
        a = sk[(stores[kk]['brand'], mo, name, b)]; a[0] += x[0]; a[1] += x[1]
tot = collections.defaultdict(float)
for (sb, mo, name, b), x in sk.items():
    tot[(sb, name, b)] += x[0]
keep = set()
for sb in CFG['brands']:
    keep |= set(sorted([t for t in tot if t[0] == sb], key=lambda t: -tot[t])[:250])
sidx = {}
sku_rows = [[sb, mo, ix(sidx, name), ix(bidx, b), round(x[0]), round(x[1])] for (sb, mo, name, b), x in sk.items() if (sb, name, b) in keep and abs(x[0]) >= 1]
def small(D):
    out = collections.defaultdict(float)
    for (lg, mo, c), v in D.items():
        kk = lk.get(lg)
        if kk and mo in months:
            out[(kidx[kk], mo, c)] += v
    return [[k, mo, c, round(v)] for (k, mo, c), v in out.items() if abs(v) >= 1]
mix = {'kiosks': sorted(stores), 'brands': list(bidx), 'skus': list(sidx), 'b': mix_rows, 's': sku_rows,
       'band': small(MIXP), 'bands': BANDS, 'pack': small(MIXZ),
       'packs': ['Up to 20 ml', '30 ml', '50 ml', '100 ml', 'Over 100 ml', 'Gift set / combo', 'Other'],
       'margin': CFG.get('margins', {})}

# ---------------------------------------------------------------- All Shades brand payouts
PAY_F = os.path.join(ROOT, 'all-shades', 'AllShades_Payouts.xlsx')
MG = CFG.get('margins', {})
shade_k = {k for k, st_ in stores.items() if st_['brand'] == 'All Shades'}
pay_sales = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0]))
for (lg, mo, b), x in MIXB.items():
    kk = lk.get(lg)
    if kk in shade_k and mo in months:
        y = pay_sales[b][mo]; y[0] += x[0]; y[1] += x[1]
for (loc, b), ms in cloud_lb.items():   # the cloud's value wins (units stay from the POS)
    if canon(loc) in shade_k:
        for mo, v in ms.items():
            if mo in months and mo != cur_key:
                pay_sales[b][mo][0] = v
pay_sku = collections.defaultdict(lambda: [0.0, 0.0])
for (lg, mo, name, b), x in MIXS.items():
    if lk.get(lg) in shade_k and mo in months:
        y = pay_sku[(b, mo, name)]; y[0] += x[0]; y[1] += x[1]
paid = []
if os.path.exists(PAY_F):
    try:
        for r in list(openpyxl.load_workbook(PAY_F, data_only=True).worksheets[0].iter_rows(min_row=2, max_col=7, values_only=True)):
            if r and r[1] and r[2] not in (None, ''):
                d_ = r[0].date().isoformat() if hasattr(r[0], 'date') else (str(r[0]) if r[0] else '')
                paid.append([d_, str(r[1]).strip(), num(r[2]), str(r[3] or '').strip(), str(r[4] or '').strip(), str(r[5] or '').strip(), str(r[6] or '').strip()])
    except PermissionError:
        warn.append('AllShades_Payouts.xlsx is open in Excel, so payouts were not read. Close it and refresh.')
else:
    warn.append('No payout ledger at all-shades/AllShades_Payouts.xlsx, so every payout shows as unpaid.')
unknown = sorted({x[1] for x in paid} - set(pay_sales))
if unknown:
    warn.append('Payout ledger has brand names the POS does not use: %s. Use Ted Smith or Project Shades.' % ', '.join(unknown))
payouts = {'brands': {b: {'share': round(1 - MG.get(b, MG.get('_default', .55)), 4), 'known': b in MG,
                          'months': {mo: [round(v[0]), round(v[1])] for mo, v in sorted(ms.items(), key=lambda kv: months.index(kv[0]))}}
                      for b, ms in pay_sales.items()},
           'sku': [[b, mo, n, round(v[0]), round(v[1])] for (b, mo, n), v in pay_sku.items() if abs(v[0]) >= 1],
           'paid': paid, 'ledger': 'all-shades/AllShades_Payouts.xlsx', 'basis': 'customer price incl. GST, after returns'}

# ---------------------------------------------------------------- team reports (Your team tabs)
TEAM = os.path.join(ROOT, 'my-work')


def team_file(folder, pats):
    for pat in pats:
        fs = sorted(glob.glob(os.path.join(TEAM, folder, pat)))
        if fs:
            f = fs[-1]
            txt = open(f, encoding='utf-8').read()
            txt = re.sub(r'(?<!\d)[6-9]\d{9}(?!\d)', '[number]', txt)   # never ship a phone number
            return {'file': os.path.relpath(f, ROOT).replace('\\', '/'), 'date': os.path.basename(f)[:10], 'md': txt}
    return None


team = {'ga': team_file('growth-analyst', ['*-brief.md']),
        'rm': team_file('retention-manager', ['*-index.md']),
        'ma': team_file('market-analyst', ['*-intel-report-v2.md', '*-intel-report.md']),
        'cos': team_file('captain', ['*-90-day-roadmap.md']),
        'rm_files': sorted(os.path.relpath(f, os.path.join(TEAM, 'retention-manager')).replace('\\', '/')
                           for f in glob.glob(os.path.join(TEAM, 'retention-manager', '*', '*.md')))}

data = {
    'built': dt.datetime.now().strftime('%d %b %Y, %H:%M'), 'sales_to': (cloud_dt.date() - dt.timedelta(days=1)).strftime('%d %b %Y') if cloud_mtd else None, 'sales_iso': (cloud_dt.date() - dt.timedelta(days=1)).isoformat() if cloud_mtd else None,
    'months': months, 'mis_last': mis_last, 'cur': cur_key if cur_days else None, 'cur_days': cur_days,
    'cur_days_in_month': days_in_cur, 'insight_months': full, 'week': week, 'd0': d0.isoformat(), 'dend': end.isoformat(),
    'sources': {'MIS': [os.path.basename(mis_f), fdate(mis_f), 'costs to ' + mis_last + ' (sales come from the cloud)'],
                'POS': [os.path.basename(pos_f), fdate(pos_f), 'bills to ' + pos_end.strftime('%d %b %Y')],
                'All Shades MIS': [os.path.basename(shades_f), fdate(shades_f) if os.path.exists(shades_f) else '-', 'All Shades costs'],
                'Cloud sales': [', '.join(os.path.basename(f) for f in cloud_files), fdate(site_f), 'sales by kiosk and month (allscents.themink.cloud)'] if site_f else None},
    'warn': warn, 'stores': sorted(stores.values(), key=lambda s: s['name']), 'mix': mix, 'payouts': payouts, 'team': team,
}
age = (dt.date.today() - pos_end).days
if age > 3:
    warn.append('POS data ends %s, %d days ago. Download a fresh export from the site.' % (pos_end.strftime('%d %b'), age))
if kdate(months[-1]) > kdate(mis_last):
    warn.append('Costs estimated: repeating %s MIS costs, no newer MIS file given (for %s onward).' % (mis_last, months[months.index(mis_last) + 1]))
if unmapped:
    warn.append('City unknown for: %s. Add them in pipeline/kiosk_master.xlsx.' % ', '.join(unmapped))
if nosq:
    warn.append('Sq ft missing for %d of %d kiosks, so sales per sq ft is blank. Fill the Sq ft column in pipeline/kiosk_master.xlsx.' % (len(nosq), len(stores)))
if noasm:
    warn.append('ASM missing for %d of %d kiosks. Fill the ASM column in pipeline/kiosk_master.xlsx.' % (len(noasm), len(stores)))

blob = json.dumps(data, separators=(',', ':'), ensure_ascii=False, default=str)
os.makedirs(os.path.join(GA, 'data', 'archive'), exist_ok=True)
json.dump(data, open(os.path.join(GA, 'data', 'dashboard-data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'), default=str)
tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
out = tpl.replace('/*DATA*/null', blob.replace('</', '<\\/'))
# brand logos from the decks (pipeline/brand), embedded so the page stays one file
import base64  # noqa: E402
BR = os.path.join(HERE, 'brand')
logos = {}
for k, f in (('All Scents', 'all-scents.png'), ('All Bling', 'all-bling.png'), ('All Shades', 'all-shades.png')):
    if os.path.exists(os.path.join(BR, f)):
        logos[k] = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(BR, f), 'rb').read()).decode()
out = out.replace('/*LOGOS*/null', json.dumps(logos))
mink_svg = 'MINK'
if os.path.exists(os.path.join(BR, 'mink.svg')):
    mink_svg = open(os.path.join(BR, 'mink.svg'), encoding='utf-8').read()
    mink_svg = re.sub(r'<\?xml[^>]*>', '', mink_svg)
    head, rest = mink_svg.split('>', 1)
    head = re.sub(r'\s(width|height)="[^"]*"', '', head)
    mink_svg = head.replace('<svg ', '<svg role="img" aria-label="Mink Lifestyle Retail" ', 1) + '>' + rest
out = out.replace('<!--MINK-->', mink_svg)
dash = os.path.join(GA, 'dashboard.html')
if os.path.exists(dash) and not args.no_archive:
    stamp = dt.datetime.fromtimestamp(os.path.getmtime(dash)).strftime('%Y-%m-%d-%H%M')
    shutil.copy2(dash, os.path.join(GA, 'data', 'archive', stamp + '-dashboard.html'))
open(dash, 'w', encoding='utf-8').write(out)
# Netlify publish folder (repo root /site): unlisted, never indexed
site_dir = os.path.join(ROOT, 'site')
os.makedirs(site_dir, exist_ok=True)
open(os.path.join(site_dir, 'index.html'), 'w', encoding='utf-8').write(
    out.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1))
open(os.path.join(site_dir, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
open(os.path.join(site_dir, '_headers'), 'w').write('/*\n  X-Robots-Tag: noindex, nofollow\n  Referrer-Policy: no-referrer\n')

# ---------------------------------------------------------------- console summary (read by the skill)
br = collections.Counter(s['brand'] for s in stores.values())
print('Built', dash)
print('Stores:', dict(br), '| months', months[0], '->', months[-1], '| MIS to', mis_last, '| POS to', pos_end, '| site export:', os.path.basename(site_f) if site_f else 'none')
t, p = week['this'], week['prior']
print('Week %s to %s: gross %s (prior %s, %+.1f%%), bills %d (prior %d), AOV %d (prior %d), LFL %d kiosks %+.1f%%' % (
    week['start'], week['end'], t['g'], p['g'], 100 * (t['g'] / p['g'] - 1) if p['g'] else 0, t['b'], p['b'], t['aov'], p['aov'], len(lfl),
    100 * (week['lfl_this'] / week['lfl_prior'] - 1) if week['lfl_prior'] else 0))
for w in warn:
    print('WARN:', w)
