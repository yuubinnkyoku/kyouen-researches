#!/usr/bin/env python3
# Generate outputs/prec130-e22-values.txt: all-digit prec130 values for the
# e22twentysecond kit (gamma..e22, the 12 new constants incl. the
# two-letter EC(c0), the highest-alive U10th(c0) and the TRUE T top
# derivative T11th(c0) (first alive at n=22=2p), G'(c0), c0).
# Mirrors prec130-e21-values.txt format (K2800).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e22twentysecond.py'),
    '/home/user/work/e22kit/e22twentysecond.py',
    'e22twentysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e22twentysecond.py not found'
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
for k in range(4, 23):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EC(c0)',       ns['LETVAL'][22]),
    ("EB'(c0)",      ns['LETDER'][21][1]),
    ('EA"(c0)',      ns['LETDER'][20][2]),
    ('E3rd(c0)',     ns['LETDER'][19][3]),
    ('J4th(c0)',     ns['LETDER'][18][4]),
    ('Z5th(c0)',     ns['LETDER'][17][5]),
    ('Y6th(c0)',     ns['LETDER'][16][6]),
    ('X7th(c0)',     ns['LETDER'][15][7]),
    ('W8th(c0)',     ns['LETDER'][14][8]),
    ('V9th(c0)',     ns['LETDER'][13][9]),
    ('U10th(c0)',    ns['LETDER'][12][10]),
    ('T11th(c0)',    ns['LETDER'][11][11]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e22-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e22 must match the 60-digit closed form from the main run
s = str(ns['E'][22])
assert s.startswith('303121.54718790220170154867927668378212713743427553'), s[:60]
print('e22 prec130 prefix OK:', s[:70], '...')
# sanity 2: e21 must match the K2800 published prec130 value (100-digit prefix)
s21 = str(ns['E'][21])
assert s21.startswith('-144902.4683974645506843011013727326195150228234560748352352931861196172647701857345696179476718569325531143'[:100]), s21[:100]
print('e21 prec130 prefix-100 vs K2800 OK')
# sanity 3: EC(c0) must match the main-run 60-digit value
sb = str(ns['LETVAL'][22])
assert sb.startswith('-1053.4054258170491998043543012458013423217843421904'), sb[:60]
print('EC(c0) prec130 prefix OK:', sb[:70], '...')
