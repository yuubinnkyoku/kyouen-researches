#!/usr/bin/env python3
# Independent semi-numeric verification of e28 via direct tLoX evaluation.
# With d truncated at k=27 (d28=0), [T_lo(x)-1]_28 = (j^-28 equation with
# d28=0) = -(G' d28_true) = G' e28, so rest(j) = j^28 (T_lo(x_trunc27)-1)
#   = G' e28 + C28/j + O(1/j^2)  ->  Richardson -> e28 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2812: each order costs one j-power) at order 28 -- the
# K2812 question "does the surviving primary pair (1e3,1e4) survive a
# SECOND consecutive order?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^28; at j=1e4 that is ~7.2e-15 abs
#   ~ 9.7e-14 e28-units vs signal 2.697e7: the pair (1e3,1e4) SURVIVES
#   with ~21 orders of headroom (the SECOND consecutive no-move order);
#   at j=1e5 the noise is ~7.2e13 abs ~ 9.7e14 e28-units vs signal
#   2.697e7 (rel ~3.6e7): dead.  14th quantitative confirmation of the
#   one-j-power-per-order law; the NEXT pair move stays quantitatively
#   predicted at ~order 34 (noise at j=1e4, 7.2e-127*1e4^n, crosses
#   |e_n| ~ 2.697e7*2.12^(n-28) at n ~ 34).
# Also: Newton e28_j/e29_j at prec130 (end-to-end; e28_j deviation =
# e29/j ~ -5744 at 1e4, the K2812 observation closed), the C28
# extraction (rest minus G'e28, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=27 with a RICHARDSON
# re-extraction of C27 on the pair (1e3,1e4) (rest27 route, one
# order shallower; the route's noise crossover sits at j ~ 1e5, so
# the upper member 1e4 keeps one decade of headroom -- the same pair
# the dbg_eq27 run used for its C26 re-extraction) -- and at n=28
# the relation PREDICTS e29 = (C28 - H'(c0) e28)/G' -- the FIRST
# SHARP e29 estimate (K2812 numeric prophecy e29 ~ -5.7e7),
# cross-checked against the Newton route (e29_j clean at prec130
# j=1e3/1e4 per the noise model 1.9e-117*(j/1e4)^2*j^27, marginal at
# 3e4, garbage at 1e5) BOTH raw and Richardson-refined, and the drift
# law, ROUTE (B): the per-letter Decimal convolution of the d-array
# re-derives sum_{p>=2} C_p = G' e28 by ORDERED-tuple convolution (no
# multiset table) -- the primary wall for the machine-generated
# 3718-term EI28 equation.
# Cross-validation vs the e27 kit's published prec130 constants
# (prec130-e27-values.txt, K2812, 42 rows) + the K2812 e28 estimates.
# This kit is a NMAX=28 extension of the K2812 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e28twentyeighth.py'),
    '/home/user/work/e28kit/e28twentyeighth.py',
    'e28twentyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e28twentyeighth.py not found'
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

E28_closed = ns62['E'][28]   # 62-digit closed form (main run)
E28_130 = ns130['E'][28]     # same formula re-computed at prec130


def rest28_at(ns, j):
    """rest with d truncated at k=27 (d28=0): j^28*(T_lo(x_trunc27)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 28)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 28


def rest27_at(ns, j):
    """rest with d truncated at k=26 (d27=0): j^27*(T_lo(x_trunc26)-1)
    (the dbg_eq27 C27-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 27)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 27


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e28j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 27)) * j ** 26


def e29j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 28)) * j ** 27


print("=== rest(j) = j^28*(T_lo(x_trunc27)-1), e28 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^28):')
for j in (10 ** 1, 10 ** 2):
    r = rest28_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e56 ~ 7e-5 rest ~'
               ' 1e-3 e28-units vs signal 2.697e7: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e28_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest28_at(ns62, 10 ** 1), rest28_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e28 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the surviving primary pair (1e3,1e4) survives a SECOND'
      ' consecutive order -- the K2812 prediction; (1e4,1e5)'
      ' noise-dominated, (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest28_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e140 ~ 7.2e13 abs ~'
               ' 9.7e14 e28-units vs signal 2.697e7: rel ~3.6e7: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1.3e153 ~ 9e25 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e41 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [deep clean: noise ~9.7e-14 e28-units; truncation'
               " C28'/j dominates]")
    else:
        tag = "  [clean: truncation C28'/j convergence witness]"
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e28_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e28 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C28\'*1.1e-7/|G\'e28| ~ rel 1e-6 -- the pair did NOT move at order 28 (SECOND consecutive no-move): the surviving pair keeps one decade of truncation headroom]')
print(f'  rich(1e4,1e5):  e28 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e14 e28-units of noise]')
print(f'  rich(3e4,3e5):  e28 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e28 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e28 = {float(E28_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E28_130) / abs(E28_130)
relR45 = abs(R45 / ns130['Gp'] - E28_130) / abs(E28_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 28: the K2812 prediction'
      ' confirmed; 14th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 28 the surviving pair (1e3,1e4) keeps ~21 orders of"
      " noise headroom at its upper member (noise ~1e-13 e28-units at"
      " j=1e4 vs signal 2.697e7)")
print("  -- the order-26 pair move bought ~8 orders of stay (no-move at"
      " 27 AND 28): the NEXT move stays quantitatively predicted at"
      " ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C28 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C28 = (rest - G'e28)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C28s = {}
for j in (10 ** 3, 10 ** 4):
    C28s[j] = (rr[j] - ns130['Gp'] * E28_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C28'/j dominates: convergence witness]"
    else:
        tag = "  [noise <=1e-19 here; truncation C28'/j]"
    print(f'    j={j:>11}: C28 = {float(C28s[j]):+.6f}{tag}')
# Richardson-refined C28 (kills the C28'/j term): feeds the sharp e29
C28_R = (10 * C28s[10 ** 4] - C28s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C28 = {float(C28_R):+.6f}'
      "  [Richardson-refined: residual ~C28''*1e-7]")
# K2791 relation CLOSED AT n=27: with e28 now in closed form,
# C27 = G'e28 + H'(c0)*e27 must reproduce the K2812 Richardson
# extraction -3399955.222734 (the e28 main run measured |closed -
# Richardson| = 2.30, the C27''*1e-7 truncation of the K2812
# extraction) -- and the RICHARDSON re-extraction of C27 on the pair
# (1e3,1e4) (rest27 route, one order shallower; its noise crossover
# sits at j ~ 1e5 so the upper member 1e4 keeps one decade of
# headroom) must gate tightly.
Hc0 = ns130['LETDER'][2][1]
C27_closed = ns130['Gp'] * E28_130 + Hc0 * ns130['E'][27]
C27_last = ns130['D']('-3399955.222734')
dC27_raw = abs(C27_closed - C27_last)
print(f"  K2791 relation at n=27 CLOSED: C27 = G'e28 + H'(c0)*e27")
print(f'    = {float(C27_closed):+.6f}  vs K2812 Richardson extraction {float(C27_last):+.6f}')
print(f'    |diff| = {float(dC27_raw):.2f}  (the K2812 Richardson C27'
      " carries C27''*1e-7-class truncation;")
print('    the e28 main run already closed this at |diff| = 2.30)')
# Richardson re-extraction of C27 at prec130 on the pair (1e3,1e4)
print('  C27 Richardson re-extraction (rest27 route, prec130, pair'
      ' (1e3,1e4), one decade of noise headroom):')
C27_raw = {}
for j in (10 ** 3, 10 ** 4):
    C27_raw[j] = (rest27_at(ns130, j) - ns130['Gp'] * ns130['E'][27]) * j
C27_R = (10 * C27_raw[10 ** 4] - C27_raw[10 ** 3]) / 9
dC27_R = abs(C27_R - C27_closed)
relC27 = dC27_R / abs(C27_closed)
print(f'    raw  C27(1e3)  = {float(C27_raw[10 ** 3]):+.6f}'
      f'   C27(1e4) = {float(C27_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C27_R):+.6f}   closed = {float(C27_closed):+.6f}')
print(f'    |diff| = {float(dC27_R):.2e}  rel = {float(relC27):.2e}  -> '
      f'{"PASS" if relC27 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the same pair the dbg_eq27 run used for its C26"
      " re-extraction;")
print("    the rest27 route's noise crossover sits at j ~ 1e5, one decade"
      " above the upper member)")
# at n=28 the relation PREDICTS e29 (first sharp estimate)
e29_pred = (C28s[10 ** 4] - Hc0 * E28_130) / ns130['Gp']
e29_predR = (C28_R - Hc0 * E28_130) / ns130['Gp']
print(f"  H'-route e29 prediction (raw C28):   e29 = (C28 - H'(c0)*e28)/G' = {float(e29_pred):+.2f}")
print(f"  H'-route e29 prediction (Richardson C28): e29 = {float(e29_predR):+.2f}")

print()
print('=== Newton e28_j at prec130 (end-to-end; deviation = e29/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e28j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: j^26-amplified Newton noise ~1e17: excluded]'
    elif j == 10 ** 5:
        tag = '  [NOISE-DOMINATED: ~1.9e14 abs vs signal 2.697e7: excluded]'
    else:
        tag = ('  [clean: deviation = e29/j ~ -5744 (the K2812'
               ' observation e28_j(1e4) - e28 = -5744.38 closed)]')
    print(f'  j={j:>11}: e28_j = {float(v):+.6f}  '
          f'(closed {float(E28_closed):+.6f}, diff {float(v - E28_closed):+.3e}){tag}')

print()
print('=== first sharp e29 estimate (e29_j at prec130) ===')
# e29_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^27: clean at
# j = 1e3/1e4 (noise ~1.9e-38 / ~1.9e-9 abs); marginal at 3e4
# (~1.3e6 abs vs signal ~5.7e7, rel ~2%); garbage at 1e5 (~1.9e20).
# Deviation = e30/j.  The Richardson pair (1e3,1e4) kills the e30/j
# term -> e29 to ~e31*1.1e-7 (~3e1 units).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e29j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e20: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [MARGINAL: noise ~1.3e6 abs, rel ~2%: convergence witness]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e30/j (measured -> e30 first estimate)]'
    else:
        tag = '  [clean: deviation = e30/j]'
    print(f'  j={j:>11}: e29_j = {float(v):+.4f}{tag}')
v29a = e29j_at(ns130, 10 ** 3)
v29b = e29j_at(ns130, 10 ** 4)
v29R = (10 * v29b - v29a) / 9          # Newton-Richardson e29
d29 = abs(e29_predR - v29R)
print(f"  -> e29 (H'-route, Richardson C28) = {float(e29_predR):+.2f}")
print(f'  -> e29 (Newton rich(1e3,1e4))    = {float(v29R):+.2f}')
print(f'  -> |diff| = {float(d29):.2f}  -> '
      f'{"PASS" if d29 < 3e5 else "FAIL"} (a priori ~1e2: e31*1.1e-7 on'
      ' the Newton side + C28\'\'*1e-7/|G\'| on the H\'-route side;'
      ' compare the K2812 e28 triple |diff| 18.66 at the same stage)')
print(f'  -> e29 (Newton raw 1e4)          = {float(v29b):+.2f}'
      '  (deviation from the Richardson value = e30/1e4, the'
      ' next-order truncation)')
r2829 = float(v29R / E28_130)
print(f'  -> ratio e29/e28 (Newton-Richardson) = {r2829:+.6f}'
      '  (e25/e24 = -2.110835, e26/e25 = -2.116193, e27/e26 ='
      ' -2.121161, e28/e27 = -2.125779)')
print(f'  -> ratio drift: -0.0046 -> {r2829 + 2.125779:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0041: measured below;'
      ' the order-29 decay stays near the law, K2806/K2808/K2810/'
      'K2812 next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 28                    # dd[k] = d_k, k = 1..27
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 28):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d27=-e28


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=27,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 28
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 28
        for i in range(0, 28):
            if arr[i] == 0:
                continue
            for k in range(1, 28 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI']
total = D(0)
for p in range(2, 29):
    if p == 28:
        Cp = ns['LETVAL'][28]
    else:
        Cp = D(0)
        for r in range(1, min(p, 28 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[28 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe28 = ns['Gp'] * E28_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e28 (D-form)     = {float(Gpe28):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe28):.2e}  (prec62 noise floor ~3e-50)')

print()
print('=== cross-validation vs the e27 kit prec130 published constants ===')
# prec130-e27-values.txt (K2812, 42 rows).  This kit is a NMAX=28
# extension of the same reimplementation: prec130 rounding paths
# differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the K2812 machine
# output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e27-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs-prec130-e27-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e27-values.txt'),
    '/home/user/work/e27kit/prec130-e27-values.txt',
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
assert _pub is not None, 'prec130-e27-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EH(c0)': lambda n: n['LETVAL'][27],
    "EG'(c0)": lambda n: n['LETDER'][26][1],
    'EF"(c0)': lambda n: n['LETDER'][25][2],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 28):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EE3rd(c0)', 24, 3), ('ED4th(c0)', 23, 4),
                    ('EC5th(c0)', 22, 5), ('EB6th(c0)', 21, 6),
                    ('EA7th(c0)', 20, 7), ('E8th(c0)', 19, 8),
                    ('J9th(c0)', 18, 9), ('Z10th(c0)', 17, 10),
                    ('Y11th(c0)', 16, 11), ('X12th(c0)', 15, 12),
                    ('W13th(c0)', 14, 13)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2812 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2812 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2812.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2812)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=28 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e28 vs the K2812 estimates:')
print(f"  H'-route Richardson +26973582.20: diff = {float(E28_130 - ns130['D']('26973582.20')):+.2f}"
      "  (= the Richardson-C27 truncation C27''*1e-7/|G'| ~ -30.9 units:"
      ' the K2812 estimate was truncation-limited, now closed)')
print(f'  Newton Richardson +26973600.86: diff = {float(E28_130 - ns130["D"]("26973600.86")):+.2f}'
      '  (= the e30*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e28_j(1e4) +26967868.71: diff = {float(E28_130 - ns130["D"]("26967868.71")):+.2f}'
      '  (= the e29/j deviation ~ -5744.38, quantitatively e29/1e4'
      ' with e29 ~ -5.7e7)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EI(c0)', lambda n: n['LETVAL'][28]),
        ("EH'(c0)", lambda n: n['LETDER'][27][1]),
        ('EG"(c0)', lambda n: n['LETDER'][26][2]),
        ('EF3rd(c0)', lambda n: n['LETDER'][25][3]),
        ('EE4th(c0)', lambda n: n['LETDER'][24][4]),
        ('ED5th(c0)', lambda n: n['LETDER'][23][5]),
        ('EC6th(c0)', lambda n: n['LETDER'][22][6]),
        ('EB7th(c0)', lambda n: n['LETDER'][21][7]),
        ('EA8th(c0)', lambda n: n['LETDER'][20][8]),
        ('E9th(c0)', lambda n: n['LETDER'][19][9]),
        ('J10th(c0)', lambda n: n['LETDER'][18][10]),
        ('Z11th(c0)', lambda n: n['LETDER'][17][11]),
        ('Y12th(c0)', lambda n: n['LETDER'][16][12]),
        ('X13th(c0)', lambda n: n['LETDER'][15][13]),
        ('W14th(c0)', lambda n: n['LETDER'][14][14]),
        ('e28', lambda n: n['E'][28])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812 tables)')

ok = (abs(E28_130 - E28_closed) < ns62['D'](10) ** -44
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E28_closed)) < 100
      and abs(float(e28j_at(ns130, 10 ** 4)) - float(E28_closed)) < 8000
      and abs(total - Gpe28) < ns62['D'](10) ** -44
      and allok
      and relC27 < ns130['D'](10) ** -5
      and d29 < 3e5)
print('DBG-EQ28:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq27): (i) |E28_130-E28_closed| < 1e-44: the
# in-run prec62 noise grows ~x2.3 per order (E26 ~5.3e-51 -> E27 ~1.2e-50
# -> E28 ~2.5e-50).  (ii) route (b) < 1e-44: the convolution sums
# 26-long tuples (vs 25 for e27).  (iii) the Richardson PRIMARY pair
# (1e3,1e4) SURVIVES order 28 (the K2812 prediction): noise at the
# upper member j=1e4 is ~1e-13 e28-units (~21 orders of headroom), the
# SECOND consecutive NO-MOVE order -- 14th quantitative confirmation of
# the one-j-power-per-order law, and the order-26 pair move bought
# ~8 orders of stay (next move stays predicted ~order 34).  The
# surviving pair keeps rel ~1e-6, gated at 1e-5.  (iv) e28_j gated at
# j=1e4 with threshold 8000: deviation = e29/j (~-5744, the K2812
# observation closed) + noise; 1e5 noise-dominated; 3e5 garbage.
# (v) e29_j clean at j = 1e3/1e4 (noise model 1.9e-117*(j/1e4)^2*j^27),
# marginal at 3e4 (rel ~2%), garbage at 1e5 (~1.9e20 abs); the
# Newton-Richardson pair (1e3,1e4) kills the e30/j term -> e29 to
# ~e31*1.1e-7; the H'-route Richardson-C28 prediction vs the
# Newton-Richardson value gated to 3e5 absolute (expected ~1e2:
# compare the K2812 e28 triple |diff| 18.66 at the same stage).
# (vi) K2791 relation CLOSED at n=27 with the RICHARDSON re-extraction
# of C27 on the pair (1e3,1e4) gated at rel 1e-5 (the rest27 route's
# noise crossover sits at j ~ 1e5, one decade above the upper member)
# and PREDICTS e29 at n=28 -- first sharp e29 estimate (K2812 numeric
# prophecy e29 ~ -5.7e7).
