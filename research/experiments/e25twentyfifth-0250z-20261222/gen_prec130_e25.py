#!/usr/bin/env python3
# Generate outputs/prec130-e25-values.txt: all-digit prec130 values for the
# e25twentyfifth kit (gamma..e25, the 13 new constants incl. the two-letter
# EF(c0) and EE'(c0), the pre-top V12th(c0) (V13th top only at n=26=2p),
# G'(c0), c0).
# Mirrors prec130-e24-values.txt format (K2806/K2808).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e25twentyfifth.py'),
    '/home/user/work/e25kit/e25twentyfifth.py',
    'e25twentyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e25twentyfifth.py not found'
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
for k in range(4, 26):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EF(c0)',       ns['LETVAL'][25]),
    ("EE'(c0)",      ns['LETDER'][24][1]),
    ('ED"(c0)',      ns['LETDER'][23][2]),
    ('EC3rd(c0)',    ns['LETDER'][22][3]),
    ('EB4th(c0)',    ns['LETDER'][21][4]),
    ('EA5th(c0)',    ns['LETDER'][20][5]),
    ('E6th(c0)',     ns['LETDER'][19][6]),
    ('J7th(c0)',     ns['LETDER'][18][7]),
    ('Z8th(c0)',     ns['LETDER'][17][8]),
    ('Y9th(c0)',     ns['LETDER'][16][9]),
    ('X10th(c0)',    ns['LETDER'][15][10]),
    ('W11th(c0)',    ns['LETDER'][14][11]),
    ('V12th(c0)',    ns['LETDER'][13][12]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e25-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e25 must match the 60-digit closed form from the main run
s = str(ns['E'][25])
assert s.startswith('-2826779.2507586860842141271987276733161743715347577040542'), s[:60]
# sanity: gamma/delta/G'/c0 must match the e24 kit's published prec130 values
old = {}
for line in open('/home/user/work/e25kit/prec130-e24-values.txt'):
    name, _, val = line.rstrip('\n').partition(' = ')
    old[name.strip()] = val
for nm in ('gamma', 'delta', "G'(c0)", 'c0'):
    got = str(dict(rows)[nm])
    want = old[nm]
    assert got == want, (nm, got[:40], want[:40])
print('cross-kit gamma/delta/Gp/c0 byte-exact OK')
