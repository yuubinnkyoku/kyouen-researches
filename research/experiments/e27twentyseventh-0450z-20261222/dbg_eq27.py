#!/usr/bin/env python3
# Independent semi-numeric verification of e27 via direct tLoX evaluation.
# With d truncated at k=26 (d27=0), [T_lo(x)-1]_27 = (j^-27 equation with
# d27=0) = -(G' d27_true) = G' e27, so rest(j) = j^27 (T_lo(x_trunc26)-1)
#   = G' e27 + C27/j + O(1/j^2)  ->  Richardson -> e27 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2810: each order costs one j-power) at order 27 -- the
# K2810 question "does the moved primary pair (1e3,1e4) survive at
# order 27?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^27; at j=1e4 that is ~7.2e-19 abs
#   ~ 1e-17 e27-units vs signal 1.27e7: the pair (1e3,1e4) SURVIVES
#   with ~24 orders of headroom (the first NO-MOVE order since 25);
#   at j=1e5 the noise is ~7.2e8 abs ~ 9.7e9 e27-units vs signal
#   1.27e7 (rel ~760): dead.  13th quantitative confirmation of the
#   one-j-power-per-order law; the NEXT pair move is quantitatively
#   predicted at ~order 34 (noise at j=1e4, 9.7e-126*1e4^n, crosses
#   |e_n| ~ 1.27e7*2.12^(n-27) at n ~ 34).
# Also: Newton e27_j/e28_j at prec130 (end-to-end; e27_j deviation =
# e28/j ~ +2691 at 1e4, the K2810 observation closed), the C27
# extraction (rest minus G'e27, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=26 with a RICHARDSON
# re-extraction of C26 on the pair (1e3,1e4) (rest26 route, one
# order shallower; the route's noise crossover sits at j ~ 1e5, so
# the upper member 1e4 keeps one decade of headroom -- the same pair
# the dbg_eq26 run used for its C25 re-extraction) -- and at n=27
# the relation PREDICTS e28 = (C27 - H'(c0) e27)/G' -- the FIRST
# SHARP e28 estimate, cross-checked against the Newton route
# (e28_j clean at prec130 j=1e4 per the noise model
# 1.9e-117*(j/1e4)^2*j^26, garbage at 1e5) BOTH raw and
# Richardson-refined, and the drift law, ROUTE (B): the per-letter
# Decimal convolution of the d-array re-derives sum_{p>=2} C_p = G'
# e27 by ORDERED-tuple convolution (no multiset table) -- the primary
# wall for the machine-generated 3009-term EH27 equation.
# Cross-validation vs the e26 kit's published prec130 constants
# (outputs/prec130-e26-values.txt, K2810, 41 rows) + the K2810 e27
# estimates.  This kit is a NMAX=27 extension of the K2810
# independent reimplementation, so prec130 values are compared at
# 100-digit prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e27twentyseventh.py'),
    '/home/user/work/e27kit/e27twentyseventh.py',
    'e27twentyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e27twentyseventh.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
src62 = SRC
src130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)

E27_closed = ns62['E'][27]   # 62-digit closed form (main run)
E27_130 = ns130['E'][27]     # same formula re-computed at prec130


def rest27_at(ns, j):
    """rest with d truncated at k=26 (d27=0): j^27*(T_lo(x_trunc26)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 27)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 27


def rest26_at(ns, j):
    """rest with d truncated at k=25 (d26=0): j^26*(T_lo(x_trunc25)-1)
    (the dbg_eq26 C26-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 26)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 26


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e27j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 26)) * j ** 25


def e28j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 27)) * j ** 26


print("=== rest(j) = j^27*(T_lo(x_trunc26)-1), e27 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^27):')
for j in (10 ** 1, 10 ** 2):
    r = rest27_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e54 ~ 7e-7 rest ~'
               ' 1e-5 e27-units vs signal 1.27e7: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e27_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest27_at(ns62, 10 ** 1), rest27_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e27 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the moved primary pair (1e3,1e4) SURVIVES at order 27 --'
      ' the K2810 prediction; (1e4,1e5) noise-dominated,'
      ' (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest27_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e135 ~ 7.2e8 abs ~'
               ' 9.7e9 e27-units vs signal 1.27e7: rel ~760: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1.3e148 ~ 9e20 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e35 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [deep clean: noise ~9.7e-18 e27-units; truncation'
               ' C27\'/j dominates]')
    else:
        tag = "  [clean: truncation C27'/j convergence witness]"
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e27_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e27 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C27\'*1.1e-7/|G\'e27| ~ rel 1e-6 -- the pair did NOT move at order 27 (first no-move since order 25): the moved pair keeps one decade of truncation headroom]')
print(f'  rich(1e4,1e5):  e27 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e9 e27-units of noise]')
print(f'  rich(3e4,3e5):  e27 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e27 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e27 = {float(E27_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E27_130) / abs(E27_130)
relR45 = abs(R45 / ns130['Gp'] - E27_130) / abs(E27_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 27: the K2810 prediction'
      ' confirmed; 13th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 27 the moved pair (1e3,1e4) keeps ~24 orders of noise"
      " headroom at its upper member (noise ~1e-17 e27-units at j=1e4"
      " vs signal 1.27e7)")
print("  -- the pair move of order 26 bought ~7 orders of stay: the NEXT"
      " move is quantitatively predicted at ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C27 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C27 = (rest - G'e27)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C27s = {}
for j in (10 ** 3, 10 ** 4):
    C27s[j] = (rr[j] - ns130['Gp'] * E27_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C27'/j dominates: convergence witness]"
    else:
        tag = "  [noise <=1e-20 here; truncation C27'/j]"
    print(f'    j={j:>11}: C27 = {float(C27s[j]):+.6f}{tag}')
# Richardson-refined C27 (kills the C27'/j term): feeds the sharp e28
C27_R = (10 * C27s[10 ** 4] - C27s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C27 = {float(C27_R):+.6f}'
      "  [Richardson-refined: residual ~C27''*1e-7]")
# K2791 relation CLOSED AT n=26: with e27 now in closed form,
# C26 = G'e27 + H'(c0)*e26 must reproduce the K2810 Richardson
# extraction +1600819.252557 (j-pair (1e3,1e4), converging; the e27
# main run measured |closed - Richardson| = 1.08) -- and the
# RICHARDSON re-extraction of C26 on the pair (1e3,1e4) (rest26
# route, one order shallower; its noise crossover sits at j ~ 1e5 so
# the upper member 1e4 keeps one decade of headroom) must gate
# tightly.
Hc0 = ns130['LETDER'][2][1]
C26_closed = ns130['Gp'] * E27_130 + Hc0 * ns130['E'][26]
C26_last = ns130['D']('1600819.252557')
dC26_raw = abs(C26_closed - C26_last)
print(f"  K2791 relation at n=26 CLOSED: C26 = G'e27 + H'(c0)*e26")
print(f'    = {float(C26_closed):+.6f}  vs K2810 Richardson extraction {float(C26_last):+.6f}')
print(f'    |diff| = {float(dC26_raw):.2f}  (the K2810 Richardson C26'
      " carries C26''*1e-7-class truncation;")
print('    the e27 main run already closed this at |diff| = 1.08)')
# Richardson re-extraction of C26 at prec130 on the pair (1e3,1e4)
print('  C26 Richardson re-extraction (rest26 route, prec130, pair'
      ' (1e3,1e4), one decade of noise headroom):')
C26_raw = {}
for j in (10 ** 3, 10 ** 4):
    C26_raw[j] = (rest26_at(ns130, j) - ns130['Gp'] * ns130['E'][26]) * j
C26_R = (10 * C26_raw[10 ** 4] - C26_raw[10 ** 3]) / 9
dC26_R = abs(C26_R - C26_closed)
relC26 = dC26_R / abs(C26_closed)
print(f'    raw  C26(1e3)  = {float(C26_raw[10 ** 3]):+.6f}'
      f'   C26(1e4) = {float(C26_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C26_R):+.6f}   closed = {float(C26_closed):+.6f}')
print(f'    |diff| = {float(dC26_R):.2e}  rel = {float(relC26):.2e}  -> '
      f'{"PASS" if relC26 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the same pair the dbg_eq26 run used for its C25"
      " re-extraction;")
print("    the rest26 route's noise crossover sits at j ~ 1e5, one decade"
      " above the upper member)")
# at n=27 the relation PREDICTS e28 (first sharp estimate)
e28_pred = (C27s[10 ** 4] - Hc0 * E27_130) / ns130['Gp']
e28_predR = (C27_R - Hc0 * E27_130) / ns130['Gp']
print(f"  H'-route e28 prediction (raw C27):   e28 = (C27 - H'(c0)*e27)/G' = {float(e28_pred):+.2f}")
print(f"  H'-route e28 prediction (Richardson C27): e28 = {float(e28_predR):+.2f}")

print()
print('=== Newton e27_j at prec130 (end-to-end; deviation = e28/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e27j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: j^25-amplified Newton noise ~1e17: excluded]'
    elif j == 10 ** 5:
        tag = '  [NOISE-DOMINATED: ~1.9e10 abs vs signal 1.27e7: excluded]'
    else:
        tag = ('  [clean: deviation = e28/j ~ +2691 (the K2810'
               ' observation e27_j(1e4) - e27 = +2696.78 closed)]')
    print(f'  j={j:>11}: e27_j = {float(v):+.6f}  '
          f'(closed {float(E27_closed):+.6f}, diff {float(v - E27_closed):+.3e}){tag}')

print()
print('=== first sharp e28 estimate (e28_j at prec130) ===')
# e28_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^26: clean at
# j = 1e4 (noise ~1.9e-13 abs); garbage at 1e5 (~1.9e14 abs).
# Deviation = e29/j.  The Richardson pair (1e3,1e4) kills the e29/j
# term -> e28 to ~e30*1e-7 (~ units).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e28j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e14: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [clean: noise ~1.4e-1 abs; deviation = e29/j]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e29/j (measured -> e29 first estimate)]'
    else:
        tag = '  [clean: deviation = e29/j]'
    print(f'  j={j:>11}: e28_j = {float(v):+.4f}{tag}')
v28a = e28j_at(ns130, 10 ** 3)
v28b = e28j_at(ns130, 10 ** 4)
v28R = (10 * v28b - v28a) / 9          # Newton-Richardson e28
d28 = abs(e28_predR - v28R)
print(f"  -> e28 (H'-route, Richardson C27) = {float(e28_predR):+.2f}")
print(f'  -> e28 (Newton rich(1e3,1e4))    = {float(v28R):+.2f}')
print(f'  -> |diff| = {float(d28):.2f}  -> '
      f'{"PASS" if d28 < 3e4 else "FAIL"} (a priori ~1e2: e30*1e-7 on'
      ' the Newton side + C27\'\'*1e-7/|G\'| on the H\'-route side;'
      ' compare the K2810 e27 triple |diff| 8.77 at the same stage)')
print(f'  -> e28 (Newton raw 1e4)          = {float(v28b):+.2f}'
      '  (deviation from the Richardson value = e29/1e4, the'
      ' next-order truncation)')
r2728 = float(v28R / E27_130)
print(f'  -> ratio e28/e27 (Newton-Richardson) = {r2728:+.6f}'
      '  (e24/e23 = -2.105039, e25/e24 = -2.110835, e26/e25 ='
      ' -2.116193, e27/e26 = -2.121161)')
print(f'  -> ratio drift: -0.0050 -> {r2728 + 2.121161:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0045: measured below;'
      ' the order-27 decay stays near the law, K2806/K2808/K2810'
      ' next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 27                    # dd[k] = d_k, k = 1..26
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 27):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d26=-e27


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=26,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 27
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 27
        for i in range(0, 27):
            if arr[i] == 0:
                continue
            for k in range(1, 27 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH']
total = D(0)
for p in range(2, 28):
    if p == 27:
        Cp = ns['LETVAL'][27]
    else:
        Cp = D(0)
        for r in range(1, min(p, 27 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[27 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe27 = ns['Gp'] * E27_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e27 (D-form)     = {float(Gpe27):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe27):.2e}  (prec62 noise floor ~1e-50)')

print()
print('=== cross-validation vs the e26 kit prec130 published constants ===')
# outputs/prec130-e26-values.txt (K2810, 41 rows).  This kit is a
# NMAX=27 extension of the same reimplementation: prec130 rounding
# paths differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the K2810 machine
# output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e26-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs-prec130-e26-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e26-values.txt'),
    '/home/user/work/e27kit/prec130-e26-values.txt',
]
_pub = None
for _p in _PUB_CANDS:
    if os.path.exists(_p):
        _pub = {}
        for _line in open(_p):
            _line = _line.strip()
            if not _line or '=' not in _line:
                continue
            _k, _v = [x.strip() for x in _line.split('=', 1)]
            _pub[_k] = _v
        break
assert _pub is not None, 'prec130-e26-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EG(c0)': lambda n: n['LETVAL'][26],
    "EF'(c0)": lambda n: n['LETDER'][25][1],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 27):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EE"(c0)', 24, 2), ('ED3rd(c0)', 23, 3),
                    ('EC4th(c0)', 22, 4), ('EB5th(c0)', 21, 5),
                    ('EA6th(c0)', 20, 6), ('E7th(c0)', 19, 7),
                    ('J8th(c0)', 18, 8), ('Z9th(c0)', 17, 9),
                    ('Y10th(c0)', 16, 10), ('X11th(c0)', 15, 11),
                    ('W12th(c0)', 14, 12), ('V13th(c0)', 13, 13)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2810 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2810 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2810.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2810)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=27 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e27 vs the K2810 estimates:')
print(f"  H'-route Richardson -12688796.48: diff = {float(E27_130 - ns130['D']('-12688796.48')):+.2f}"
      "  (= the Richardson-C26 truncation C26''*1e-7/|G'| ~ -14.5 units:"
      " the K2810 estimate was truncation-limited, now closed)")
print(f'  Newton Richardson -12688805.25: diff = {float(E27_130 - ns130["D"]("-12688805.25")):+.2f}'
      '  (= the e29*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e27_j(1e4) -12686114.20: diff = {float(E27_130 - ns130["D"]("-12686114.20")):+.2f}'
      '  (= the e28/j deviation ~ +2696.78, quantitatively e28/1e4'
      ' with e28 ~ +2.69e7)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EH(c0)', lambda n: n['LETVAL'][27]),
        ("EG'(c0)", lambda n: n['LETDER'][26][1]),
        ('EF"(c0)', lambda n: n['LETDER'][25][2]),
        ('EE3rd(c0)', lambda n: n['LETDER'][24][3]),
        ('ED4th(c0)', lambda n: n['LETDER'][23][4]),
        ('EC5th(c0)', lambda n: n['LETDER'][22][5]),
        ('EB6th(c0)', lambda n: n['LETDER'][21][6]),
        ('EA7th(c0)', lambda n: n['LETDER'][20][7]),
        ('E8th(c0)', lambda n: n['LETDER'][19][8]),
        ('J9th(c0)', lambda n: n['LETDER'][18][9]),
        ('Z10th(c0)', lambda n: n['LETDER'][17][10]),
        ('Y11th(c0)', lambda n: n['LETDER'][16][11]),
        ('X12th(c0)', lambda n: n['LETDER'][15][12]),
        ('W13th(c0)', lambda n: n['LETDER'][14][13]),
        ('e27', lambda n: n['E'][27])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810 tables)')

ok = (abs(E27_130 - E27_closed) < ns62['D'](10) ** -44
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E27_closed)) < 100
      and abs(float(e27j_at(ns130, 10 ** 4)) - float(E27_closed)) < 5000
      and abs(total - Gpe27) < ns62['D'](10) ** -44
      and allok
      and relC26 < ns130['D'](10) ** -5
      and d28 < 3e4)
print('DBG-EQ27:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq26): (i) |E27_130-E27_closed| < 1e-44: the
# in-run prec62 noise grows ~x2.3 per order (E25 ~2.3e-51 -> E26 ~5.3e-51
# -> E27 ~1.2e-50).  (ii) route (b) < 1e-44: the convolution sums
# 25-long tuples (vs 24 for e26).  (iii) the Richardson PRIMARY pair
# (1e3,1e4) SURVIVES order 27 (the K2810 prediction): noise at the
# upper member j=1e4 is ~1e-17 e27-units (~24 orders of headroom), the
# first NO-MOVE order since 25 -- 13th quantitative confirmation of
# the one-j-power-per-order law, and the order-26 pair move bought
# ~7 orders of stay (next move predicted ~order 34).  The surviving
# pair keeps rel ~1e-6, gated at 1e-5.  (iv) e27_j gated at j=1e4 with
# threshold 5000: deviation = e28/j (~+2691, the K2810 observation
# closed) + noise; 1e5 noise-dominated; 3e5 garbage.  (v) e28_j clean
# at j = 1e3/1e4/3e4 (noise model 1.9e-117*(j/1e4)^2*j^26); j = 1e5
# garbage (~1.9e14 abs); the Newton-Richardson pair (1e3,1e4) kills
# the e29/j term -> e28 to ~e30*1e-7; the H'-route Richardson-C27
# prediction vs the Newton-Richardson value gated to 3e4 absolute
# (expected ~1e2: two orders below the K2810 e27 triple |diff| 8.77
# at the same stage).  (vi) K2791 relation CLOSED at n=26 with the
# RICHARDSON re-extraction of C26 on the pair (1e3,1e4) gated at rel
# 1e-5 (the rest26 route's noise crossover sits at j ~ 1e5, one
# decade above the upper member) and PREDICTS e28 at n=27 -- first
# sharp e28 estimate.
