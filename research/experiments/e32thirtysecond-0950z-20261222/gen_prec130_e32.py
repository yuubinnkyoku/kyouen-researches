#!/usr/bin/env python3
# Generate outputs/prec130-e32-values.txt: all-digit prec130 values for the
# e32thirtysecond kit (gamma..e32, the 17 new constants incl. the two-char
# EM(c0) and EL'(c0)/EK''(c0), the TRUE TOP Y16th(c0) FIRST ALIVE at
# n=32=2p (K2802 general law 6th verification point, denominator
# 16! = 20922789888000), the first two-item consumption X15th(c0) THIRD
# time (multisets (1^14,3),(1^13,2^2); the TRUE TOP X15th was first
# alive at n=30=2p), G'(c0), c0).
# Mirrors prec130-e31-values.txt format (the e31 kit, K2820).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e32thirtysecond.py'),
    '/home/user/work/e32regen/e32thirtysecond.py',
    'e32thirtysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e32thirtysecond.py not found'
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
for k in range(4, 33):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EM(c0)',       ns['LETVAL'][32]),
    ("EL'(c0)",      ns['LETDER'][31][1]),
    ("EK''(c0)",     ns['LETDER'][30][2]),
    ('EJ3rd(c0)',    ns['LETDER'][29][3]),
    ('EI4th(c0)',    ns['LETDER'][28][4]),
    ('EH5th(c0)',    ns['LETDER'][27][5]),
    ('EG6th(c0)',    ns['LETDER'][26][6]),
    ('EF7th(c0)',    ns['LETDER'][25][7]),
    ('EE8th(c0)',    ns['LETDER'][24][8]),
    ('ED9th(c0)',    ns['LETDER'][23][9]),
    ('EC10th(c0)',   ns['LETDER'][22][10]),
    ('EB11th(c0)',   ns['LETDER'][21][11]),
    ('EA12th(c0)',   ns['LETDER'][20][12]),
    ('E13th(c0)',    ns['LETDER'][19][13]),
    ('J14th(c0)',    ns['LETDER'][18][14]),
    ('Z15th(c0)',    ns['LETDER'][17][15]),
    ('Y16th(c0)',    ns['LETDER'][16][16]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e32-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e32 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e32-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e32-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e32-run1.txt'),
           '/home/user/work/e32regen/out-e32-run1.txt'):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e32 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e32 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e32-run1.txt'
s = str(ns['E'][32])
assert s.startswith(_sum), (s[:70], _sum)
print('e32 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e31 prec130 file (the e31 kit,
# K2820, prec130-e31-values.txt) must reproduce byte-exact under the e32
# module at prec130 (gamma..e31, the 17 e31-new constants, G'(c0), c0).
_e31p = None
for _p in (os.path.join(_HERE, 'prec130-e31-values.txt'),
           os.path.join(_HERE, 'out-prec130-e31-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e31-values.txt'),
           '/home/user/work/e32regen/outputs/prec130-e31-values.txt'):
    if os.path.exists(_p):
        _e31p = _p
        break
assert _e31p is not None, 'prec130-e31-values.txt not found'
old = {}
for line in open(_e31p):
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
      'published e31 rows reproduce (the e31 kit, K2820)')
