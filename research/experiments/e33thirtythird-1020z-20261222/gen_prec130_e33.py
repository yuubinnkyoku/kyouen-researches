#!/usr/bin/env python3
# Generate outputs/prec130-e33-values.txt: all-digit prec130 values for the
# e33thirtythird kit (gamma..e33, the 17 new constants incl. the two-char
# EM'(c0) and EL''(c0), the pre-top #5 Z16th(c0) (Z deg 17: the TRUE TOP
# Z17th is predicted FIRST ALIVE at n=34=2p, K2802 general law 7th
# verification point, denominator 16! = 20922789888000), the Y16th(c0)
# SECOND time (1 item: (1^15,2) -- partitions of 17 into exactly 16
# parts; the second non-first-alive consumption of a TRUE TOP letter,
# the first was X15th 2nd time at n=31; the TRUE TOP Y16th was first
# alive at n=32=2p), the X15th(c0) FOURTH time (3 items: (1^14,4),
# (1^13,2,3),(1^12,2^3)), G'(c0), c0).
# Mirrors prec130-e32-values.txt format (the e32 kit, K2822).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e33thirtythird.py'),
    '/home/user/work/e33kit/e33thirtythird.py',
    'e33thirtythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e33thirtythird.py not found'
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
for k in range(4, 34):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EN(c0)',       ns['LETVAL'][33]),
    ("EM'(c0)",      ns['LETDER'][32][1]),
    ("EL''(c0)",     ns['LETDER'][31][2]),
    ('EK3rd(c0)',    ns['LETDER'][30][3]),
    ('EJ4th(c0)',    ns['LETDER'][29][4]),
    ('EI5th(c0)',    ns['LETDER'][28][5]),
    ('EH6th(c0)',    ns['LETDER'][27][6]),
    ('EG7th(c0)',    ns['LETDER'][26][7]),
    ('EF8th(c0)',    ns['LETDER'][25][8]),
    ('EE9th(c0)',    ns['LETDER'][24][9]),
    ('ED10th(c0)',   ns['LETDER'][23][10]),
    ('EC11th(c0)',   ns['LETDER'][22][11]),
    ('EB12th(c0)',   ns['LETDER'][21][12]),
    ('EA13th(c0)',   ns['LETDER'][20][13]),
    ('E14th(c0)',    ns['LETDER'][19][14]),
    ('J15th(c0)',    ns['LETDER'][18][15]),
    ('Z16th(c0)',    ns['LETDER'][17][16]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
open(os.path.join(_HERE, 'outputs', 'prec130-e33-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e33 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e33-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e33-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e33-run1.txt'),
           '/home/user/work/e32kit/out-e33-run1.txt'):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e33 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e33 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e33-run1.txt'
s = str(ns['E'][33])
assert s.startswith(_sum), (s[:70], _sum)
print('e33 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e32 prec130 file (the e32 kit,
# K2822, prec130-e32-values.txt) must reproduce byte-exact under the e33
# module at prec130 (gamma..e32, the 17 n=32 constants, G'(c0), c0).
_e32p = None
for _p in (os.path.join(_HERE, 'prec130-e32-values.txt'),
           os.path.join(_HERE, 'out-prec130-e32-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e32-values.txt')):
    if os.path.exists(_p):
        _e32p = _p
        break
assert _e32p is not None, 'prec130-e32-values.txt not found'
old = {}
for line in open(_e32p):
    name, _, val = line.rstrip('\n').partition(' = ')
    old[name.strip()] = val
def _resolve(nm):
    if nm == 'gamma':
        return str(ns['GAMMA'])
    if nm == 'delta':
        return str(ns['DELTA'])
    if nm.startswith('e') and nm[1:].isdigit():
        return str(ns['E'][int(nm[1:])])
    if nm == "G'(c0)":
        return str(ns['Gp'])
    if nm == 'c0':
        return str(ns['C0'])
    return str(ns['MINE'][nm])

_nmatch = 0
for nm, want in old.items():
    got = _resolve(nm)
    assert got == want, (nm, got[:40], want[:40])
    _nmatch += 1
print('cross-kit byte-exact OK: all', _nmatch,
      'published e32 rows reproduce (the e32 kit, K2822)')
