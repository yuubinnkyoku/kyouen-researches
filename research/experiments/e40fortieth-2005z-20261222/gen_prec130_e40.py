#!/usr/bin/env python3
# Generate outputs/prec130-e40-values.txt: all-digit prec130 values for the
# e40fortieth kit (gamma..e40, the 21 new constants incl. the two-char
# EU(c0), ET'(c0), ES''(c0), the ER3rd(c0)..EA20th(c0) new derivative
# column, and the EA20th(c0) FIRST SURVIVAL of a two-char TWENTIETH
# derivative (EA deg 20 -- a new record, the EC12th -> EB13th -> EA14th
# -> EA15th -> EA16th -> EA17th -> EA18th -> EA19th -> EA20th nine-kit
# streak), and the EB21st(c0) NON-birth at n=40 (the 2p law: the TRUE TOP
# EB21st first alive at n=42=2p, the K2802 general law 11th verification
# point, denominator 21! -- the e42 kit target)),
# G'(c0), c0).  EA19th(c0) is NOT a new constant at n=40 (2nd time,
# published at n=39) and is cross-checked below via the byte-exact
# e39 wall.
# Mirrors prec130-e39-values.txt format (the e39 kit, K2841; the same
# file is bundled in the dbg_eq39 kit, K2843).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e40fortieth.py'),
    '/home/user/work/e39kit/e40fortieth.py',
    'e40fortieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e40fortieth.py not found'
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
for k in range(4, 41):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EU(c0)',       ns['LETVAL'][40]),
    ("ET'(c0)",      ns['LETDER'][39][1]),
    ("ES''(c0)",     ns['LETDER'][38][2]),
    ('ER3rd(c0)',    ns['LETDER'][37][3]),
    ('EQ4th(c0)',    ns['LETDER'][36][4]),
    ('EP5th(c0)',    ns['LETDER'][35][5]),
    ('EO6th(c0)',    ns['LETDER'][34][6]),
    ('EN7th(c0)',    ns['LETDER'][33][7]),
    ('EM8th(c0)',    ns['LETDER'][32][8]),
    ('EL9th(c0)',    ns['LETDER'][31][9]),
    ('EK10th(c0)',   ns['LETDER'][30][10]),
    ('EJ11th(c0)',   ns['LETDER'][29][11]),
    ('EI12th(c0)',   ns['LETDER'][28][12]),
    ('EH13th(c0)',   ns['LETDER'][27][13]),
    ('EG14th(c0)',   ns['LETDER'][26][14]),
    ('EF15th(c0)',   ns['LETDER'][25][15]),
    ('EE16th(c0)',   ns['LETDER'][24][16]),
    ('ED17th(c0)',   ns['LETDER'][23][17]),
    ('EC18th(c0)',   ns['LETDER'][22][18]),
    ('EB19th(c0)',   ns['LETDER'][21][19]),
    ('EA20th(c0)',   ns['LETDER'][20][20]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e40-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e40 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e40-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e40-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e40-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e40 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e40 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e40-run1.txt'
s = str(ns['E'][40])
assert s.startswith(_sum), (s[:70], _sum)
print('e40 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e39 prec130 file (the e39 kit,
# K2841; bundled in the dbg_eq39 kit, K2843; prec130-e39-values.txt,
# 60 rows) must reproduce
# byte-exact under the e40 module at prec130 (gamma..e39, the 20 n=39
# constants incl. the two-char ET(c0), ES'(c0), ER''(c0), the E20th(c0),
# G'(c0), c0): the NMAX=40 extension wall.
_e39p = None
for _p in (os.path.join(_HERE, 'prec130-e39-values.txt'),
           os.path.join(_HERE, 'out-prec130-e39-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e39-values.txt')):
    if os.path.exists(_p):
        _e39p = _p
        break
assert _e39p is not None, 'prec130-e39-values.txt not found'
old = {}
for line in open(_e39p):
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
      'published e39 rows reproduce (the e39 kit, K2841)')
