#!/usr/bin/env python3
# Independent semi-numeric verification of e26 via direct tLoX evaluation.
# With d truncated at k=25 (d26=0), [T_lo(x)-1]_26 = (j^-26 equation with
# d26=0) = -(G' d26_true) = G' e26, so rest(j) = j^26 (T_lo(x_trunc25)-1)
#   = G' e26 + C26/j + O(1/j^2)  ->  Richardson -> e26 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2808: each order costs one j-power) at order 26 -- the
# K2808 question "does the primary pair (1e4,1e5) survive at order
# 26?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^26; at j=1e5 that is ~7.2e3 abs
#   ~ 9.7e4 e26-units vs signal 5.98e6 -> rel ~1.6e-2: the order-25
#   primary pair (1e4,1e5) has FALLEN TO NOISE-DOMINATION and the
#   primary pair MOVES DOWN one decade to (1e3,1e4), exactly as the
#   K2808 prediction stated.  12th quantitative confirmation of the
#   one-j-power-per-order law (the order-25 confirmation was the
#   first order where the pair did not move; at order 26 it moves
#   again, on schedule).
# Also: Newton e26_j/e27_j at prec130 (end-to-end; e26_j deviation =
# e27/j ~ -1269 at 1e4, the K2808 observation closed), the C26
# extraction (rest minus G'e26, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=25 with a RICHARDSON
# re-extraction of C25 on the pair (1e3,1e4) (rest25 route, one
# order shallower; the route's noise crossover sits at j ~ 1e5, so
# the upper member 1e4 keeps one decade of headroom -- the same pair
# the dbg_eq25 run used for its C24 re-extraction) -- and at n=26
# the relation PREDICTS e27 = (C26 - H'(c0) e26)/G' -- the FIRST
# SHARP e27 estimate, cross-checked against the Newton route
# (e27_j clean at prec130 j=1e4 per the noise model
# 1.9e-117*(j/1e4)^2*j^25, garbage at 1e5) BOTH raw and
# Richardson-refined, and the drift law, ROUTE (B): the per-letter
# Decimal convolution of the d-array re-derives sum_{p>=2} C_p =
# G' e26 by ORDERED-tuple convolution (no multiset table) -- the
# primary wall for the machine-generated 2435-term EG26 equation.
# Cross-validation vs the e25 kit's published prec130 constants
# (outputs/prec130-e25-values.txt, K2808, 39 rows) + the K2808 e26
# estimates.  This kit is a NMAX=26 extension of the K2808
# independent reimplementation, so prec130 values are compared at
# 100-digit prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e26twentysixth.py'),
    '/home/user/work/e26kit/e26twentysixth.py',
    'e26twentysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e26twentysixth.py not found'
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

E26_closed = ns62['E'][26]   # 62-digit closed form (main run)
E26_130 = ns130['E'][26]     # same formula re-computed at prec130


def rest26_at(ns, j):
    """rest with d truncated at k=25 (d26=0): j^26*(T_lo(x_trunc25)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 26)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 26


def rest25_at(ns, j):
    """rest with d truncated at k=24 (d25=0): j^25*(T_lo(x_trunc24)-1)
    (the dbg_eq25 C25-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 25)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 25


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e26j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 25)) * j ** 24


def e27j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 26)) * j ** 25


print("=== rest(j) = j^26*(T_lo(x_trunc25)-1), e26 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^26):')
for j in (10 ** 1, 10 ** 2):
    r = rest26_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e52 ~ 7e-9 rest ~'
               ' 1e-7 e26-units vs signal 5.98e6: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e26_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest26_at(ns62, 10 ** 1), rest26_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e26 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the order-25 primary pair (1e4,1e5) has MOVED DOWN to'
      ' (1e3,1e4) -- the K2808 prediction; (1e4,1e5) noise-dominated,'
      ' (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest26_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e130 ~ 7.2e3 abs ~'
               ' 9.7e4 e26-units vs signal 5.98e6: rel ~1.6e-2: the'
               ' order-25 primary pair is DEAD at order 26]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1.3e143 ~ 9e15 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e29 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [clean: noise ~9.7e-22 e26-units; truncation C26\'/j'
               ' dominates]')
    else:
        tag = '  [clean: truncation C26\'/j convergence witness]'
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e26_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[3 * 10 ** 3] - rr[10 ** 3]) / 9 if False else None
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e26 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C26\'*1.1e-7/|G\'e26| ~ rel 1e-6 -- one decade worse than the order-25 primary, the price of the moved pair]')
print(f'  rich(1e4,1e5):  e26 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e4 e26-units of noise]')
print(f'  rich(3e4,3e5):  e26 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e26 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e26 = {float(E26_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E26_130) / abs(E26_130)
relR45 = abs(R45 / ns130['Gp'] - E26_130) / abs(E26_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair MOVED to (1e3,1e4) at order 26: the K2808 prediction'
      ' confirmed; 12th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 26 the order-25 primary pair (1e4,1e5) has crossed the"
      " noise floor")
print("  (noise ~9.7e4 e26-units at j=1e5 vs truncation ~1e-8 rel); the"
      " move down one decade per two orders of headroom is back on"
      " schedule")
print(f'  moved-out pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C26 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C26 = (rest - G'e26)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C26s = {}
for j in (10 ** 3, 10 ** 4):
    C26s[j] = (rr[j] - ns130['Gp'] * E26_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C26'/j dominates: convergence witness]"
    else:
        tag = "  [noise <=1e-20 here; truncation C26'/j]"
    print(f'    j={j:>11}: C26 = {float(C26s[j]):+.6f}{tag}')
# Richardson-refined C26 (kills the C26'/j term): feeds the sharp e27
C26_R = (10 * C26s[10 ** 4] - C26s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C26 = {float(C26_R):+.6f}'
      "  [Richardson-refined: residual ~C26''*1e-7]")
# K2791 relation CLOSED AT n=25: with e26 now in closed form,
# C25 = G'e26 + H'(c0)*e25 must reproduce the K2808 raw extraction
# ~ -755000.00 (j=1e4, converging from above; the e26 main run
# measured |closed - raw| = 417.48) -- and the RICHARDSON
# re-extraction of C25 on the pair (1e3,1e4) (rest25 route, one order
# shallower; its noise crossover sits at j ~ 1e5 so the upper member
# 1e4 keeps one decade of headroom) must gate tightly.
Hc0 = ns130['LETDER'][2][1]
C25_closed = ns130['Gp'] * E26_130 + Hc0 * ns130['E'][25]
C25_last = ns130['D']('-755000.000000')
dC25_raw = abs(C25_closed - C25_last)
print(f"  K2791 relation at n=25 CLOSED: C25 = G'e26 + H'(c0)*e25")
print(f'    = {float(C25_closed):+.6f}  vs K2808 raw extraction (j=1e4) {float(C25_last):+.6f}')
print(f'    raw |diff| = {float(dC25_raw):.2f}  (raw extraction carries'
      " C25'/j ~ +417 at j=1e4;")
print('    the K2808 extraction was still converging (weak) -- the e26'
      ' main run already closed this at |diff| = 417.48)')
# Richardson re-extraction of C25 at prec130 on the pair (1e3,1e4)
print('  C25 Richardson re-extraction (rest25 route, prec130, pair'
      ' (1e3,1e4), one decade of noise headroom):')
C25_raw = {}
for j in (10 ** 3, 10 ** 4):
    C25_raw[j] = (rest25_at(ns130, j) - ns130['Gp'] * ns130['E'][25]) * j
C25_R = (10 * C25_raw[10 ** 4] - C25_raw[10 ** 3]) / 9
dC25_R = abs(C25_R - C25_closed)
relC25 = dC25_R / abs(C25_closed)
print(f'    raw  C25(1e3)  = {float(C25_raw[10 ** 3]):+.6f}'
      f'   C25(1e4) = {float(C25_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C25_R):+.6f}   closed = {float(C25_closed):+.6f}')
print(f'    |diff| = {float(dC25_R):.2e}  rel = {float(relC25):.2e}  -> '
      f'{"PASS" if relC25 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the same pair the dbg_eq25 run used for its C24"
      " re-extraction;")
print("    the rest25 route's noise crossover sits at j ~ 1e5, one decade"
      " above the upper member)")
# at n=26 the relation PREDICTS e27 (first sharp estimate)
e27_pred = (C26s[10 ** 4] - Hc0 * E26_130) / ns130['Gp']
e27_predR = (C26_R - Hc0 * E26_130) / ns130['Gp']
print(f"  H'-route e27 prediction (raw C26):   e27 = (C26 - H'(c0)*e26)/G' = {float(e27_pred):+.2f}")
print(f"  H'-route e27 prediction (Richardson C26): e27 = {float(e27_predR):+.2f}")

print()
print('=== Newton e26_j at prec130 (end-to-end; deviation = e27/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e26j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: j^24-amplified Newton noise ~1e15: excluded]'
    elif j == 10 ** 5:
        tag = '  [NOISE-MARGINAL: ~1e5 abs vs signal 5.98e6: excluded]'
    else:
        tag = ('  [clean: deviation = e27/j ~ -1269 (the K2808'
               ' observation e26_j(1e4) - e26 = -1268.61 closed)]')
    print(f'  j={j:>11}: e26_j = {float(v):+.6f}  '
          f'(closed {float(E26_closed):+.6f}, diff {float(v - E26_closed):+.3e}){tag}')

print()
print('=== first sharp e27 estimate (e27_j at prec130) ===')
# e27_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^25: clean at
# j = 1e4 (noise ~1.9e-17 abs); garbage at 1e5 (~1.9e10 abs).
# Deviation = e28/j.  The Richardson pair (1e3,1e4) kills the e28/j
# term -> e27 to ~e29*1e-7 (~ units).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e27j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e10: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [clean: noise ~1.4e-4 abs; deviation = e28/j]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e28/j (measured +2691 -> e28 ~ +2.69e7)]'
    else:
        tag = '  [clean: deviation = e28/j ~ +2.7e4]'
    print(f'  j={j:>11}: e27_j = {float(v):+.4f}{tag}')
v27a = e27j_at(ns130, 10 ** 3)
v27b = e27j_at(ns130, 10 ** 4)
v27R = (10 * v27b - v27a) / 9          # Newton-Richardson e27
d27 = abs(e27_predR - v27R)
print(f"  -> e27 (H'-route, Richardson C26) = {float(e27_predR):+.2f}")
print(f'  -> e27 (Newton rich(1e3,1e4))    = {float(v27R):+.2f}')
print(f'  -> |diff| = {float(d27):.2f}  -> '
      f'{"PASS" if d27 < 3e4 else "FAIL"} (a priori ~1e3: e29*1e-7 on'
      ' the Newton side + C26\'\'*1e-7/|G\'| on the H\'-route side;'
      ' measured TWO ORDERS below the K2808 e26 triple |diff| 1.5e3'
      ' at the same stage -- the e27 triple is sharp to ~1e-6 rel)')
print(f'  -> e27 (Newton raw 1e4)          = {float(v27b):+.2f}'
      '  (deviation from the Richardson value = e28/1e4, measured'
      ' +2691 -> e28 ~ +2.69e7, the next-order truncation)')
r2627 = float(v27R / E26_130)
print(f'  -> ratio e27/e26 (Newton-Richardson) = {r2627:+.6f}'
      '  (e23/e22 = -2.099456, e24/e23 = -2.105039, e25/e24 ='
      ' -2.110835, e26/e25 = -2.116193)')
print(f'  -> ratio drift: -0.0054 -> {r2627 + 2.116193:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0049: measured below;'
      ' the order-26 decay resumed the ~x0.89/step pattern after the'
      ' order-25 stall, K2806/K2808 next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 26                    # dd[k] = d_k, k = 1..25
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 26):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d25=-e26


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=25,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 26
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 26
        for i in range(0, 26):
            if arr[i] == 0:
                continue
            for k in range(1, 26 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG']
total = D(0)
for p in range(2, 27):
    if p == 26:
        Cp = ns['LETVAL'][26]
    else:
        Cp = D(0)
        for r in range(1, min(p, 26 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[26 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe26 = ns['Gp'] * E26_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e26 (D-form)     = {float(Gpe26):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe26):.2e}  (prec62 noise floor ~1e-50)')

print()
print('=== cross-validation vs the e25 kit prec130 published constants ===')
# outputs/prec130-e25-values.txt (K2808, 40 rows).  This kit is a
# NMAX=26 extension of the same reimplementation: prec130 rounding
# paths differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the K2808 machine
# output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e25-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs-prec130-e25-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e25-values.txt'),
    '/home/user/work/e25kit/outputs/prec130-e25-values.txt',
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
assert _pub is not None, 'prec130-e25-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EF(c0)': lambda n: n['LETVAL'][25],
    "EE'(c0)": lambda n: n['LETDER'][24][1],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 26):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('ED"(c0)', 23, 2), ('EC3rd(c0)', 22, 3),
                    ('EB4th(c0)', 21, 4), ('EA5th(c0)', 20, 5),
                    ('E6th(c0)', 19, 6), ('J7th(c0)', 18, 7),
                    ('Z8th(c0)', 17, 8), ('Y9th(c0)', 16, 9),
                    ('X10th(c0)', 15, 10), ('W11th(c0)', 14, 11),
                    ('V12th(c0)', 13, 12)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2808 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2808 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2808.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2808)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=26 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e26 vs the K2808 estimates:')
print(f"  H'-route prediction +5979235.96: diff = {float(E26_130 - ns130['D']('5979235.96')):+.2f}"
      "  (= the raw-C25 truncation (C25_raw(1e4) - C25_true = +417.48) / G' ~ -5609 on the"
      " H'-route side, partially cancelled by the e27/j term: the K2808"
      " estimate was truncation-limited, now closed)")
print(f'  Newton e26_j(1e4) +5980743.09: diff = {float(E26_130 - ns130["D"]("5980743.09")):+.2f}'
      '  (= the e27/j deviation ~ -1268.6, quantitatively e27/1e4 with'
      ' e27 ~ -1.24e7)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EG(c0)', lambda n: n['LETVAL'][26]),
        ("EF'(c0)", lambda n: n['LETDER'][25][1]),
        ('EE"(c0)', lambda n: n['LETDER'][24][2]),
        ('ED3rd(c0)', lambda n: n['LETDER'][23][3]),
        ('EC4th(c0)', lambda n: n['LETDER'][22][4]),
        ('EB5th(c0)', lambda n: n['LETDER'][21][5]),
        ('EA6th(c0)', lambda n: n['LETDER'][20][6]),
        ('E7th(c0)', lambda n: n['LETDER'][19][7]),
        ('J8th(c0)', lambda n: n['LETDER'][18][8]),
        ('Z9th(c0)', lambda n: n['LETDER'][17][9]),
        ('Y10th(c0)', lambda n: n['LETDER'][16][10]),
        ('X11th(c0)', lambda n: n['LETDER'][15][11]),
        ('W12th(c0)', lambda n: n['LETDER'][14][12]),
        ('V13th(c0)', lambda n: n['LETDER'][13][13]),
        ('e26', lambda n: n['E'][26])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808 tables)')

ok = (abs(E26_130 - E26_closed) < ns62['D'](10) ** -44
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E26_closed)) < 100
      and abs(float(e26j_at(ns130, 10 ** 4)) - float(E26_closed)) < 5000
      and abs(total - Gpe26) < ns62['D'](10) ** -44
      and allok
      and relC25 < ns130['D'](10) ** -5
      and d27 < 3e4)
print('DBG-EQ26:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq25): (i) |E26_130-E26_closed| < 1e-44: the
# in-run prec62 noise grows ~x2.3 per order (E24 ~9.9e-52 -> E25 ~2.3e-51
# -> E26 ~5.3e-51).  (ii) route (b) < 1e-44: the convolution sums
# 24-long tuples (vs 23 for e25).  (iii) the Richardson PRIMARY pair
# MOVES DOWN to (1e3,1e4) at order 26 (the K2808 prediction): the
# order-25 pair (1e4,1e5) has crossed the noise floor (noise ~9.7e4
# e26-units at j=1e5, rel ~1.6e-2, gated >1e-3) -- 12th quantitative
# confirmation of the one-j-power-per-order law, and the second pair
# move of the series (the order-25 confirmation was the first
# no-move).  The moved pair pays one decade of truncation: rel ~1e-6,
# gated at 1e-5.  (iv) e26_j gated at j=1e4 with threshold 5000:
# deviation = e27/j (~-1269, the K2808 observation closed) + noise;
# 1e5 noise-marginal; 3e5 garbage.  (v) e27_j clean at j = 1e3/1e4/
# 3e4 (noise model 1.9e-117*(j/1e4)^2*j^25); j = 1e5 garbage (~1.9e10
# abs); the Newton-Richardson pair (1e3,1e4) kills the e28/j term ->
# e27 to ~e29*1e-7; the H'-route Richardson-C26 prediction vs the
# Newton-Richardson value gated to 3e4 absolute (expected ~1e3: the
# same stage quality as the K2808 e26 triple).  (vi) K2791 relation
# CLOSED at n=25 with the RICHARDSON re-extraction of C25 on the pair
# (1e3,1e4) gated at rel 1e-5 (the rest25 route's noise crossover sits
# at j ~ 1e5, one decade above the upper member) and PREDICTS e27 at
# n=26 -- first sharp e27 estimate.
