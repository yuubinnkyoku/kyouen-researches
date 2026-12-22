#!/usr/bin/env python3
# Generate outputs/prec130-e41-values.txt: all-digit prec130 values for the
# e41fortyfirst kit (gamma..e41, the 21 new constants incl. the two-char
# EV(c0) (position 41, the TWENTY-SECOND two-letter application), EU'(c0)
# (the TWENTIETH two-char letter derivative, the r=0 term of Lambda_40),
# ET''(c0) (the 17th two-char letter with a 2nd derivative), the
# ES3rd(c0)..EB20th(c0) new derivative column, and the EB20th(c0) FIRST
# SURVIVAL of a two-char TWENTIETH derivative at a NON-2p order (EB deg
# 21 -- extending the EC12th -> ... -> EA20th -> EB20th record chain to
# an ELEVENTH column; the EB TRUE TOP EB21st first alive at n=42=2p,
# the K2802 general law 11th verification point, denominator 21! -- the
# e42 kit target)), G'(c0), c0).  The 20 n=41-grade columns are exactly
# the K2848 lightweight-route published set: sanity 3 below checks all
# 20 at FULL prec130 (the in-run module gate checks them at the prec62
# floor only).
# Mirrors prec130-e40-values.txt format (the e40 kit, K2844).
import os
from decimal import getcontext

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDS = [
    os.path.join(_HERE, 'e41fortyfirst.py'),
    '/home/user/work/e41kit/e41fortyfirst.py',
    'e41fortyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e41fortyfirst.py not found'
src = SRC.replace("if __name__ == '__main__':\n    main()", "")
src = SRC.replace('if __name__ == "__main__":\n    main()', "")
src = (src.replace('getcontext().prec = 62', 'getcontext().prec = 130')
           .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
           .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(src, ns)

rows = [
    ('gamma',        ns['GAMMA']),
    ('delta',        ns['DELTA']),
]
for k in range(4, 42):
    rows.append((f'e{k}', ns['E'][k]))
rows += [
    ('EV(c0)',       ns['LETVAL'][41]),
    ("EU'(c0)",      ns['LETDER'][40][1]),
    ("ET''(c0)",     ns['LETDER'][39][2]),
    ('ES3rd(c0)',    ns['LETDER'][38][3]),
    ('ER4th(c0)',    ns['LETDER'][37][4]),
    ('EQ5th(c0)',    ns['LETDER'][36][5]),
    ('EP6th(c0)',    ns['LETDER'][35][6]),
    ('EO7th(c0)',    ns['LETDER'][34][7]),
    ('EN8th(c0)',    ns['LETDER'][33][8]),
    ('EM9th(c0)',    ns['LETDER'][32][9]),
    ('EL10th(c0)',   ns['LETDER'][31][10]),
    ('EK11th(c0)',   ns['LETDER'][30][11]),
    ('EJ12th(c0)',   ns['LETDER'][29][12]),
    ('EI13th(c0)',   ns['LETDER'][28][13]),
    ('EH14th(c0)',   ns['LETDER'][27][14]),
    ('EG15th(c0)',   ns['LETDER'][26][15]),
    ('EF16th(c0)',   ns['LETDER'][25][16]),
    ('EE17th(c0)',   ns['LETDER'][24][17]),
    ('ED18th(c0)',   ns['LETDER'][23][18]),
    ('EC19th(c0)',   ns['LETDER'][22][19]),
    ('EB20th(c0)',   ns['LETDER'][21][20]),
    ("G'(c0)",       ns['Gp']),
    ('c0',           ns['C0']),
]
out = []
for name, v in rows:
    out.append('%-12s = %s' % (name, v))
os.makedirs(os.path.join(_HERE, 'outputs'), exist_ok=True)
open(os.path.join(_HERE, 'outputs', 'prec130-e41-values.txt'),
     'w').write('\n'.join(out) + '\n')
print('written', len(rows), 'rows')

# sanity 1: e41 must match the 55-digit closed form machine-extracted from
# the main run's SUMMARY line (out-e41-run1.txt).
_sum = None
for _p in (os.path.join(_HERE, 'out-e41-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-e41-run1.txt')):
    if os.path.exists(_p):
        for line in open(_p):
            if line.startswith('SUMMARY: e41 = '):
                _sum = line.rstrip('\n')[len('SUMMARY: e41 = '):]
                break
        break
assert _sum is not None, 'SUMMARY line not found in out-e41-run1.txt'
s = str(ns['E'][41])
assert s.startswith(_sum), (s[:70], _sum)
print('e41 prefix-55 match vs main-run SUMMARY: OK')

# sanity 2: every row of the published e40 prec130 file (the e40 kit,
# K2844; prec130-e40-values.txt, 62 rows) must reproduce byte-exact under
# the e41 module at prec130 (gamma..e40, the 22 n=40 constants incl. the
# two-char EU(c0), ET'(c0), ES''(c0), the ER3rd(c0)..EA20th(c0)
# derivative column and the EA20th(c0) record, G'(c0), c0): the NMAX=41
# extension wall.
_e40p = None
for _p in (os.path.join(_HERE, 'prec130-e40-values.txt'),
           os.path.join(_HERE, 'out-prec130-e40-values.txt'),
           os.path.join(_HERE, 'outputs', 'prec130-e40-values.txt')):
    if os.path.exists(_p):
        _e40p = _p
        break
assert _e40p is not None, 'prec130-e40-values.txt not found'
old = {}
for line in open(_e40p):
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
      'published e40 rows reproduce (the e40 kit, K2844)')

# sanity 3: the K2848 20 published n=41-grade columns (50-char strings,
# machine-extracted from out-gen-lambdas40-run1.txt) must be PREFIXES of
# the corresponding prec130 rows -- the FIRST GATE at full precision
# (the in-run module gate checks the same 20 at the prec62 floor).
import re
_kf = None
for _p in (os.path.join(_HERE, 'out-gen-lambdas40-run1.txt'),
           os.path.join(_HERE, 'outputs', 'out-gen-lambdas40-run1.txt')):
    if os.path.exists(_p):
        _kf = _p
        break
assert _kf is not None, 'out-gen-lambdas40-run1.txt not found'
_found = {}
for _m in re.findall(r'\S+\(p=(\d+),k=(\d+)\) = (\S+)', open(_kf).read()):
    _found[(int(_m[0]), int(_m[1]))] = _m[2]
assert len(_found) == 20, len(_found)
_NMAP = {40: "EU'(c0)", 39: "ET''(c0)", 38: 'ES3rd(c0)', 37: 'ER4th(c0)',
         36: 'EQ5th(c0)', 35: 'EP6th(c0)', 34: 'EO7th(c0)',
         33: 'EN8th(c0)', 32: 'EM9th(c0)', 31: 'EL10th(c0)',
         30: 'EK11th(c0)', 29: 'EJ12th(c0)', 28: 'EI13th(c0)',
         27: 'EH14th(c0)', 26: 'EG15th(c0)', 25: 'EF16th(c0)',
         24: 'EE17th(c0)', 23: 'ED18th(c0)', 22: 'EC19th(c0)',
         21: 'EB20th(c0)'}
_prec = {}
for name, v in rows:
    _prec[name] = str(v)
for (p, k), pub in sorted(_found.items()):
    nm = _NMAP[p]
    assert _prec[nm].startswith(pub), (p, k, _prec[nm][:60], pub)
print('K2848 FIRST GATE at full prec130: 20/20 columns reproduce as'
      ' prefixes (the lightweight route, K2848; the synthetic'
      ' composition route, K2849)')
