#!/usr/bin/env python3
# Generate outputs/prec130-e20-values.txt: all-digit prec130 values for the
# e20twentieth kit (gamma..e20, the 11 new (4n)-section constants incl. the
# two-letter EA(c0), G'(c0), c0).  Mirrors prec130-e19-values.txt format
# (K2790).
from decimal import getcontext

src = open('/home/user/work/e20kit/e20twentieth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
src = (src.replace('getcontext().prec = 62', 'getcontext().prec = 130')
           .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
           .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(src, ns)

rows = [
    ('gamma',        ns['GAMMA']),
    ('delta',        ns['DELTA']),
    ('e4',           ns['E4']),
    ('e5',           ns['E5']),
    ('e6',           ns['E6']),
    ('e7',           ns['E7']),
    ('e8',           ns['E8']),
    ('e9',           ns['E9']),
    ('e10',          ns['E10']),
    ('e11',          ns['E11']),
    ('e12',          ns['E12']),
    ('e13',          ns['E13']),
    ('e14',          ns['E14']),
    ('e15',          ns['E15']),
    ('e16',          ns['E16']),
    ('e17',          ns['E17']),
    ('e18',          ns['E18']),
    ('e19',          ns['E19']),
    ('e20',          ns['E20']),
    ('EA(c0)',       ns['EA0']),
    ("E'(c0)",       ns['Ec0']),
    ("J''(c0)",      ns['Jcc0']),
    ('Z3rd(c0)',     ns['Zccc0']),
    ('Y4th(c0)',     ns['Ycccc0']),
    ('X5th(c0)',     ns['Xccccc0']),
    ('W6th(c0)',     ns['Wcccccc0']),
    ('V7th(c0)',     ns['Vccccccc0']),
    ('U8th(c0)',     ns['Ucccccccc0']),
    ('T9th(c0)',     ns['Tccccccccc0']),
    ('S10th(c0)',    ns['Scccccccccc0']),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open('/home/user/work/e20kit/outputs/prec130-e20-values.txt', 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e20 must match the 60-digit closed form from the main run
s = str(ns['E20'])
assert s.startswith('69517.0901415383248884652946160715274560036207307530'), s[:60]
print('e20 prec130 prefix OK:', s[:70], '...')
# sanity 2: prec130 e20 must agree with the K2791 ladder inversion
inv = ns['D']('69517.090141538326861')
rel = abs(ns['E20'] - inv) / abs(inv)
print('vs K2791 inversion: rel =', float(rel))
