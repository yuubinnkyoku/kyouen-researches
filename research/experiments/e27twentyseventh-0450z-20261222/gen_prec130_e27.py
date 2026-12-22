#!/usr/bin/env python3
# Generate outputs/prec130-e27-values.txt: all-digit prec130 values for the
# e27twentyseventh kit (gamma..e27, the 14 new constants incl. the two-char
# EH(c0) and EG'(c0), the pre-top #2 W13th(c0) (W deg 14: the TRUE TOP
# W14th is first alive at n=28=2p, K2802 general law 4th verification
# point; K2811 predicts Lambda_26 consumes W13th), G'(c0), c0).
# Mirrors prec130-e26-values.txt format (K2810).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e27twentyseventh.py'),
    '/home/user/work/e27kit/e27twentyseventh.py',
    'e27twentyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e27twentyseventh.py not found'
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
for k in range(4, 28):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EH(c0)',       ns['LETVAL'][27]),
    ("EG'(c0)",      ns['LETDER'][26][1]),
    ('EF"(c0)',      ns['LETDER'][25][2]),
    ('EE3rd(c0)',    ns['LETDER'][24][3]),
    ('ED4th(c0)',    ns['LETDER'][23][4]),
    ('EC5th(c0)',    ns['LETDER'][22][5]),
    ('EB6th(c0)',    ns['LETDER'][21][6]),
    ('EA7th(c0)',    ns['LETDER'][20][7]),
    ('E8th(c0)',     ns['LETDER'][19][8]),
    ('J9th(c0)',     ns['LETDER'][18][9]),
    ('Z10th(c0)',    ns['LETDER'][17][10]),
    ('Y11th(c0)',    ns['LETDER'][16][11]),
    ('X12th(c0)',    ns['LETDER'][15][12]),
    ('W13th(c0)',    ns['LETDER'][14][13]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e27-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e27 must match the 60-digit closed form from the main run
# (and the 0350z NMAX=27 smoke in-run value)
s = str(ns['E'][27])
assert s.startswith('-12688810.98246032092306146601017017880694105255930348'), s[:60]
# sanity: gamma/delta/G'/c0 must match the e26 kit's published prec130 values
import glob as _glob
_oldc = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'prec130-e26-values.txt'),
         '/home/user/work/e27kit/prec130-e26-values.txt']
_oldp = next((p for p in _oldc if os.path.exists(p)), None)
assert _oldp is not None, 'prec130-e26-values.txt not found'
old = {}
for line in open(_oldp):
    name, _, val = line.rstrip('\n').partition(' = ')
    old[name.strip()] = val
for nm in ('gamma', 'delta', "G'(c0)", 'c0'):
    got = str(dict(rows)[nm])
    want = old[nm]
    assert got == want, (nm, got[:40], want[:40])
print('cross-kit gamma/delta/Gp/c0 byte-exact OK')
