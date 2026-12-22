#!/usr/bin/env python3
# Generate outputs/prec130-e30-values.txt: all-digit prec130 values for the
# e30thirtieth kit (gamma..e30, the 16 new constants incl. the two-char
# EK(c0) and EJ'(c0), the TRUE TOP X15th(c0) (X deg 15: first alive at
# n=30=2p, K2802 general law 5th verification point -- the second letter
# after V13th whose true top is consumed at its first alive degree),
# G'(c0), c0).
# Mirrors prec130-e29-values.txt format (K2816).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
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
for k in range(4, 31):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EK(c0)',       ns['LETVAL'][30]),
    ("EJ'(c0)",      ns['LETDER'][29][1]),
    ("EI''(c0)",     ns['LETDER'][28][2]),
    ('EH3rd(c0)',    ns['LETDER'][27][3]),
    ('EG4th(c0)',    ns['LETDER'][26][4]),
    ('EF5th(c0)',    ns['LETDER'][25][5]),
    ('EE6th(c0)',    ns['LETDER'][24][6]),
    ('ED7th(c0)',    ns['LETDER'][23][7]),
    ('EC8th(c0)',    ns['LETDER'][22][8]),
    ('EB9th(c0)',    ns['LETDER'][21][9]),
    ('EA10th(c0)',   ns['LETDER'][20][10]),
    ('E11th(c0)',    ns['LETDER'][19][11]),
    ('J12th(c0)',    ns['LETDER'][18][12]),
    ('Z13th(c0)',    ns['LETDER'][17][13]),
    ('Y14th(c0)',    ns['LETDER'][16][14]),
    ('X15th(c0)',    ns['LETDER'][15][15]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e30-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e30 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e30-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e30-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e30-run1.txt'),
           '/home/user/work/e30kit/out-e30-run1.txt'):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e30 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e30 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e30-run1.txt'
s = str(ns['E'][30])
assert s.startswith(_sum), (s[:70], _sum)
print('e30 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e29 prec130 file (K2816,
# prec130-e29-values.txt) must reproduce byte-exact under the e30
# module at prec130 (gamma..e29, the 15 e29-new constants, G'(c0), c0).
_e29p = None
for _p in (os.path.join(_HERE, 'prec130-e29-values.txt'),
           os.path.join(_HERE, 'out-prec130-e29-values.txt'),
           '/home/user/work/e30kit/out-prec130-e29-values.txt'):
    if os.path.exists(_p):
        _e29p = _p
        break
assert _e29p is not None, 'prec130-e29-values.txt not found'
old = {}
for line in open(_e29p):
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
      'published e29 rows reproduce (K2816)')
