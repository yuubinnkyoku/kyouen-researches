#!/usr/bin/env python3
# Generate outputs/prec130-e21-values.txt: all-digit prec130 values for the
# e21twentyfirst kit (gamma..e21, the 11 new constants incl. the two-letter
# EB(c0) and the TOP derivative T10th(c0), G'(c0), c0).  Mirrors
# prec130-e20-values.txt format (K2798).
from decimal import getcontext

src = open('/home/user/work/e21kit/e21twentyfirst.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
src = (src.replace('getcontext().prec = 62', 'getcontext().prec = 130')
           .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
           .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(src, ns)

rows = [
    ('gamma',        ns['GAMMA']),
    ('delta',        ns['DELTA']),
]
for k in range(4, 22):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EB(c0)',       ns['LETVAL'][21]),
    ("EA'(c0)",      ns['LETDER'][20][1]),
    ('E"(c0)',       ns['LETDER'][19][2]),
    ('J3rd(c0)',     ns['LETDER'][18][3]),
    ('Z4th(c0)',     ns['LETDER'][17][4]),
    ('Y5th(c0)',     ns['LETDER'][16][5]),
    ('X6th(c0)',     ns['LETDER'][15][6]),
    ('W7th(c0)',     ns['LETDER'][14][7]),
    ('V8th(c0)',     ns['LETDER'][13][8]),
    ('U9th(c0)',     ns['LETDER'][12][9]),
    ('T10th(c0)',    ns['LETDER'][11][10]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open('/home/user/work/e21kit/outputs/prec130-e21-values.txt', 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e21 must match the 60-digit closed form from the main run
s = str(ns['E'][21])
assert s.startswith('-144902.46839746455068430110137273261951502282345607'), s[:60]
print('e21 prec130 prefix OK:', s[:70], '...')
# sanity 2: prec130 e21 must agree with the K2791 ladder inversion
inv = ns['D']('-144902.468397464429')
rel = abs(ns['E'][21] - inv) / abs(inv)
print('vs K2791 inversion: rel =', float(rel))
# sanity 3: EB(c0) must match the main-run 60-digit value
sb = str(ns['LETVAL'][21])
assert sb.startswith('749.311811967414678562205779141909703204846390169'), sb[:60]
print('EB(c0) prec130 prefix OK:', sb[:70], '...')
