#!/usr/bin/env python3
# Generate outputs/prec130-e29-values.txt: all-digit prec130 values for the
# e29twentyninth kit (gamma..e29, the 15 new constants incl. the two-char
# EJ(c0) and EI'(c0), the pre-top X14th(c0) (X deg 14: pre-top #3; the true
# top X15th(c0) first becomes alive at n=30=2p), G'(c0), c0).
# Mirrors prec130-e28-values.txt format (K2814).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e29twentyninth.py'),
    '/home/user/work/e29kit/e29twentyninth.py',
    'e29twentyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e29twentyninth.py not found'
src = SRC.replace("if __name__ == '__main__':\n    main()", "")
src = (src.replace('getcontext().prec = 62', 'getcontext().prec = 130')
           .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
           .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(src, ns)

rows = [
    ('gamma',        ns['GAMMA']),
    ('delta',        ns['DELTA']),
]
for k in range(4, 30):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EJ(c0)',       ns['LETVAL'][29]),
    ("EI'(c0)",      ns['LETDER'][28][1]),
    ("EH''(c0)",     ns['LETDER'][27][2]),
    ('EG3rd(c0)',    ns['LETDER'][26][3]),
    ('EF4th(c0)',    ns['LETDER'][25][4]),
    ('EE5th(c0)',    ns['LETDER'][24][5]),
    ('ED6th(c0)',    ns['LETDER'][23][6]),
    ('EC7th(c0)',    ns['LETDER'][22][7]),
    ('EB8th(c0)',    ns['LETDER'][21][8]),
    ('EA9th(c0)',    ns['LETDER'][20][9]),
    ('E10th(c0)',    ns['LETDER'][19][10]),
    ('J11th(c0)',    ns['LETDER'][18][11]),
    ('Z12th(c0)',    ns['LETDER'][17][12]),
    ('Y13th(c0)',    ns['LETDER'][16][13]),
    ('X14th(c0)',    ns['LETDER'][15][14]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e29-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e29 must match the 60-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e29-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e29-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e29-run1.txt'),
           '/home/user/work/e29kit/out-e29-run1.txt'):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e29 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e29 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e29-run1.txt'
s = str(ns['E'][29])
assert s.startswith(_sum), (s[:70], _sum)
print('e29 prefix-60 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e28 prec130 file (K2814,
# out-prec130-e28-values.txt) must reproduce byte-exact under the e29
# module at prec130 (gamma..e28, the 15 e28-new constants, G'(c0), c0).
_e28p = None
for _p in (os.path.join(_HERE, 'prec130-e28-values.txt'),
           os.path.join(_HERE, 'out-prec130-e28-values.txt'),
           '/home/user/work/e29kit/out-prec130-e28-values.txt'):
    if os.path.exists(_p):
        _e28p = _p
        break
assert _e28p is not None, 'out-prec130-e28-values.txt not found'
old = {}
for line in open(_e28p):
    name, _, val = line.rstrip('\n').partition(' = ')
    old[name.strip()] = val
def _resolve(nm):
    if nm == 'gamma':
        return str(ns['GAMMA'])
    if nm == 'delta':
        return str(ns['DELTA'])
    if nm.startswith('e') and nm[1:].isdigit():
        return str(ns['E'][int(nm[1:])])
    if nm == "G'(c0)":
        return str(ns['Gp'])
    if nm == 'c0':
        return str(ns['C0'])
    return str(ns['MINE'][nm])

_nmatch = 0
for nm, want in old.items():
    got = _resolve(nm)
    assert got == want, (nm, got[:40], want[:40])
    _nmatch += 1
print('cross-kit byte-exact OK: all', _nmatch,
      'published e28 rows reproduce (K2814)')
