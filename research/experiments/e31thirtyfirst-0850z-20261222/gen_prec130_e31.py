#!/usr/bin/env python3
# Generate outputs/prec130-e31-values.txt: all-digit prec130 values for the
# e31thirtyfirst kit (gamma..e31, the 16 new constants incl. the two-char
# EL(c0) and EK'(c0), the pre-top #4 Y15th(c0) (Y deg 16: the TRUE TOP
# Y16th is first alive at n=32=2p, K2802 general law 6th verification
# point), the first NON-first-alive consumption X15th(c0) SECOND time
# (multiset (1^14,2); the TRUE TOP X15th was first alive at n=30=2p),
# G'(c0), c0).
# Mirrors prec130-e30-values.txt format (the e30 kit, K2818).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e31thirtyfirst.py'),
    '/home/user/work/e31kit/e31thirtyfirst.py',
    'e31thirtyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e31thirtyfirst.py not found'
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
for k in range(4, 32):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EL(c0)',       ns['LETVAL'][31]),
    ("EK'(c0)",      ns['LETDER'][30][1]),
    ("EJ''(c0)",     ns['LETDER'][29][2]),
    ('EI3rd(c0)',    ns['LETDER'][28][3]),
    ('EH4th(c0)',    ns['LETDER'][27][4]),
    ('EG5th(c0)',    ns['LETDER'][26][5]),
    ('EF6th(c0)',    ns['LETDER'][25][6]),
    ('EE7th(c0)',    ns['LETDER'][24][7]),
    ('ED8th(c0)',    ns['LETDER'][23][8]),
    ('EC9th(c0)',    ns['LETDER'][22][9]),
    ('EB10th(c0)',   ns['LETDER'][21][10]),
    ('EA11th(c0)',   ns['LETDER'][20][11]),
    ('E12th(c0)',    ns['LETDER'][19][12]),
    ('J13th(c0)',    ns['LETDER'][18][13]),
    ('Z14th(c0)',    ns['LETDER'][17][14]),
    ('Y15th(c0)',    ns['LETDER'][16][15]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e31-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e31 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e31-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e31-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e31-run1.txt'),
           '/home/user/work/e31kit/out-e31-run1.txt'):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e31 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e31 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e31-run1.txt'
s = str(ns['E'][31])
assert s.startswith(_sum), (s[:70], _sum)
print('e31 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e30 prec130 file (the e30 kit,
# K2818, prec130-e30-values.txt) must reproduce byte-exact under the e31
# module at prec130 (gamma..e30, the 16 e30-new constants, G'(c0), c0).
_e30p = None
for _p in (os.path.join(_HERE, 'prec130-e30-values.txt'),
           os.path.join(_HERE, 'out-prec130-e30-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e30-values.txt'),
           '/home/user/work/e31kit/outputs/prec130-e30-values.txt'):
    if os.path.exists(_p):
        _e30p = _p
        break
assert _e30p is not None, 'prec130-e30-values.txt not found'
old = {}
for line in open(_e30p):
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
      'published e30 rows reproduce (the e30 kit, K2818)')
