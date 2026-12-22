#!/usr/bin/env python3
# Generate outputs/prec130-e37-values.txt: all-digit prec130 values for the
# e37thirtyseventh kit (gamma..e37, the 19 new constants incl. the two-char
# ER(c0), EQ'(c0), EP''(c0), the EO3rd(c0)..EA17th(c0) new derivative
# column, the EA17th(c0) FIRST SURVIVAL of a two-char SEVENTEENTH
# derivative (EA deg 20 -- a new record), and the E18th(c0) first alive
# at n=37 (denominator 18!)), G'(c0), c0).  J18th(c0) is NOT a new
# constant at n=37 (2nd time, published at n=36) and is cross-checked
# below via the byte-exact e36 wall.
# Mirrors prec130-e36-values.txt format (the e36 kit, K2834).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e37thirtyseventh.py'),
    '/home/user/work/e37kit/e37thirtyseventh.py',
    'e37thirtyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e37thirtyseventh.py not found'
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
for k in range(4, 38):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('ER(c0)',       ns['LETVAL'][37]),
    ("EQ'(c0)",      ns['LETDER'][36][1]),
    ("EP''(c0)",     ns['LETDER'][35][2]),
    ('EO3rd(c0)',    ns['LETDER'][34][3]),
    ('EN4th(c0)',    ns['LETDER'][33][4]),
    ('EM5th(c0)',    ns['LETDER'][32][5]),
    ('EL6th(c0)',    ns['LETDER'][31][6]),
    ('EK7th(c0)',    ns['LETDER'][30][7]),
    ('EJ8th(c0)',    ns['LETDER'][29][8]),
    ('EI9th(c0)',    ns['LETDER'][28][9]),
    ('EH10th(c0)',   ns['LETDER'][27][10]),
    ('EG11th(c0)',   ns['LETDER'][26][11]),
    ('EF12th(c0)',   ns['LETDER'][25][12]),
    ('EE13th(c0)',   ns['LETDER'][24][13]),
    ('ED14th(c0)',   ns['LETDER'][23][14]),
    ('EC15th(c0)',   ns['LETDER'][22][15]),
    ('EB16th(c0)',   ns['LETDER'][21][16]),
    ('EA17th(c0)',   ns['LETDER'][20][17]),
    ('E18th(c0)',    ns['LETDER'][19][18]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e37-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e37 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e37-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e37-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e37-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e37 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e37 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e37-run1.txt'
s = str(ns['E'][37])
assert s.startswith(_sum), (s[:70], _sum)
print('e37 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e36 prec130 file (the e36 kit,
# K2834, prec130-e36-values.txt, 56 rows) must reproduce byte-exact under
# the e37 module at prec130 (gamma..e36, the 19 n=36 constants incl. the
# two-char EQ(c0), EP'(c0), EO''(c0), the EA16th(c0), E17th(c0),
# J18th(c0), G'(c0), c0): the NMAX=37 extension wall.
_e36p = None
for _p in (os.path.join(_HERE, 'prec130-e36-values.txt'),
           os.path.join(_HERE, 'out-prec130-e36-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e36-values.txt')):
    if os.path.exists(_p):
        _e36p = _p
        break
assert _e36p is not None, 'prec130-e36-values.txt not found'
old = {}
for line in open(_e36p):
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
      'published e36 rows reproduce (the e36 kit, K2834)')
