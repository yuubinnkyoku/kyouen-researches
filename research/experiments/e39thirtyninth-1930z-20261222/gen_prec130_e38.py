#!/usr/bin/env python3
# Generate outputs/prec130-e38-values.txt: all-digit prec130 values for the
# e38thirtyeighth kit (gamma..e38, the 20 new constants incl. the two-char
# ES(c0), ER'(c0), EQ''(c0), the EP3rd(c0)..EA18th(c0) new derivative
# column, the EA18th(c0) FIRST SURVIVAL of a two-char EIGHTEENTH
# derivative (EA deg 20 -- a new record), and the E19th(c0) TRUE TOP
# first alive at n=38=2p (denominator 19! = 121645100408832000, the
# K2802 general law 9th verification point)), G'(c0), c0).  J18th(c0)
# is NOT a new constant at n=38 (3rd time, published at n=36) and is
# cross-checked below via the byte-exact e37 wall.
# Mirrors prec130-e37-values.txt format (the e37 kit, K2835).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e38thirtyeighth.py'),
    '/home/user/work/e38kit/e38thirtyeighth.py',
    'e38thirtyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e38thirtyeighth.py not found'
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
for k in range(4, 39):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('ES(c0)',       ns['LETVAL'][38]),
    ("ER'(c0)",      ns['LETDER'][37][1]),
    ("EQ''(c0)",     ns['LETDER'][36][2]),
    ('EP3rd(c0)',    ns['LETDER'][35][3]),
    ('EO4th(c0)',    ns['LETDER'][34][4]),
    ('EN5th(c0)',    ns['LETDER'][33][5]),
    ('EM6th(c0)',    ns['LETDER'][32][6]),
    ('EL7th(c0)',    ns['LETDER'][31][7]),
    ('EK8th(c0)',    ns['LETDER'][30][8]),
    ('EJ9th(c0)',    ns['LETDER'][29][9]),
    ('EI10th(c0)',   ns['LETDER'][28][10]),
    ('EH11th(c0)',   ns['LETDER'][27][11]),
    ('EG12th(c0)',   ns['LETDER'][26][12]),
    ('EF13th(c0)',   ns['LETDER'][25][13]),
    ('EE14th(c0)',   ns['LETDER'][24][14]),
    ('ED15th(c0)',   ns['LETDER'][23][15]),
    ('EC16th(c0)',   ns['LETDER'][22][16]),
    ('EB17th(c0)',   ns['LETDER'][21][17]),
    ('EA18th(c0)',   ns['LETDER'][20][18]),
    ('E19th(c0)',    ns['LETDER'][19][19]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e38-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e38 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e38-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e38-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e38-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e38 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e38 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e38-run1.txt'
s = str(ns['E'][38])
assert s.startswith(_sum), (s[:70], _sum)
print('e38 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e37 prec130 file (the e37 kit,
# K2835, prec130-e37-values.txt, 57 rows) must reproduce byte-exact under
# the e38 module at prec130 (gamma..e37, the 19 n=37 constants incl. the
# two-char ER(c0), EQ'(c0), EP''(c0), the EA17th(c0), E18th(c0),
# G'(c0), c0): the NMAX=38 extension wall.
_e37p = None
for _p in (os.path.join(_HERE, 'prec130-e37-values.txt'),
           os.path.join(_HERE, 'out-prec130-e37-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e37-values.txt')):
    if os.path.exists(_p):
        _e37p = _p
        break
assert _e37p is not None, 'prec130-e37-values.txt not found'
old = {}
for line in open(_e37p):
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
      'published e37 rows reproduce (the e37 kit, K2835)')
