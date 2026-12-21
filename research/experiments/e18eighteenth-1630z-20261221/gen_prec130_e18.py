#!/usr/bin/env python3
# Generate outputs/prec130-e18-values.txt: all-digit prec130 values for the
# e18eighteenth kit (gamma..e18, the 10 new (4n)-section constants, G'(c0),
# c0).  Mirrors prec130-e17-values.txt format (K2777).
from decimal import getcontext

src = open('/home/user/work/e18kit/e18eighteenth.py').read()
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
    ('J(c0)',        ns['J0']),
    ("Z'(c0)",       ns['Zc0']),
    ("Y''(c0)",      ns['Ycc0']),
    ('X3rd(c0)',     ns['Xccc0']),
    ('W4th(c0)',     ns['Wcccc0']),
    ('V5th(c0)',     ns['Vccccc0']),
    ('U6th(c0)',     ns['Ucccccc0']),
    ('T7th(c0)',     ns['Tccccccc0']),
    ('S8th(c0)',     ns['Scccccccc0']),
    ('R9th(c0)',     ns['Rccccccccc0']),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open('/home/user/work/e18kit/prec130-e18-values.txt', 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e18 must match the 60-digit closed form from the main run
s = str(ns['E18'])
assert s.startswith('16197.6277802499517237014378115241202135124721074957538'), s[:60]
print('e18 prec130 prefix OK:', s[:70], '...')
