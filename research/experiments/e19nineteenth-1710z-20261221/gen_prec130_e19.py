#!/usr/bin/env python3
# Generate outputs/prec130-e19-values.txt: all-digit prec130 values for the
# e19nineteenth kit (gamma..e19, the 10 new (4n)-section constants, G'(c0),
# c0).  Mirrors prec130-e18-values.txt format (K2788).
from decimal import getcontext

src = open('/home/user/work/e19kit/e19nineteenth.py').read()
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
    ('E(c0)',        ns['E0']),
    ("J'(c0)",       ns['Jc0']),
    ("Z''(c0)",      ns['Zcc0']),
    ('Y3rd(c0)',     ns['Yccc0']),
    ('X4th(c0)',     ns['Xcccc0']),
    ('W5th(c0)',     ns['Wccccc0']),
    ('V6th(c0)',     ns['Vcccccc0']),
    ('U7th(c0)',     ns['Uccccccc0']),
    ('T8th(c0)',     ns['Tcccccccc0']),
    ('S9th(c0)',     ns['Sccccccccc0']),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open('/home/user/work/e19kit/outputs/prec130-e19-values.txt', 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e19 must match the 60-digit closed form from the main run
s = str(ns['E19'])
assert s.startswith('-33482.84319110183612183581200960836340664772976347536'), s[:60]
print('e19 prec130 prefix OK:', s[:70], '...')
