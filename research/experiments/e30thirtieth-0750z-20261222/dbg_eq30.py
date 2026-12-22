#!/usr/bin/env python3
# Independent semi-numeric verification of e30 via direct tLoX evaluation.
# With d truncated at k=29 (d30=0), [T_lo(x)-1]_30 = (j^-30 equation with
# d30=0) = -(G' d30_true) = G' e30, so rest(j) = j^30 (T_lo(x_trunc29)-1)
#   = G' e30 + C30/j + O(1/j^2)  ->  Richardson -> e30 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2816: each order costs one j-power) at order 30 -- the
# K2816 question "does the surviving primary pair (1e3,1e4) survive a
# FOURTH consecutive order?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^30; at j=1e4 that is ~7.2e-7 abs
#   ~ 9.7e-6 e30-units vs signal 1.226e8: the pair (1e3,1e4) SURVIVES
#   with ~13 orders of headroom (the FOURTH consecutive no-move order);
#   at j=1e5 the noise is ~7.2e23 abs ~ 9.7e24 e30-units vs signal
#   1.226e8 (rel ~ 8e16): dead.  16th quantitative confirmation of the
#   one-j-power-per-order law; the NEXT pair move stays quantitatively
#   predicted at ~order 34 (noise at j=1e4, 7.2e-127*1e4^n, crosses
#   |e_n| ~ 1.226e8*2.13^(n-30) at n ~ 34).
# Also: Newton e30_j/e31_j at prec130 (end-to-end; e30_j deviation =
# e31/j ~ -2.6e4 at 1e4, the K2816 observation closed), the C30
# extraction (rest minus G'e30, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=29 with a RICHARDSON
# re-extraction of C29 on the pair (1e3,1e4) (rest29 route, one
# order shallower; the route's noise crossover sits at j ~ 4e4, so
# the upper member 1e4 keeps noise headroom) -- and at n=30 the
# relation PREDICTS e31 = (C30 - H'(c0) e30)/G' -- the FIRST SHARP
# e31 estimate (K2816 numeric prophecy e31 ~ -2.6e8), cross-checked
# against the Newton route (e31_j clean at prec130 j=1e3/1e4 per the
# noise model 1.9e-117*(j/1e4)^2*j^29, noise-dead at 3e4, garbage at
# 1e5) BOTH raw and Richardson-refined, and the drift law, ROUTE (B):
# the per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e30 by ORDERED-tuple convolution (no multiset
# table) -- the primary wall for the machine-generated 5604-term EK30
# equation.
# Cross-validation vs the e29 kit's published prec130 constants
# (prec130-e29-values.txt, K2816, 45 rows) + the K2816 e30 estimates.
# This kit is a NMAX=30 extension of the K2816 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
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

E30_closed = ns62['E'][30]   # 62-digit closed form (main run)
E30_130 = ns130['E'][30]     # same formula re-computed at prec130


def rest30_at(ns, j):
    """rest with d truncated at k=29 (d30=0): j^30*(T_lo(x_trunc29)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 30)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 30


def rest29_at(ns, j):
    """rest with d truncated at k=28 (d29=0): j^29*(T_lo(x_trunc28)-1)
    (the dbg_eq29 C29-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 29)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 29


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e30j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 29)) * j ** 28


def e31j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 30)) * j ** 29


print("=== rest(j) = j^30*(T_lo(x_trunc29)-1), e30 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^30):')
for j in (10 ** 1, 10 ** 2):
    r = rest30_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e60 ~ 7.2e-1 rest ~'
               ' 9.7 e30-units vs signal 1.226e8: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e30_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest30_at(ns62, 10 ** 1), rest30_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e30 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the surviving primary pair (1e3,1e4) survives a FOURTH'
      ' consecutive order -- the K2816 prediction; (1e4,1e5)'
      ' noise-dominated, (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest30_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e150 ~ 7.2e23 abs ~'
               ' 9.7e24 e30-units vs signal 1.226e8: rel ~ 8e16: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*2e164 ~ 1.4e38 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e53 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [deep clean: noise ~9.7e-6 e30-units; truncation'
               " C30'/j dominates]")
    else:
        tag = "  [clean: truncation C30'/j convergence witness]"
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e30_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e30 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C30'
      "'*1.1e-7/|G'e30| ~ rel 1e-6 -- the pair did NOT move at order 30"
      ' (FOURTH consecutive no-move): the surviving pair keeps one decade'
      ' of truncation headroom]')
print(f'  rich(1e4,1e5):  e30 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e24 e30-units of noise]')
print(f'  rich(3e4,3e5):  e30 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e30 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e30 = {float(E30_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E30_130) / abs(E30_130)
relR45 = abs(R45 / ns130['Gp'] - E30_130) / abs(E30_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 30: the K2816 prediction'
      ' confirmed; 16th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 30 the surviving pair (1e3,1e4) keeps ~13 orders of"
      " noise headroom at its upper member (noise ~1e-5 e30-units at"
      " j=1e4 vs signal 1.226e8)")
print("  -- the order-26 pair move bought ~8 orders of stay (no-move at"
      " 27, 28, 29 AND 30): the NEXT move stays quantitatively predicted"
      " at ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C30 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C30 = (rest - G'e30)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C30s = {}
for j in (10 ** 3, 10 ** 4):
    C30s[j] = (rr[j] - ns130['Gp'] * E30_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C30'/j dominates: convergence witness]"
    else:
        tag = "  [noise <=1e-15 here; truncation C30'/j]"
    print(f'    j={j:>11}: C30 = {float(C30s[j]):+.6f}{tag}')
# Richardson-refined C30 (kills the C30'/j term): feeds the sharp e31
C30_R = (10 * C30s[10 ** 4] - C30s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C30 = {float(C30_R):+.6f}'
      "  [Richardson-refined: residual ~C30''*1e-7]")
# K2791 relation CLOSED AT n=29: with e30 now in closed form,
# C29 = G'e30 + H'(c0)*e29 must reproduce the K2816 Richardson
# extraction -15430880.079484 (the e30 main run measured |closed -
# Richardson| = 10.48, the C29''*1e-7 truncation of the K2816
# extraction) -- and the RICHARDSON re-extraction of C29 on the pair
# (1e3,1e4) (rest29 route, one order shallower; its noise crossover
# sits at j ~ 4e4 so the upper member 1e4 keeps noise headroom) must
# gate tightly.
Hc0 = ns130['LETDER'][2][1]
C29_closed = ns130['Gp'] * E30_130 + Hc0 * ns130['E'][29]
C29_last = ns130['D']('-15430880.079484')
dC29_raw = abs(C29_closed - C29_last)
print("  K2791 relation at n=29 CLOSED: C29 = G'e30 + H'(c0)*e29")
print(f'    = {float(C29_closed):+.6f}  vs K2816 Richardson extraction {float(C29_last):+.6f}')
print(f'    |diff| = {float(dC29_raw):.2f}  (the K2816 Richardson C29'
      " carries C29''*1e-7-class truncation;")
print('    the e30 main run already closed this at |diff| = 10.48)')
# Richardson re-extraction of C29 at prec130 on the pair (1e3,1e4)
print('  C29 Richardson re-extraction (rest29 route, prec130, pair'
      ' (1e3,1e4), noise headroom at the upper member):')
C29_raw = {}
for j in (10 ** 3, 10 ** 4):
    C29_raw[j] = (rest29_at(ns130, j) - ns130['Gp'] * ns130['E'][29]) * j
C29_R = (10 * C29_raw[10 ** 4] - C29_raw[10 ** 3]) / 9
dC29_R = abs(C29_R - C29_closed)
relC29 = dC29_R / abs(C29_closed)
print(f'    raw  C29(1e3)  = {float(C29_raw[10 ** 3]):+.6f}'
      f'   C29(1e4) = {float(C29_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C29_R):+.6f}   closed = {float(C29_closed):+.6f}')
print(f'    |diff| = {float(dC29_R):.2e}  rel = {float(relC29):.2e}  -> '
      f'{"PASS" if relC29 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the same pair the dbg_eq29 run used for its C28"
      " re-extraction;")
print("    the rest29 route's noise crossover sits at j ~ 4e4, above the"
      " upper member)")
# at n=30 the relation PREDICTS e31 (first sharp estimate)
e31_pred = (C30s[10 ** 4] - Hc0 * E30_130) / ns130['Gp']
e31_predR = (C30_R - Hc0 * E30_130) / ns130['Gp']
print(f"  H'-route e31 prediction (raw C30):   e31 = (C30 - H'(c0)*e30)/G' = {float(e31_pred):+.2f}")
print(f"  H'-route e31 prediction (Richardson C30): e31 = {float(e31_predR):+.2f}")

print()
print('=== Newton e30_j at prec130 (end-to-end; deviation = e31/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e30j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: j^28-amplified Newton noise ~1e39: excluded]'
    elif j == 10 ** 5:
        tag = '  [NOISE-DOMINATED: ~1.9e25 abs vs signal 1.226e8: excluded]'
    else:
        tag = ('  [clean: deviation = e31/j ~ -2.6e4 (the K2816'
               ' observation e30_j(1e4) - e30 = -26208.33 closed)]')
    print(f'  j={j:>11}: e30_j = {float(v):+.6f}  '
          f'(closed {float(E30_closed):+.6f}, diff {float(v - E30_closed):+.3e}){tag}')

print()
print('=== first sharp e31 estimate (e31_j at prec130) ===')
# e31_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^29: clean at
# j = 1e3/1e4 (noise ~1.9e-32 / ~1.9e-1 abs); noise-dead at 3e4
# (~1.2e14 abs vs signal ~2.6e8, rel ~ 5e5); garbage at 1e5 (~1.9e30).
# Deviation = e32/j.  The Richardson pair (1e3,1e4) kills the e32/j
# term -> e31 to ~e33*1.1e-7 (~1e3 units).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e31j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e30: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~1.2e14 abs, rel ~ 5e5: witness]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e32/j (measured -> e32 first estimate)]'
    else:
        tag = '  [clean: deviation = e32/j]'
    print(f'  j={j:>11}: e31_j = {float(v):+.4f}{tag}')
v31a = e31j_at(ns130, 10 ** 3)
v31b = e31j_at(ns130, 10 ** 4)
v31R = (10 * v31b - v31a) / 9          # Newton-Richardson e31
d31 = abs(e31_predR - v31R)
print(f"  -> e31 (H'-route, Richardson C30) = {float(e31_predR):+.2f}")
print(f'  -> e31 (Newton rich(1e3,1e4))    = {float(v31R):+.2f}')
print(f'  -> |diff| = {float(d31):.2f}  -> '
      f'{"PASS" if d31 < 3e6 else "FAIL"} (a priori ~2e3: e33*1.1e-7 on'
      ' the Newton side + C30\u2033*1e-7/|G\u2032| on the H\u2032-route side;'
      ' compare the K2816 e30 triple |diff| 84.89 at the same stage)')
print(f'  -> e31 (Newton raw 1e4)          = {float(v31b):+.2f}'
      '  (deviation from the Richardson value = e32/1e4, the'
      ' next-order truncation)')
r3031 = float(v31R / E30_130)
print(f'  -> ratio e31/e30 (Newton-Richardson) = {r3031:+.6f}'
      '  (e26/e25 = -2.116193, e27/e26 = -2.121161, e28/e27 ='
      ' -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104)')
print(f'  -> ratio drift: -0.0040 -> {r3031 + 2.134104:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0036: measured below;'
      ' the order-30 decay stays near the law, K2806/K2808/K2810/'
      'K2812/K2814/K2816 next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 30                    # dd[k] = d_k, k = 1..29
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 30):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d29=-e30


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=29,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 30
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 30
        for i in range(0, 30):
            if arr[i] == 0:
                continue
            for k in range(1, 30 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK']
total = D(0)
for p in range(2, 31):
    if p == 30:
        Cp = ns['LETVAL'][30]
    else:
        Cp = D(0)
        for r in range(1, min(p, 30 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[30 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe30 = ns['Gp'] * E30_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e30 (D-form)     = {float(Gpe30):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe30):.2e}  (prec62 noise floor ~3e-50)')

print()
print('=== cross-validation vs the e29 kit prec130 published constants ===')
# prec130-e29-values.txt (K2816, 45 rows).  This kit is a NMAX=30
# extension of the same reimplementation: prec130 rounding paths
# differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the K2816 machine
# output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e29-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'out-prec130-e29-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e29-values.txt'),
    '/home/user/work/e29kit/outputs/prec130-e29-values.txt',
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
assert _pub is not None, 'prec130-e29-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EJ(c0)': lambda n: n['LETVAL'][29],
    "EI'(c0)": lambda n: n['LETDER'][28][1],
    "EH''(c0)": lambda n: n['LETDER'][27][2],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 30):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EG3rd(c0)', 26, 3), ('EF4th(c0)', 25, 4),
                    ('EE5th(c0)', 24, 5), ('ED6th(c0)', 23, 6),
                    ('EC7th(c0)', 22, 7), ('EB8th(c0)', 21, 8),
                    ('EA9th(c0)', 20, 9), ('E10th(c0)', 19, 10),
                    ('J11th(c0)', 18, 11), ('Z12th(c0)', 17, 12),
                    ('Y13th(c0)', 16, 13), ('X14th(c0)', 15, 14)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2816 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2816 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2816.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2816)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=30 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e30 vs the K2816 estimates:')
print(f"  H'-route Richardson +122617061.20: diff = {float(E30_130 - ns130['D']('122617061.20')):+.2f}"
      "  (= the Richardson-C29 truncation C29''*1e-7/|G'| ~ units of"
      ' truncation: the K2816 estimate was truncation-limited, now closed)')
print(f'  Newton Richardson +122617146.10: diff = {float(E30_130 - ns130["D"]("122617146.10")):+.2f}'
      '  (= the e32*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e30_j(1e4) +122590993.77: diff = {float(E30_130 - ns130["D"]("122590993.77")):+.2f}'
      '  (= the e31/j deviation ~ -2.6e4, quantitatively e31/1e4'
      ' with e31 ~ -2.6e8)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EK(c0)', lambda n: n['LETVAL'][30]),
        ("EJ'(c0)", lambda n: n['LETDER'][29][1]),
        ('EI"(c0)', lambda n: n['LETDER'][28][2]),
        ('EH3rd(c0)', lambda n: n['LETDER'][27][3]),
        ('EG4th(c0)', lambda n: n['LETDER'][26][4]),
        ('EF5th(c0)', lambda n: n['LETDER'][25][5]),
        ('EE6th(c0)', lambda n: n['LETDER'][24][6]),
        ('ED7th(c0)', lambda n: n['LETDER'][23][7]),
        ('EC8th(c0)', lambda n: n['LETDER'][22][8]),
        ('EB9th(c0)', lambda n: n['LETDER'][21][9]),
        ('EA10th(c0)', lambda n: n['LETDER'][20][10]),
        ('E11th(c0)', lambda n: n['LETDER'][19][11]),
        ('J12th(c0)', lambda n: n['LETDER'][18][12]),
        ('Z13th(c0)', lambda n: n['LETDER'][17][13]),
        ('Y14th(c0)', lambda n: n['LETDER'][16][14]),
        ('X15th(c0)', lambda n: n['LETDER'][15][15]),
        ('e30', lambda n: n['E'][30])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2816 tables)')

ok = (abs(E30_130 - E30_closed) < ns62['D'](10) ** -42
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E30_closed)) < 2000
      and abs(float(e30j_at(ns130, 10 ** 4)) - float(E30_closed)) < 50000
      and abs(total - Gpe30) < ns62['D'](10) ** -42
      and allok
      and relC29 < ns130['D'](10) ** -5
      and d31 < 3e6)
print('DBG-EQ30:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq29): (i) |E30_130-E30_closed| < 1e-42: the
# in-run prec62 noise grows ~x2.3 per order (E28 ~2.5e-50 -> E29 ~5.8e-50
# -> E30 ~1.3e-49).  (ii) route (b) < 1e-42: the convolution sums
# 28-long tuples (vs 27 for e29).  (iii) the Richardson PRIMARY pair
# (1e3,1e4) SURVIVES order 30 (the K2816 prediction): noise at the
# upper member j=1e4 is ~1e-5 e30-units (~13 orders of headroom), the
# FOURTH consecutive NO-MOVE order -- 16th quantitative confirmation of
# the one-j-power-per-order law, and the order-26 pair move bought
# ~8 orders of stay (next move stays predicted ~order 34).  The
# surviving pair keeps rel ~1e-6, gated at 1e-5.  (iv) e30_j gated at
# j=1e4 with threshold 50000: deviation = e31/j (~-26208, the K2816
# observation closed) + noise; 1e5 noise-dominated; 3e5 garbage.
# (v) e31_j clean at j = 1e3/1e4 (noise model 1.9e-117*(j/1e4)^2*j^29),
# noise-dead at 3e4 (rel ~ 5e5), garbage at 1e5 (~1.9e30 abs); the
# Newton-Richardson pair (1e3,1e4) kills the e32/j term -> e31 to
# ~e33*1.1e-7; the H'-route Richardson-C30 prediction vs the
# Newton-Richardson value gated to 3e6 absolute (expected ~2e3:
# compare the K2816 e30 triple |diff| 84.89 at the same stage).
# (vi) K2791 relation CLOSED at n=29 with the RICHARDSON re-extraction
# of C29 on the pair (1e3,1e4) gated at rel 1e-5 (the rest29 route's
# noise crossover sits at j ~ 4e4, above the upper member) and
# PREDICTS e31 at n=30 -- first sharp e31 estimate (K2816 numeric
# prophecy e31 ~ -2.6e8).
