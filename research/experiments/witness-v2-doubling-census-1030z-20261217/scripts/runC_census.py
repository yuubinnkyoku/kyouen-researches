#!/usr/bin/env python3
"""1030z driver part C: complete witness census (q0=1..99 + Q=102..198):
v2(M), FIRSTHIT check, square-M, symmetry type cross-tab of first-achieving
classes, and ncut5min-over-classes == first consistency.

Witness sources:
  - recorded witnessM in published tables (q0 with data)
  - published M* for loophole denominators (K2561 scans) and small q0
  - computed minM for the 24 denominators without recorded witness
    (runA + runB results; M* = minM for non-loophole per K2561)
Output: work/outC-census.json
"""
import json, sys
sys.path.insert(0, '/home/user/work')
from math import isqrt, gcd
from wv2core import reps_of, classes_of, class_points, _min_span5_exact, primitive, v2, symmetry_types

t80 = json.load(open('first-table-q0-1-80.json'))
t100 = json.load(open('first-table-q0-81-100.json'))
first = {}
rec = {}
for r in t80['rows'] + t100['rows']:
    first[r['q0']] = r['first']
    if r.get('witnessM'):
        rec[r['q0']] = r['witnessM']

mw = json.load(open('minwitness-table.json'))
MSTAR = {s['q0']: s['Mstar'] for s in mw['scans']}       # loopholes 9,21,25,41,46,47,53,63
MSTAR[1] = 5
MSTAR[2] = 10
outA = json.load(open('outA-minM.json'))
COMPUTED = {int(q): d['minM'] for q, d in outA['minM'].items()}
COMPUTED[38] = 320450  # runB doubling scan (2*minM(19), doubling-minimality holds)

even = json.load(open('first-even-table.json'))
EVENBAND = {r['Q']: r for r in even}

def factor_odd_part(n):
    """Return (v2, sorted prime factors of odd part) for the FIRSTHIT check."""
    m = n
    v = 0
    while m % 2 == 0:
        v += 1
        m //= 2
    fs = []
    d = 3
    while d * d <= m:
        while m % d == 0:
            fs.append(d)
            m //= d
        d += 2
    if m > 1:
        fs.append(m)
    return v, fs

def is_square(n):
    r = isqrt(n)
    return r * r == n

def analyze(q0, M, f, source):
    reps = reps_of(M)
    best_n = None
    achievers = []
    for rho, rl in classes_of(M, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            pts = class_points(rl, q0)
            s = _min_span5_exact(pts)
            if s is None:
                continue
            n = s + 1
            if best_n is None or n < best_n:
                best_n = n
            if n == f:
                c = ((-rho[0]) % q0, (-rho[1]) % q0)
                achievers.append({
                    'rho': list(rho), 'centerClass': list(c), 'size': len(rl),
                    'types': symmetry_types(c, q0),
                })
    vv, fs = factor_odd_part(M)
    firsthit = all(p % 4 == 1 for p in fs)
    return {
        'q0': q0, 'M': M, 'first': f, 'source': source,
        'v2': v2(M), 'firsthit': firsthit, 'squareM': is_square(M),
        'ncut5minOverClasses': best_n,
        'ncut5minEqualsFirst': best_n == f,
        'achieverClasses': achievers,
    }

rows = []
for q0 in range(1, 100):
    f = first[q0]
    if q0 in rec:
        for M in rec[q0]:
            rows.append(analyze(q0, M, f, 'recorded'))
    elif q0 in COMPUTED:
        rows.append(analyze(q0, COMPUTED[q0], f, 'computed-minM'))
    elif q0 in MSTAR:
        rows.append(analyze(q0, MSTAR[q0], f, 'Mstar-published'))
    else:
        rows.append({'q0': q0, 'error': 'no witness source'})

for Q, r in sorted(EVENBAND.items()):
    rows.append(analyze(Q, r['winM'], r['first'], 'even-band-K2575'))

json.dump(rows, open('outC-census.json', 'w'), indent=1, sort_keys=True)

# summary
summ = {'n': len(rows), 'errors': [r['q0'] for r in rows if 'error' in r],
        'ncut5minMismatch': [r['q0'] for r in rows if 'error' not in r and not r['ncut5minEqualsFirst']],
        'byDenomClass': {}}
buckets = {'odd': [], 'mod4_2': [], 'mod4_0': []}
for r in rows:
    if 'error' in r:
        continue
    q0 = r['q0']
    if q0 % 2 == 1:
        buckets['odd'].append(r)
    elif q0 % 4 == 2:
        buckets['mod4_2'].append(r)
    else:
        buckets['mod4_0'].append(r)
for name, rs in buckets.items():
    summ['byDenomClass'][name] = {
        'n': len(rs),
        'v2Dist': {},
        'allFirsthit': all(r['firsthit'] for r in rs),
        'squares': [r['q0'] for r in rs if r['squareM']],
        'v2NotExpected': [ (r['q0'], r['M'], r['v2']) for r in rs
                          if (name == 'odd' and r['v2'] != 0)
                          or (name == 'mod4_0' and r['v2'] != 0)
                          or (name == 'mod4_2' and r['v2'] != 1) ],
    }
    vd = summ['byDenomClass'][name]['v2Dist']
    for r in rs:
        vd[str(r['v2'])] = vd.get(str(r['v2']), 0) + 1

# type cross-tab for even denominators, split by v2
tt = {'v0_types': {}, 'v1_types': {}}
for r in rows:
    if 'error' in r or r['q0'] % 2 == 0:
        continue
for r in rows:
    if 'error' in r or r['q0'] % 2 != 0:
        continue
    key = 'v0_types' if r['v2'] == 0 else 'v1_types'
    for a in r['achieverClasses']:
        t = '+'.join(a['types']) if a['types'] else 'ASYM'
        tt[key][t] = tt[key].get(t, 0) + 1
summ['evenTypeCrossTab'] = tt
# odd denominators type distribution too
to = {}
for r in rows:
    if 'error' in r or r['q0'] % 2 != 1:
        continue
    for a in r['achieverClasses']:
        t = '+'.join(a['types']) if a['types'] else 'ASYM'
        to[t] = to.get(t, 0) + 1
summ['oddTypeCrossTab'] = to
json.dump(summ, open('outC-summary.json', 'w'), indent=1, sort_keys=True)
print(json.dumps(summ, indent=1))
