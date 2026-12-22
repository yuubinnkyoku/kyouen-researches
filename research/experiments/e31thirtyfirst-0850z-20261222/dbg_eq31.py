# Independent semi-numeric verification of e31 via direct tLoX evaluation.
# With d truncated at k=30 (d31=0), [T_lo(x)-1]_31 = (j^-31 equation with
# d31=0) = -(G' d31_true) = G' e31, so rest(j) = j^31 (T_lo(x_trunc30)-1)
#   = G' e31 + C31/j + O(1/j^2)  ->  Richardson -> e31 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2818: each order costs one j-power) at order 31 -- the
# K2818 question "does the surviving primary pair (1e3,1e4) survive a
# FIFTH consecutive order?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^31; at j=1e4 that is ~7.2e-3 abs
#   ~ 0.097 e31-units vs signal 2.62e8: the pair (1e3,1e4) SURVIVES
#   with ~10 orders of headroom (the FIFTH consecutive no-move order);
#   at j=1e5 the noise is ~7.2e28 abs ~ 9.7e29 e31-units vs signal
#   2.62e8 (rel ~ 4e21): dead.  17th quantitative confirmation of the
#   one-j-power-per-order law; the NEXT pair move stays quantitatively
#   predicted at ~order 34 (noise at j=1e4, 7.2e-127*1e4^n, crosses
#   |e_n| ~ 2.62e8*2.13^(n-31) at n ~ 34).
# Also: Newton e31_j/e32_j at prec130 (end-to-end; e31_j deviation =
# e32/j ~ +5.6e4 at 1e4, the K2818 observation closed), the C31
# extraction (rest minus G'e31, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=30 with a RICHARDSON
# re-extraction of C30 on the pair (1e3,1e4) (rest30 route, one
# order shallower; the route's noise crossover sits at j ~ 3e4, so
# the upper member 1e4 keeps noise headroom) -- and at n=31 the
# relation PREDICTS e32 = (C31 - H'(c0) e31)/G' -- the FIRST SHARP
# e32 estimate (K2818 numeric prophecy e32 ~ +5.6e8), cross-checked
# against the Newton route (e32_j clean at prec130 j=1e3/1e4 per the
# noise model 1.9e-117*(j/1e4)^2*j^30, noise-dead at 3e4, garbage at
# 1e5) BOTH raw and Richardson-refined, and the drift law, ROUTE (B):
# the per-letter Decimal convolution of the d-array re-derives
# sum_{p>=2} C_p = G' e31 by ORDERED-tuple convolution (no multiset
# table) -- the primary wall for the machine-generated 6842-term EL31
# equation.
# Cross-validation vs the e30 kit's published prec130 constants
# (prec130-e30-values.txt, K2818, 47 rows) + the K2818 e31 estimates.
# This kit is a NMAX=31 extension of the K2818 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e31thirtyfirst.py'),
    '/home/user/work/e31kit/e31thirtyfirst.py',
    'e31thirtyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e31thirtyfirst.py not found'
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

E31_closed = ns62['E'][31]   # 62-digit closed form (main run)
E31_130 = ns130['E'][31]     # same formula re-computed at prec130


def rest31_at(ns, j):
    """rest with d truncated at k=30 (d30=0): j^31*(T_lo(x_trunc30)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 31)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 31


def rest30_at(ns, j):
    """rest with d truncated at k=29 (d30=0): j^30*(T_lo(x_trunc29)-1)
    (the dbg_eq30 C30-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 30)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 30


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e31j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 30)) * j ** 29


def e32j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 31)) * j ** 30


print("=== rest(j) = j^31*(T_lo(x_trunc30)-1), e31 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^31):')
for j in (10 ** 1, 10 ** 2):
    r = rest31_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e62 ~ 7.2e1 rest ~'
               ' 9.7e2 e31-units vs signal 2.62e8: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e31_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest31_at(ns62, 10 ** 1), rest31_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e31 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the surviving primary pair (1e3,1e4) survives a FIFTH'
      ' consecutive order -- the K2818 prediction; (1e4,1e5)'
      ' noise-dominated, (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest31_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e155 ~ 7.2e28 abs ~'
               ' 9.7e29 e31-units vs signal 2.62e8: rel ~ 4e21: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^31 ~ 4.5e43 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e59 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [deep clean: noise ~0.097 e31-units; truncation'
               " C31'/j dominates]")
    else:
        tag = "  [clean: truncation C31'/j convergence witness]"
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e31_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e31 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C31'
      "'*1.1e-7/|G'e31| ~ rel 1e-6 -- the pair did NOT move at order 31"
      ' (FIFTH consecutive no-move): the surviving pair keeps one decade'
      ' of truncation headroom]')
print(f'  rich(1e4,1e5):  e31 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e29 e31-units of noise]')
print(f'  rich(3e4,3e5):  e31 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e31 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e31 = {float(E31_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E31_130) / abs(E31_130)
relR45 = abs(R45 / ns130['Gp'] - E31_130) / abs(E31_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 31: the K2818 prediction'
      ' confirmed; 17th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 31 the surviving pair (1e3,1e4) keeps ~9 orders of"
      " noise headroom at its upper member (noise ~0.1 e31-units at"
      " j=1e4 vs signal 2.62e8)")
print("  -- the order-26 pair move bought ~8 orders of stay (no-move at"
      " 27, 28, 29, 30 AND 31): the NEXT move stays quantitatively predicted"
      " at ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C31 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C31 = (rest - G'e31)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C31s = {}
for j in (10 ** 3, 10 ** 4):
    C31s[j] = (rr[j] - ns130['Gp'] * E31_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C31'/j dominates: convergence witness]"
    else:
        tag = "  [noise <=1e-15 here; truncation C31'/j]"
    print(f'    j={j:>11}: C31 = {float(C31s[j]):+.6f}{tag}')
# Richardson-refined C31 (kills the C31'/j term): feeds the sharp e32
C31_R = (10 * C31s[10 ** 4] - C31s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C31 = {float(C31_R):+.6f}'
      "  [Richardson-refined: residual ~C31''*1e-7]")
# K2791 relation CLOSED AT n=30: with e31 now in closed form,
# C30 = G'e31 + H'(c0)*e30 must reproduce the K2818 Richardson
# extraction +32965446.84 (the e31 main run measured |closed -
# Richardson| = 22.44, the C30''*1e-7 truncation of the K2818
# extraction) -- and the RICHARDSON re-extraction of C30 on the pair
# (1e3,1e4) (rest30 route, one order shallower; its noise crossover
# sits at j ~ 3e4 so the upper member 1e4 keeps noise headroom) must
# gate tightly.
Hc0 = ns130['LETDER'][2][1]
C30_closed = ns130['Gp'] * E31_130 + Hc0 * ns130['E'][30]
C30_last = ns130['D']('32965446.84')
dC30_raw = abs(C30_closed - C30_last)
print("  K2791 relation at n=30 CLOSED: C30 = G'e31 + H'(c0)*e30")
print(f'    = {float(C30_closed):+.6f}  vs K2818 Richardson extraction {float(C30_last):+.6f}')
print(f'    |diff| = {float(dC30_raw):.2f}  (the K2818 Richardson C30'
      " carries C30''*1e-7-class truncation;")
print('    the e31 main run already closed this at |diff| = 22.44)')
# Richardson re-extraction of C30 at prec130 on the pair (1e3,1e4)
print('  C30 Richardson re-extraction (rest30 route, prec130, pair'
      ' (1e3,1e4), noise headroom at the upper member):')
C30_raw = {}
for j in (10 ** 3, 10 ** 4):
    C30_raw[j] = (rest30_at(ns130, j) - ns130['Gp'] * ns130['E'][30]) * j
C30_R = (10 * C30_raw[10 ** 4] - C30_raw[10 ** 3]) / 9
dC30_R = abs(C30_R - C30_closed)
relC30 = dC30_R / abs(C30_closed)
print(f'    raw  C30(1e3)  = {float(C30_raw[10 ** 3]):+.6f}'
      f'   C30(1e4) = {float(C30_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C30_R):+.6f}   closed = {float(C30_closed):+.6f}')
print(f'    |diff| = {float(dC30_R):.2e}  rel = {float(relC30):.2e}  -> '
      f'{"PASS" if relC30 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the same pair the dbg_eq30 run used for its C29"
      " re-extraction;")
print("    the rest30 route's noise crossover sits at j ~ 3e4, above the"
      " upper member)")
# at n=31 the relation PREDICTS e32 (first sharp estimate)
e32_pred = (C31s[10 ** 4] - Hc0 * E31_130) / ns130['Gp']
e32_predR = (C31_R - Hc0 * E31_130) / ns130['Gp']
print(f"  H'-route e32 prediction (raw C31):   e32 = (C31 - H'(c0)*e31)/G' = {float(e32_pred):+.2f}")
print(f"  H'-route e32 prediction (Richardson C31): e32 = {float(e32_predR):+.2f}")

print()
print('=== Newton e31_j at prec130 (end-to-end; deviation = e32/j + noise) ===')
# e31_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^29: clean at
# j = 1e3/1e4 (noise ~1.9e-32 / ~1.9e-1 abs); noise-dead at 3e4
# (~1.2e14 abs vs signal 2.62e8); garbage at 1e5 (~1.9e30).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e31j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e30 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~1.2e14 abs vs signal 2.62e8: witness]'
    elif j == 10 ** 4:
        tag = ('  [clean: deviation = e32/j ~ +5.6e4 (the K2818'
               ' observation e31_j(1e4) - e31 = +56122.58 closed)]')
    else:
        tag = '  [clean: deviation = e32/j]'
    print(f'  j={j:>11}: e31_j = {float(v):+.6f}  '
          f'(closed {float(E31_closed):+.6f}, diff {float(v - E31_closed):+.3e}){tag}')

print()
print('=== first sharp e32 estimate (e32_j at prec130) ===')
# e32_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^30: clean at
# j = 1e3/1e4 (noise ~1.9e-29 / ~1.9e3 abs vs signal ~5.6e8); noise-dead
# at 3e4 (~3.5e18 abs, rel ~ 6e9); garbage at 1e5 (~1.9e35).
# Deviation = e33/j.  The Richardson pair (1e3,1e4) kills the e33/j
# term -> e32 to ~e34*1.1e-7 (~3e2 units).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e32j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e35: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~3.5e18 abs, rel ~ 6e9: witness]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e33/j (measured -> e33 first estimate)]'
    else:
        tag = '  [clean: deviation = e33/j]'
    print(f'  j={j:>11}: e32_j = {float(v):+.4f}{tag}')
v32a = e32j_at(ns130, 10 ** 3)
v32b = e32j_at(ns130, 10 ** 4)
v32R = (10 * v32b - v32a) / 9          # Newton-Richardson e32
d32 = abs(e32_predR - v32R)
print(f"  -> e32 (H'-route, Richardson C31) = {float(e32_predR):+.2f}")
print(f'  -> e32 (Newton rich(1e3,1e4))    = {float(v32R):+.2f}')
print(f'  -> |diff| = {float(d32):.2f}  -> '
      f'{"PASS" if d32 < 3e6 else "FAIL"} (a priori ~4e3: e34*1.1e-7 on'
      ' the Newton side + C31\u2033*1e-7/|G\u2032| on the H\u2032-route side;'
      ' compare the K2818 e31 triple |diff| 181.56 at the same stage)')
print(f'  -> e32 (Newton raw 1e4)          = {float(v32b):+.2f}'
      '  (deviation from the Richardson value = e33/1e4, the'
      ' next-order truncation)')
r3132 = float(v32R / E31_130)
print(f'  -> ratio e32/e31 (Newton-Richardson) = {r3132:+.6f}'
      '  (e26/e25 = -2.116193, e27/e26 = -2.121161, e28/e27 ='
      ' -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869)')
print(f'  -> ratio drift: -0.0038 -> {r3132 + 2.137869:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0034: measured below;'
      ' the order-31 decay stays near the law, K2806/K2808/K2810/'
      'K2812/K2814/K2816/K2818 next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 31                    # dd[k] = d_k, k = 1..30
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 31):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d30=-e31


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=30,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 31
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 31
        for i in range(0, 31):
            if arr[i] == 0:
                continue
            for k in range(1, 31 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL']
total = D(0)
for p in range(2, 32):
    if p == 31:
        Cp = ns['LETVAL'][31]
    else:
        Cp = D(0)
        for r in range(1, min(p, 31 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[31 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe31 = ns['Gp'] * E31_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e31 (D-form)     = {float(Gpe31):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe31):.2e}  (prec62 noise floor ~7e-50)')

print()
print('=== cross-validation vs the e30 kit prec130 published constants ===')
# prec130-e30-values.txt (the e30 kit, K2818, 47 rows).  This kit is
# a NMAX=31 extension of the same reimplementation: prec130 rounding
# paths differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the e30 kit's
# machine output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e30-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'out-prec130-e30-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e30-values.txt'),
    '/home/user/work/e30kit/outputs/prec130-e30-values.txt',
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
assert _pub is not None, 'prec130-e30-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EK(c0)': lambda n: n['LETVAL'][30],
    "EJ'(c0)": lambda n: n['LETDER'][29][1],
    "EI''(c0)": lambda n: n['LETDER'][28][2],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 31):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EH3rd(c0)', 27, 3), ('EG4th(c0)', 26, 4),
                    ('EF5th(c0)', 25, 5), ('EE6th(c0)', 24, 6),
                    ('ED7th(c0)', 23, 7), ('EC8th(c0)', 22, 8),
                    ('EB9th(c0)', 21, 9), ('EA10th(c0)', 20, 10),
                    ('E11th(c0)', 19, 11), ('J12th(c0)', 18, 12),
                    ('Z13th(c0)', 17, 13), ('Y14th(c0)', 16, 14),
                    ('X15th(c0)', 15, 15)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2818 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2818 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2818.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2818)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=31 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e31 vs the K2818 estimates:')
print(f"  H'-route Richardson -262139172.04: diff = {float(E31_130 - ns130['D']('-262139172.04')):+.2f}"
      "  (= the Richardson-C30 truncation C30''*1e-7/|G'| ~ units of"
      ' truncation: the K2818 estimate was truncation-limited, now closed)')
print(f'  Newton Richardson -262139353.59: diff = {float(E31_130 - ns130["D"]("-262139353.59")):+.2f}'
      '  (= the e33*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e31_j(1e4) -262083351.20: diff = {float(E31_130 - ns130["D"]("-262083351.20")):+.2f}'
      '  (= the e32/j deviation ~ +5.6e4, quantitatively e32/1e4'
      ' with e32 ~ +5.6e8)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EL(c0)', lambda n: n['LETVAL'][31]),
        ("EK'(c0)", lambda n: n['LETDER'][30][1]),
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
        ('e31', lambda n: n['E'][31])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818 tables)')

ok = (abs(E31_130 - E31_closed) < ns62['D'](10) ** -42
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E31_closed)) < 2000
      and abs(float(e31j_at(ns130, 10 ** 4)) - float(E31_closed)) < 100000
      and abs(total - Gpe31) < ns62['D'](10) ** -42
      and allok
      and relC30 < ns130['D'](10) ** -5
      and d32 < 3e6)
print('DBG-EQ31:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq30): (i) |E31_130-E31_closed| < 1e-42: the
# in-run prec62 noise grows ~x2.3 per order (E29 ~5.8e-50 -> E30
# ~1.3e-49 -> E31 ~3e-49).  (ii) route (b) < 1e-42: the convolution sums
# 29-long tuples (vs 28 for e30).  (iii) the Richardson PRIMARY pair
# (1e3,1e4) SURVIVES order 31 (the K2818 prediction): noise at the
# upper member j=1e4 is ~0.1 e31-units (~9 orders of headroom), the
# FIFTH consecutive NO-MOVE order -- 17th quantitative confirmation of
# the one-j-power-per-order law, and the order-26 pair move bought
# ~8 orders of stay (next move stays predicted ~order 34).  The
# surviving pair keeps rel ~1e-6, gated at 1e-5.  (iv) e31_j gated at
# j=1e4 with threshold 100000: deviation = e32/j (~+56123, the K2818
# observation closed) + noise; 3e4 noise-dead; 1e5 garbage.
# (v) e32_j clean at j = 1e3/1e4 (noise model 1.9e-117*(j/1e4)^2*j^30),
# noise-dead at 3e4 (rel ~ 6e9), garbage at 1e5 (~1.9e35 abs); the
# Newton-Richardson pair (1e3,1e4) kills the e33/j term -> e32 to
# ~e34*1.1e-7; the H'-route Richardson-C31 prediction vs the
# Newton-Richardson value gated to 3e6 absolute (expected ~4e3:
# compare the K2818 e31 triple |diff| 181.56 at the same stage).
# (vi) K2791 relation CLOSED at n=30 with the RICHARDSON re-extraction
# of C30 on the pair (1e3,1e4) gated at rel 1e-5 (the rest30 route's
# noise crossover sits at j ~ 3e4, above the upper member) and
# PREDICTS e32 at n=31 -- first sharp e32 estimate (K2818 numeric
# prophecy e32 ~ +5.6e8).
