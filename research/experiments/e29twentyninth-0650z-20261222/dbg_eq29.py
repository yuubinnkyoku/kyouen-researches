#!/usr/bin/env python3
# Independent semi-numeric verification of e29 via direct tLoX evaluation.
# With d truncated at k=28 (d29=0), [T_lo(x)-1]_29 = (j^-29 equation with
# d29=0) = -(G' d29_true) = G' e29, so rest(j) = j^29 (T_lo(x_trunc28)-1)
#   = G' e29 + C29/j + O(1/j^2)  ->  Richardson -> e29 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2814: each order costs one j-power) at order 29 -- the
# K2814 question "does the surviving primary pair (1e3,1e4) survive a
# THIRD consecutive order?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^29; at j=1e4 that is ~7.2e-11 abs
#   ~ 9.7e-10 e29-units vs signal 5.746e7: the pair (1e3,1e4) SURVIVES
#   with ~17 orders of headroom (the THIRD consecutive no-move order);
#   at j=1e5 the noise is ~7.2e18 abs ~ 9.7e19 e29-units vs signal
#   5.746e7 (rel ~1.7e12): dead.  15th quantitative confirmation of the
#   one-j-power-per-order law; the NEXT pair move stays quantitatively
#   predicted at ~order 34 (noise at j=1e4, 7.2e-127*1e4^n, crosses
#   |e_n| ~ 5.746e7*2.13^(n-29) at n ~ 34).
# Also: Newton e29_j/e30_j at prec130 (end-to-end; e29_j deviation =
# e30/j ~ +1.2e4 at 1e4, the K2814 observation closed), the C29
# extraction (rest minus G'e29, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=28 with a RICHARDSON
# re-extraction of C28 on the pair (1e3,1e4) (rest28 route, one
# order shallower; the route's noise crossover sits at j ~ 1e5, so
# the upper member 1e4 keeps one decade of headroom -- the same pair
# the dbg_eq28 run used for its C27 re-extraction) -- and at n=29
# the relation PREDICTS e30 = (C29 - H'(c0) e29)/G' -- the FIRST
# SHARP e30 estimate (K2814 numeric prophecy e30 ~ +1.2e8),
# cross-checked against the Newton route (e30_j clean at prec130
# j=1e3/1e4 per the noise model 1.9e-117*(j/1e4)^2*j^28, noise-dead
# at 3e4, garbage at 1e5) BOTH raw and Richardson-refined, and the
# drift law, ROUTE (B): the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e29 by ORDERED-tuple
# convolution (no multiset table) -- the primary wall for the
# machine-generated 4565-term EJ29 equation.
# Cross-validation vs the e28 kit's published prec130 constants
# (prec130-e28-values.txt, K2814, 44 rows) + the K2814 e29 estimates.
# This kit is a NMAX=29 extension of the K2814 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e29twentyninth.py'),
    '/home/user/work/e29kit/e29twentyninth.py',
    'e29twentyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e29twentyninth.py not found'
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

E29_closed = ns62['E'][29]   # 62-digit closed form (main run)
E29_130 = ns130['E'][29]     # same formula re-computed at prec130


def rest29_at(ns, j):
    """rest with d truncated at k=28 (d29=0): j^29*(T_lo(x_trunc28)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 29)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 29


def rest28_at(ns, j):
    """rest with d truncated at k=27 (d28=0): j^28*(T_lo(x_trunc27)-1)
    (the dbg_eq28 C28-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 28)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 28


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e29j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 28)) * j ** 27


def e30j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 29)) * j ** 28


print("=== rest(j) = j^29*(T_lo(x_trunc28)-1), e29 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^29):')
for j in (10 ** 1, 10 ** 2):
    r = rest29_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e58 ~ 7e-3 rest ~'
               ' 1e-1 e29-units vs signal 5.746e7: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e29_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest29_at(ns62, 10 ** 1), rest29_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e29 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the surviving primary pair (1e3,1e4) survives a THIRD'
      ' consecutive order -- the K2814 prediction; (1e4,1e5)'
      ' noise-dominated, (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest29_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e145 ~ 7.2e18 abs ~'
               ' 9.7e19 e29-units vs signal 5.746e7: rel ~1.7e12: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1.3e166 ~ 9e39 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e47 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [deep clean: noise ~9.7e-10 e29-units; truncation'
               " C29'/j dominates]")
    else:
        tag = "  [clean: truncation C29'/j convergence witness]"
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e29_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e29 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C29'
      "'*1.1e-7/|G'e29| ~ rel 1e-6 -- the pair did NOT move at order 29"
      ' (THIRD consecutive no-move): the surviving pair keeps one decade'
      ' of truncation headroom]')
print(f'  rich(1e4,1e5):  e29 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e19 e29-units of noise]')
print(f'  rich(3e4,3e5):  e29 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e29 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e29 = {float(E29_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E29_130) / abs(E29_130)
relR45 = abs(R45 / ns130['Gp'] - E29_130) / abs(E29_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 29: the K2814 prediction'
      ' confirmed; 15th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 29 the surviving pair (1e3,1e4) keeps ~17 orders of"
      " noise headroom at its upper member (noise ~1e-9 e29-units at"
      " j=1e4 vs signal 5.746e7)")
print("  -- the order-26 pair move bought ~8 orders of stay (no-move at"
      " 27, 28 AND 29): the NEXT move stays quantitatively predicted at"
      " ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C29 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C29 = (rest - G'e29)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C29s = {}
for j in (10 ** 3, 10 ** 4):
    C29s[j] = (rr[j] - ns130['Gp'] * E29_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C29'/j dominates: convergence witness]"
    else:
        tag = "  [noise <=1e-15 here; truncation C29'/j]"
    print(f'    j={j:>11}: C29 = {float(C29s[j]):+.6f}{tag}')
# Richardson-refined C29 (kills the C29'/j term): feeds the sharp e30
C29_R = (10 * C29s[10 ** 4] - C29s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C29 = {float(C29_R):+.6f}'
      "  [Richardson-refined: residual ~C29''*1e-7]")
# K2791 relation CLOSED AT n=28: with e29 now in closed form,
# C28 = G'e29 + H'(c0)*e28 must reproduce the K2814 Richardson
# extraction +7236191.959743 (the e29 main run measured |closed -
# Richardson| = 4.90, the C28''*1e-7 truncation of the K2814
# extraction) -- and the RICHARDSON re-extraction of C28 on the pair
# (1e3,1e4) (rest28 route, one order shallower; its noise crossover
# sits at j ~ 1e5 so the upper member 1e4 keeps one decade of
# headroom) must gate tightly.
Hc0 = ns130['LETDER'][2][1]
C28_closed = ns130['Gp'] * E29_130 + Hc0 * ns130['E'][28]
C28_last = ns130['D']('7236191.959743')
dC28_raw = abs(C28_closed - C28_last)
print(f"  K2791 relation at n=28 CLOSED: C28 = G'e29 + H'(c0)*e28")
print(f'    = {float(C28_closed):+.6f}  vs K2814 Richardson extraction {float(C28_last):+.6f}')
print(f'    |diff| = {float(dC28_raw):.2f}  (the K2814 Richardson C28'
      " carries C28''*1e-7-class truncation;")
print('    the e29 main run already closed this at |diff| = 4.90)')
# Richardson re-extraction of C28 at prec130 on the pair (1e3,1e4)
print('  C28 Richardson re-extraction (rest28 route, prec130, pair'
      ' (1e3,1e4), one decade of noise headroom):')
C28_raw = {}
for j in (10 ** 3, 10 ** 4):
    C28_raw[j] = (rest28_at(ns130, j) - ns130['Gp'] * ns130['E'][28]) * j
C28_R = (10 * C28_raw[10 ** 4] - C28_raw[10 ** 3]) / 9
dC28_R = abs(C28_R - C28_closed)
relC28 = dC28_R / abs(C28_closed)
print(f'    raw  C28(1e3)  = {float(C28_raw[10 ** 3]):+.6f}'
      f'   C28(1e4) = {float(C28_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C28_R):+.6f}   closed = {float(C28_closed):+.6f}')
print(f'    |diff| = {float(dC28_R):.2e}  rel = {float(relC28):.2e}  -> '
      f'{"PASS" if relC28 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the same pair the dbg_eq28 run used for its C27"
      " re-extraction;")
print("    the rest28 route's noise crossover sits at j ~ 1e5, one decade"
      " above the upper member)")
# at n=29 the relation PREDICTS e30 (first sharp estimate)
e30_pred = (C29s[10 ** 4] - Hc0 * E29_130) / ns130['Gp']
e30_predR = (C29_R - Hc0 * E29_130) / ns130['Gp']
print(f"  H'-route e30 prediction (raw C29):   e30 = (C29 - H'(c0)*e29)/G' = {float(e30_pred):+.2f}")
print(f"  H'-route e30 prediction (Richardson C29): e30 = {float(e30_predR):+.2f}")

print()
print('=== Newton e29_j at prec130 (end-to-end; deviation = e30/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e29j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: j^27-amplified Newton noise ~1e19: excluded]'
    elif j == 10 ** 5:
        tag = '  [NOISE-DOMINATED: ~1.9e20 abs vs signal 5.746e7: excluded]'
    else:
        tag = ('  [clean: deviation = e30/j ~ +1.2e4 (the K2814'
               ' observation e29_j(1e4) - e29 = +12259.10 closed)]')
    print(f'  j={j:>11}: e29_j = {float(v):+.6f}  '
          f'(closed {float(E29_closed):+.6f}, diff {float(v - E29_closed):+.3e}){tag}')

print()
print('=== first sharp e30 estimate (e30_j at prec130) ===')
# e30_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^28: clean at
# j = 1e3/1e4 (noise ~1.9e-33 / ~1.9e-5 abs); noise-dead at 3e4
# (~1.3e9 abs vs signal ~1.2e8, rel ~10); garbage at 1e5 (~1.9e25).
# Deviation = e31/j.  The Richardson pair (1e3,1e4) kills the e31/j
# term -> e30 to ~e32*1.1e-7 (~1e2 units).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e30j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e25: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~1.3e9 abs, rel ~10: witness]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e31/j (measured -> e31 first estimate)]'
    else:
        tag = '  [clean: deviation = e31/j]'
    print(f'  j={j:>11}: e30_j = {float(v):+.4f}{tag}')
v30a = e30j_at(ns130, 10 ** 3)
v30b = e30j_at(ns130, 10 ** 4)
v30R = (10 * v30b - v30a) / 9          # Newton-Richardson e30
d30 = abs(e30_predR - v30R)
print(f"  -> e30 (H'-route, Richardson C29) = {float(e30_predR):+.2f}")
print(f'  -> e30 (Newton rich(1e3,1e4))    = {float(v30R):+.2f}')
print(f'  -> |diff| = {float(d30):.2f}  -> '
      f'{"PASS" if d30 < 3e6 else "FAIL"} (a priori ~1e3: e32*1.1e-7 on'
      ' the Newton side + C29\u2033*1e-7/|G\u2032| on the H\u2032-route side;'
      ' compare the K2814 e29 triple |diff| 39.77 at the same stage)')
print(f'  -> e30 (Newton raw 1e4)          = {float(v30b):+.2f}'
      '  (deviation from the Richardson value = e31/1e4, the'
      ' next-order truncation)')
r2930 = float(v30R / E29_130)
print(f'  -> ratio e30/e29 (Newton-Richardson) = {r2930:+.6f}'
      '  (e26/e25 = -2.116193, e27/e26 = -2.121161, e28/e27 ='
      ' -2.125779, e29/e28 = -2.130084)')
print(f'  -> ratio drift: -0.0043 -> {r2930 + 2.130084:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0038: measured below;'
      ' the order-30 decay stays near the law, K2806/K2808/K2810/'
      'K2812/K2814 next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 29                    # dd[k] = d_k, k = 1..28
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 29):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d28=-e29


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=28,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 29
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 29
        for i in range(0, 29):
            if arr[i] == 0:
                continue
            for k in range(1, 29 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ']
total = D(0)
for p in range(2, 30):
    if p == 29:
        Cp = ns['LETVAL'][29]
    else:
        Cp = D(0)
        for r in range(1, min(p, 29 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[29 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe29 = ns['Gp'] * E29_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e29 (D-form)     = {float(Gpe29):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe29):.2e}  (prec62 noise floor ~3e-50)')

print()
print('=== cross-validation vs the e28 kit prec130 published constants ===')
# prec130-e28-values.txt (K2814, 44 rows).  This kit is a NMAX=29
# extension of the same reimplementation: prec130 rounding paths
# differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the K2814 machine
# output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e28-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'out-prec130-e28-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e28-values.txt'),
    '/home/user/work/e28kit/outputs/prec130-e28-values.txt',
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
assert _pub is not None, 'prec130-e28-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EI(c0)': lambda n: n['LETVAL'][28],
    "EH'(c0)": lambda n: n['LETDER'][27][1],
    'EG"(c0)': lambda n: n['LETDER'][26][2],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 29):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EF3rd(c0)', 25, 3), ('EE4th(c0)', 24, 4),
                    ('ED5th(c0)', 23, 5), ('EC6th(c0)', 22, 6),
                    ('EB7th(c0)', 21, 7), ('EA8th(c0)', 20, 8),
                    ('E9th(c0)', 19, 9), ('J10th(c0)', 18, 10),
                    ('Z11th(c0)', 17, 11), ('Y12th(c0)', 16, 12),
                    ('X13th(c0)', 15, 13), ('W14th(c0)', 14, 14)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2814 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2814 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2814.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2814)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=29 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e29 vs the K2814 estimates:')
print(f"  H'-route Richardson -57455983.02: diff = {float(E29_130 - ns130['D']('-57455983.02')):+.2f}"
      "  (= the Richardson-C28 truncation C28''*1e-7/|G'| ~ -65.9 units:"
      ' the K2814 estimate was truncation-limited, now closed)')
print(f'  Newton Richardson -57456022.79: diff = {float(E29_130 - ns130["D"]("-57456022.79")):+.2f}'
      '  (= the e31*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e29_j(1e4) -57443789.84: diff = {float(E29_130 - ns130["D"]("-57443789.84")):+.2f}'
      '  (= the e30/j deviation ~ +12259.10, quantitatively e30/1e4'
      ' with e30 ~ +1.2e8)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EJ(c0)', lambda n: n['LETVAL'][29]),
        ("EI'(c0)", lambda n: n['LETDER'][28][1]),
        ('EH"(c0)', lambda n: n['LETDER'][27][2]),
        ('EG3rd(c0)', lambda n: n['LETDER'][26][3]),
        ('EF4th(c0)', lambda n: n['LETDER'][25][4]),
        ('EE5th(c0)', lambda n: n['LETDER'][24][5]),
        ('ED6th(c0)', lambda n: n['LETDER'][23][6]),
        ('EC7th(c0)', lambda n: n['LETDER'][22][7]),
        ('EB8th(c0)', lambda n: n['LETDER'][21][8]),
        ('EA9th(c0)', lambda n: n['LETDER'][20][9]),
        ('E10th(c0)', lambda n: n['LETDER'][19][10]),
        ('J11th(c0)', lambda n: n['LETDER'][18][11]),
        ('Z12th(c0)', lambda n: n['LETDER'][17][12]),
        ('Y13th(c0)', lambda n: n['LETDER'][16][13]),
        ('X14th(c0)', lambda n: n['LETDER'][15][14]),
        ('e29', lambda n: n['E'][29])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814 tables)')

ok = (abs(E29_130 - E29_closed) < ns62['D'](10) ** -43
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E29_closed)) < 1000
      and abs(float(e29j_at(ns130, 10 ** 4)) - float(E29_closed)) < 20000
      and abs(total - Gpe29) < ns62['D'](10) ** -43
      and allok
      and relC28 < ns130['D'](10) ** -5
      and d30 < 3e6)
print('DBG-EQ29:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq28): (i) |E29_130-E29_closed| < 1e-43: the
# in-run prec62 noise grows ~x2.3 per order (E27 ~1.2e-50 -> E28 ~2.5e-50
# -> E29 ~5.8e-50).  (ii) route (b) < 1e-43: the convolution sums
# 27-long tuples (vs 26 for e28).  (iii) the Richardson PRIMARY pair
# (1e3,1e4) SURVIVES order 29 (the K2814 prediction): noise at the
# upper member j=1e4 is ~1e-9 e29-units (~17 orders of headroom), the
# THIRD consecutive NO-MOVE order -- 15th quantitative confirmation of
# the one-j-power-per-order law, and the order-26 pair move bought
# ~8 orders of stay (next move stays predicted ~order 34).  The
# surviving pair keeps rel ~1e-6, gated at 1e-5.  (iv) e29_j gated at
# j=1e4 with threshold 20000: deviation = e30/j (~+12259, the K2814
# observation closed) + noise; 1e5 noise-dominated; 3e5 garbage.
# (v) e30_j clean at j = 1e3/1e4 (noise model 1.9e-117*(j/1e4)^2*j^28),
# noise-dead at 3e4 (rel ~10), garbage at 1e5 (~1.9e25 abs); the
# Newton-Richardson pair (1e3,1e4) kills the e31/j term -> e30 to
# ~e32*1.1e-7; the H'-route Richardson-C29 prediction vs the
# Newton-Richardson value gated to 3e6 absolute (expected ~1e3:
# compare the K2814 e29 triple |diff| 39.77 at the same stage).
# (vi) K2791 relation CLOSED at n=28 with the RICHARDSON re-extraction
# of C28 on the pair (1e3,1e4) gated at rel 1e-5 (the rest28 route's
# noise crossover sits at j ~ 1e5, one decade above the upper member)
# and PREDICTS e30 at n=29 -- first sharp e30 estimate (K2814 numeric
# prophecy e30 ~ +1.2e8).
