#!/usr/bin/env python3
# Generate outputs/prec130-e36-values.txt: all-digit prec130 values for the
# e36thirtysixth kit (gamma..e36, the 19 new constants incl. the two-char
# EQ(c0), EP'(c0), EO''(c0), the EA16th(c0) FIRST SURVIVAL of a two-char
# SIXTEENTH derivative (EA deg 19 -- a new record), the E17th(c0), and the
# J18th(c0) FIRST ALIVE -- the TRUE TOP first-alive point n=36=2p, the
# K2802 general law 8th verification point, denominator 18!), G'(c0),
# c0).  Z17th(c0) is NOT a new constant at n=36 (3rd time, published at
# n=34) and is cross-checked below.
# Mirrors prec130-e35-values.txt format (the e35 kit, K2829).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e36thirtysixth.py'),
    '/home/user/work/e35kit/e36thirtysixth.py',
    'e36thirtysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e36thirtysixth.py not found'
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
for k in range(4, 37):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EQ(c0)',       ns['LETVAL'][36]),
    ("EP'(c0)",      ns['LETDER'][35][1]),
    ("EO''(c0)",     ns['LETDER'][34][2]),
    ('EN3rd(c0)',    ns['LETDER'][33][3]),
    ('EM4th(c0)',    ns['LETDER'][32][4]),
    ('EL5th(c0)',    ns['LETDER'][31][5]),
    ('EK6th(c0)',    ns['LETDER'][30][6]),
    ('EJ7th(c0)',    ns['LETDER'][29][7]),
    ('EI8th(c0)',    ns['LETDER'][28][8]),
    ('EH9th(c0)',    ns['LETDER'][27][9]),
    ('EG10th(c0)',   ns['LETDER'][26][10]),
    ('EF11th(c0)',   ns['LETDER'][25][11]),
    ('EE12th(c0)',   ns['LETDER'][24][12]),
    ('ED13th(c0)',   ns['LETDER'][23][13]),
    ('EC14th(c0)',   ns['LETDER'][22][14]),
    ('EB15th(c0)',   ns['LETDER'][21][15]),
    ('EA16th(c0)',   ns['LETDER'][20][16]),
    ('E17th(c0)',    ns['LETDER'][19][17]),
    ('J18th(c0)',    ns['LETDER'][18][18]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e36-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e36 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e36-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e36-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e36-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e36 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e36 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e36-run1.txt'
s = str(ns['E'][36])
assert s.startswith(_sum), (s[:70], _sum)
print('e36 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e35 prec130 file (the e35 kit,
# K2829, prec130-e35-values.txt, 54 rows) must reproduce byte-exact under
# the e36 module at prec130 (gamma..e35, the 19 n=35 constants incl. the
# two-char EP(c0), EO'(c0) and EO''(c0), the EA15th(c0), E16th(c0),
# J17th(c0), G'(c0), c0): the NMAX=36 extension wall.
_e35p = None
for _p in (os.path.join(_HERE, 'prec130-e35-values.txt'),
           os.path.join(_HERE, 'out-prec130-e35-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e35-values.txt')):
    if os.path.exists(_p):
        _e35p = _p
        break
assert _e35p is not None, 'prec130-e35-values.txt not found'
old = {}
for line in open(_e35p):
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
      'published e35 rows reproduce (the e35 kit, K2829)')
