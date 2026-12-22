#!/usr/bin/env python3
# Generate outputs/prec130-e39-values.txt: all-digit prec130 values for the
# e39thirtyninth kit (gamma..e39, the 20 new constants incl. the two-char
# ET(c0), ES'(c0), ER''(c0), the EQ3rd(c0)..EA19th(c0) new derivative
# column, the EA19th(c0) FIRST SURVIVAL of a two-char NINETEENTH
# derivative (EA deg 20 -- a new record, the EC12th -> EB13th -> EA14th
# -> EA15th -> EA16th -> EA17th -> EA18th -> EA19th eight-kit streak),
# and the E20th(c0) NON-birth at n=39 (the 2p law: the TRUE TOP EA20th
# first alive at n=40=2p, denominator 20! = 2432902008176640000, the
# K2802 general law 10th verification point -- the e40 kit target)),
# G'(c0), c0).  E19th(c0) is NOT a new constant at n=39 (2nd time,
# published at n=38) and is cross-checked below via the byte-exact
# e38 wall.
# Mirrors prec130-e38-values.txt format (the e38 kit, K2838).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e39thirtyninth.py'),
    '/home/user/work/e39kit/e39thirtyninth.py',
    'e39thirtyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e39thirtyninth.py not found'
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
for k in range(4, 40):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('ET(c0)',       ns['LETVAL'][39]),
    ("ES'(c0)",      ns['LETDER'][38][1]),
    ("ER''(c0)",     ns['LETDER'][37][2]),
    ('EQ3rd(c0)',    ns['LETDER'][36][3]),
    ('EP4th(c0)',    ns['LETDER'][35][4]),
    ('EO5th(c0)',    ns['LETDER'][34][5]),
    ('EN6th(c0)',    ns['LETDER'][33][6]),
    ('EM7th(c0)',    ns['LETDER'][32][7]),
    ('EL8th(c0)',    ns['LETDER'][31][8]),
    ('EK9th(c0)',    ns['LETDER'][30][9]),
    ('EJ10th(c0)',   ns['LETDER'][29][10]),
    ('EI11th(c0)',   ns['LETDER'][28][11]),
    ('EH12th(c0)',   ns['LETDER'][27][12]),
    ('EG13th(c0)',   ns['LETDER'][26][13]),
    ('EF14th(c0)',   ns['LETDER'][25][14]),
    ('EE15th(c0)',   ns['LETDER'][24][15]),
    ('ED16th(c0)',   ns['LETDER'][23][16]),
    ('EC17th(c0)',   ns['LETDER'][22][17]),
    ('EB18th(c0)',   ns['LETDER'][21][18]),
    ('EA19th(c0)',   ns['LETDER'][20][19]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e39-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e39 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e39-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e39-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e39-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e39 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e39 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e39-run1.txt'
s = str(ns['E'][39])
assert s.startswith(_sum), (s[:70], _sum)
print('e39 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e38 prec130 file (the e38 kit,
# K2838, prec130-e38-values.txt, 59 rows) must reproduce byte-exact under
# the e39 module at prec130 (gamma..e38, the 20 n=38 constants incl. the
# two-char ES(c0), ER'(c0), EQ''(c0), the E19th(c0), G'(c0), c0): the
# NMAX=39 extension wall.
_e38p = None
for _p in (os.path.join(_HERE, 'prec130-e38-values.txt'),
           os.path.join(_HERE, 'out-prec130-e38-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e38-values.txt')):
    if os.path.exists(_p):
        _e38p = _p
        break
assert _e38p is not None, 'prec130-e38-values.txt not found'
old = {}
for line in open(_e38p):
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
      'published e38 rows reproduce (the e38 kit, K2838)')
