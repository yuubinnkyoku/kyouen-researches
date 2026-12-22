#!/usr/bin/env python3
# Generate outputs/prec130-e35-values.txt: all-digit prec130 values for the
# e35thirtyfifth kit (gamma..e35, the 18 new constants incl. the two-char
# EO'(c0) and EN''(c0), the EA15th(c0) FIRST SURVIVAL of a two-char
# FIFTEENTH derivative (EA deg 20 -- a new record), the J17th(c0) first
# alive (J deg 18, the top non-Z term; the J TRUE TOP first-alive point
# is n=36=2p), G'(c0), c0).  Z17th(c0) is NOT a new constant at n=35
# (2nd time, published at n=34) and is cross-checked below.
# Mirrors prec130-e34-values.txt format (the e34 kit, K2826).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e35thirtyfifth.py'),
    '/home/user/work/e35kit/e35thirtyfifth.py',
    'e35thirtyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e35thirtyfifth.py not found'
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
for k in range(4, 36):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EP(c0)',       ns['LETVAL'][35]),
    ("EO'(c0)",      ns['LETDER'][34][1]),
    ("EN''(c0)",     ns['LETDER'][33][2]),
    ('EM3rd(c0)',    ns['LETDER'][32][3]),
    ('EL4th(c0)',    ns['LETDER'][31][4]),
    ('EK5th(c0)',    ns['LETDER'][30][5]),
    ('EJ6th(c0)',    ns['LETDER'][29][6]),
    ('EI7th(c0)',    ns['LETDER'][28][7]),
    ('EH8th(c0)',    ns['LETDER'][27][8]),
    ('EG9th(c0)',    ns['LETDER'][26][9]),
    ('EF10th(c0)',   ns['LETDER'][25][10]),
    ('EE11th(c0)',   ns['LETDER'][24][11]),
    ('ED12th(c0)',   ns['LETDER'][23][12]),
    ('EC13th(c0)',   ns['LETDER'][22][13]),
    ('EB14th(c0)',   ns['LETDER'][21][14]),
    ('EA15th(c0)',   ns['LETDER'][20][15]),
    ('E16th(c0)',    ns['LETDER'][19][16]),
    ('J17th(c0)',    ns['LETDER'][18][17]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e35-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e35 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e35-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e35-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e35-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e35 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e35 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e35-run1.txt'
s = str(ns['E'][35])
assert s.startswith(_sum), (s[:70], _sum)
print('e35 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e34 prec130 file (the e34 kit,
# K2826, prec130-e34-values.txt, 53 rows) must reproduce byte-exact under
# the e35 module at prec130 (gamma..e34, the 18 n=34 constants incl. the
# Z17th(c0) 2nd-time consumption, G'(c0), c0): the NMAX=35 extension
# wall.
_e34p = None
for _p in (os.path.join(_HERE, 'prec130-e34-values.txt'),
           os.path.join(_HERE, 'out-prec130-e34-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e34-values.txt')):
    if os.path.exists(_p):
        _e34p = _p
        break
assert _e34p is not None, 'prec130-e34-values.txt not found'
old = {}
for line in open(_e34p):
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
      'published e34 rows reproduce (the e34 kit, K2826)')
