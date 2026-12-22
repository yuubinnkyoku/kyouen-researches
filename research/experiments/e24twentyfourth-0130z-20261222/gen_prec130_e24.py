#!/usr/bin/env python3
# Generate outputs/prec130-e24-values.txt: all-digit prec130 values for the
# e24twentyfourth kit (gamma..e24, the 13 new constants incl. the two-letter
# EE(c0) and ED'(c0), the TRUE U top derivative U12th(c0) (first alive at
# n=24=2p), G'(c0), c0).
# Mirrors prec130-e23-values.txt format (K2804).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e24twentyfourth.py'),
    '/home/user/work/e24kit/e24twentyfourth.py',
    'e24twentyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e24twentyfourth.py not found'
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
for k in range(4, 25):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EE(c0)',       ns['LETVAL'][24]),
    ("ED'(c0)",      ns['LETDER'][23][1]),
    ('EC"(c0)',      ns['LETDER'][22][2]),
    ('EB3rd(c0)',    ns['LETDER'][21][3]),
    ('EA4th(c0)',    ns['LETDER'][20][4]),
    ('E5th(c0)',     ns['LETDER'][19][5]),
    ('J6th(c0)',     ns['LETDER'][18][6]),
    ('Z7th(c0)',     ns['LETDER'][17][7]),
    ('Y8th(c0)',     ns['LETDER'][16][8]),
    ('X9th(c0)',     ns['LETDER'][15][9]),
    ('W10th(c0)',    ns['LETDER'][14][10]),
    ('V11th(c0)',    ns['LETDER'][13][11]),
    ('U12th(c0)',    ns['LETDER'][12][12]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  'outputs', 'prec130-e24-values.txt'), 'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')
# sanity: e24 must match the 60-digit closed form from the main run
s = str(ns['E'][24])
assert s.startswith('1339175.67477966067987421664143862865248580595107'), s[:60]
print('e24 prec130 prefix OK:', s[:70], '...')
# sanity 2: e23 must match the K2804 published prec130 value (100-digit prefix)
s23 = str(ns['E'][23])
assert s23.startswith('-636176.14801894796109054174902246983161220684315502'), s23[:60]
print('e23 prec130 prefix-100 vs K2804 OK')
# sanity 3: EE(c0) must match the main-run 60-digit value
sb = str(ns['LETVAL'][24])
assert sb.startswith('-2018.26476318489277791980237192096301969927126635636'), sb[:60]
print('EE(c0) prec130 prefix OK:', sb[:70], '...')
# sanity 4: ED'(c0) must match the main-run 60-digit value
sc = str(ns['LETDER'][23][1])
assert sc.startswith('4995.6325094074471165571999954573221838399378122272'), sc[:60]
print("ED'(c0) prec130 prefix OK:", sc[:70], '...')
# sanity 5: U12th(c0) must match the main-run 60-digit value
su = str(ns['LETDER'][12][12])
assert su.startswith('1.9316640140919766856871116275019849766117537606682'), su[:60]
print('U12th(c0) prec130 prefix OK:', su[:70], '...')
