#!/usr/bin/env python3
# Generate outputs/prec130-e34-values.txt: all-digit prec130 values for the
# e34thirtyfourth kit (gamma..e34, the 18 new constants incl. the two-char
# EN'(c0) and EM''(c0), the TRUE TOP Z17th(c0) FIRST SURVIVAL at n=34=2p
# (Z deg 17, denominator 17! = 355687428096000: the K2802 general law 7th
# verification point, predicted at the e33 kit and NOW REALIZED), the
# J16th(c0) 2nd time (J deg 18, a non-first-alive consumption: the J TRUE
# TOP first-alive point is n=36=2p), G'(c0), c0).
# Mirrors prec130-e33-values.txt format (the e33 kit, K2824).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e34thirtyfourth.py'),
    '/home/user/work/e34kit/e34thirtyfourth.py',
    'e34thirtyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e34thirtyfourth.py not found'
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
for k in range(4, 35):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EO(c0)',       ns['LETVAL'][34]),
    ("EN'(c0)",      ns['LETDER'][33][1]),
    ("EM''(c0)",     ns['LETDER'][32][2]),
    ('EL3rd(c0)',    ns['LETDER'][31][3]),
    ('EK4th(c0)',    ns['LETDER'][30][4]),
    ('EJ5th(c0)',    ns['LETDER'][29][5]),
    ('EI6th(c0)',    ns['LETDER'][28][6]),
    ('EH7th(c0)',    ns['LETDER'][27][7]),
    ('EG8th(c0)',    ns['LETDER'][26][8]),
    ('EF9th(c0)',    ns['LETDER'][25][9]),
    ('EE10th(c0)',   ns['LETDER'][24][10]),
    ('ED11th(c0)',   ns['LETDER'][23][11]),
    ('EC12th(c0)',   ns['LETDER'][22][12]),
    ('EB13th(c0)',   ns['LETDER'][21][13]),
    ('EA14th(c0)',   ns['LETDER'][20][14]),
    ('E15th(c0)',    ns['LETDER'][19][15]),
    ('J16th(c0)',    ns['LETDER'][18][16]),
    ('Z17th(c0)',    ns['LETDER'][17][17]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e34-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e34 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e34-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e34-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e34-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e34 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e34 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e34-run1.txt'
s = str(ns['E'][34])
assert s.startswith(_sum), (s[:70], _sum)
print('e34 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e33 prec130 file (the e33 kit,
# K2824, prec130-e33-values.txt, 51 rows) must reproduce byte-exact under
# the e34 module at prec130 (gamma..e33, the 17 n=33 constants, G'(c0),
# c0): the NMAX=34 extension wall.
_e33p = None
for _p in (os.path.join(_HERE, 'prec130-e33-values.txt'),
           os.path.join(_HERE, 'out-prec130-e33-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e33-values.txt')):
    if os.path.exists(_p):
        _e33p = _p
        break
assert _e33p is not None, 'prec130-e33-values.txt not found'
old = {}
for line in open(_e33p):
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
      'published e33 rows reproduce (the e33 kit, K2824)')
