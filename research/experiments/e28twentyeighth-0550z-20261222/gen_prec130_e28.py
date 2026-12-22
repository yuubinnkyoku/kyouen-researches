#!/usr/bin/env python3
# Generate outputs/prec130-e28-values.txt: all-digit prec130 values for the
# e28twentyeighth kit (gamma..e28, the 15 new constants incl. the two-char
# EI(c0) and EH'(c0), the TRUE TOP W14th(c0) (W deg 14: first alive at
# n=28=2p, K2802 general law 4th verification point; K2813 predicts
# Lambda_27 consumes EH'(c0)), G'(c0), c0).
# Mirrors prec130-e27-values.txt format (K2812).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e28twentyeighth.py'),
    '/home/user/work/e28kit/e28twentyeighth.py',
    'e28twentyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e28twentyeighth.py not found'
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
for k in range(4, 29):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EI(c0)',       ns['LETVAL'][28]),
    ("EH'(c0)",      ns['LETDER'][27][1]),
    ('EG"(c0)',      ns['LETDER'][26][2]),
    ('EF3rd(c0)',    ns['LETDER'][25][3]),
    ('EE4th(c0)',    ns['LETDER'][24][4]),
    ('ED5th(c0)',    ns['LETDER'][23][5]),
    ('EC6th(c0)',    ns['LETDER'][22][6]),
    ('EB7th(c0)',    ns['LETDER'][21][7]),
    ('EA8th(c0)',    ns['LETDER'][20][8]),
    ('E9th(c0)',     ns['LETDER'][19][9]),
    ('J10th(c0)',    ns['LETDER'][18][10]),
    ('Z11th(c0)',    ns['LETDER'][17][11]),
    ('Y12th(c0)',    ns['LETDER'][16][12]),
    ('X13th(c0)',    ns['LETDER'][15][13]),
    ('W14th(c0)',    ns['LETDER'][14][14]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e28-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e28 must match the 60-digit closed form from the main run
s = str(ns['E'][28])
assert s.startswith('26973613.08956236814139081681958535250594840778465'), s[:60]
# sanity: e27 must match the K2812 published prec130 value (48+ digits)
_e27pub = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'prec130-e27-values.txt'),
           '/home/user/work/e28kit/prec130-e27-values.txt']
_e27p = next((p for p in _e27pub if os.path.exists(p)), None)
assert _e27p is not None, 'prec130-e27-values.txt not found'
_e27 = {}
for line in open(_e27p):
    name, _, val = line.rstrip('\n').partition(' = ')
    _e27[name.strip()] = val
assert str(ns['E'][27])[:100] == _e27['e27'][:100], 'e27 mismatch vs K2812'
print('e27 prefix-100 match vs K2812 published: OK')
# sanity: gamma/delta/G'/c0 must match the e27 kit's published prec130 values
import glob as _glob
_oldc = [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'prec130-e27-values.txt'),
         '/home/user/work/e28kit/prec130-e27-values.txt']
_oldp = next((p for p in _oldc if os.path.exists(p)), None)
assert _oldp is not None, 'prec130-e27-values.txt not found'
old = {}
for line in open(_oldp):
    name, _, val = line.rstrip('\n').partition(' = ')
    old[name.strip()] = val
for nm in ('gamma', 'delta', "G'(c0)", 'c0'):
    got = str(dict(rows)[nm])
    want = old[nm]
    assert got == want, (nm, got[:40], want[:40])
print('cross-kit gamma/delta/Gp/c0 byte-exact OK vs K2812')
