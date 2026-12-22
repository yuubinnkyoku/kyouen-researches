#!/usr/bin/env python3
# Generate outputs/prec130-e26-values.txt: all-digit prec130 values for the
# e26twentysixth kit (gamma..e26, the 14 new constants incl. the two-char
# EG(c0) and EF'(c0), the TRUE-TOP V13th(c0) (first alive at n=26=2p,
# K2802 general law 3rd verification point; K2809 predicts Lambda_25
# consumes it), G'(c0), c0).
# Mirrors prec130-e25-values.txt format (K2808).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e26twentysixth.py'),
    '/home/user/work/e26kit/e26twentysixth.py',
    'e26twentysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e26twentysixth.py not found'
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
for k in range(4, 27):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EG(c0)',       ns['LETVAL'][26]),
    ("EF'(c0)",      ns['LETDER'][25][1]),
    ('EE"(c0)',      ns['LETDER'][24][2]),
    ('ED3rd(c0)',    ns['LETDER'][23][3]),
    ('EC4th(c0)',    ns['LETDER'][22][4]),
    ('EB5th(c0)',    ns['LETDER'][21][5]),
    ('EA6th(c0)',    ns['LETDER'][20][6]),
    ('E7th(c0)',     ns['LETDER'][19][7]),
    ('J8th(c0)',     ns['LETDER'][18][8]),
    ('Z9th(c0)',     ns['LETDER'][17][9]),
    ('Y10th(c0)',    ns['LETDER'][16][10]),
    ('X11th(c0)',    ns['LETDER'][15][11]),
    ('W12th(c0)',    ns['LETDER'][14][12]),
    ('V13th(c0)',    ns['LETDER'][13][13]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e26-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e26 must match the 60-digit closed form from the main run
s = str(ns['E'][26])
assert s.startswith('5982011.70288027075935892319526730808581391754916883733'), s[:60]
# sanity: gamma/delta/G'/c0 must match the e25 kit's published prec130 values
import glob as _glob
_oldc = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'prec130-e25-values.txt'),
         '/home/user/work/e26kit/outputs-prec130-e25-values.txt']
_oldp = next((p for p in _oldc if os.path.exists(p)), None)
assert _oldp is not None, 'prec130-e25-values.txt not found'
old = {}
for line in open(_oldp):
    name, _, val = line.rstrip('\n').partition(' = ')
    old[name.strip()] = val
for nm in ('gamma', 'delta', "G'(c0)", 'c0'):
    got = str(dict(rows)[nm])
    want = old[nm]
    assert got == want, (nm, got[:40], want[:40])
print('cross-kit gamma/delta/Gp/c0 byte-exact OK')
