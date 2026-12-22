#!/usr/bin/env python3
# Generate outputs/prec130-e23-values.txt: all-digit prec130 values for the
# e23twentythird kit (gamma..e23, the 12 new constants incl. the
# two-letter ED(c0), the highest-alive U11th(c0) (STILL not U's top:
# U deg 12, the top U12th arrives at n=24=2p), G'(c0), c0).
# Mirrors prec130-e22-values.txt format (K2802).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e23twentythird.py'),
    '/home/user/work/e23kit/e23twentythird.py',
    'e23twentythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e23twentythird.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
src = (src.replace('getcontext().prec = 62', 'getcontext().prec = 130')
           .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
           .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(src, ns)

rows = [
    ('gamma',        ns['GAMMA']),
    ('delta',        ns['DELTA']),
]
for k in range(4, 24):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('ED(c0)',       ns['LETVAL'][23]),
    ("EC'(c0)",      ns['LETDER'][22][1]),
    ('EB"(c0)',      ns['LETDER'][21][2]),
    ("EA'''(c0)",    ns['LETDER'][20][3]),
    ('E4th(c0)',     ns['LETDER'][19][4]),
    ('J5th(c0)',     ns['LETDER'][18][5]),
    ('Z6th(c0)',     ns['LETDER'][17][6]),
    ('Y7th(c0)',     ns['LETDER'][16][7]),
    ('X8th(c0)',     ns['LETDER'][15][8]),
    ('W9th(c0)',     ns['LETDER'][14][9]),
    ('V10th(c0)',    ns['LETDER'][13][10]),
    ('U11th(c0)',    ns['LETDER'][12][11]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e23-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e23 must match the 2320z smoke-test in-run value (prefix-49)
s = str(ns['E'][23])
assert s.startswith('-636176.1480189479610905417490224698316122068431550'), s[:60]
print('e23 prec130 prefix OK:', s[:70], '...')
# sanity 2: e22 must match the K2802 published prec130 value (100-digit prefix)
s22 = str(ns['E'][22])
assert s22.startswith('303121.5471879022017015486792766837821271374342755304710550943503167196805591705454072806093632657736220'[:100]), s22[:100]
print('e22 prec130 prefix-100 vs K2802 OK')
# sanity 3: ED(c0) must match the main-run 60-digit value
sb = str(ns['LETVAL'][23])
assert sb.startswith('1466.24251962079482843841891770965272689749218621399403'), sb[:60]
print('ED(c0) prec130 prefix OK:', sb[:70], '...')
