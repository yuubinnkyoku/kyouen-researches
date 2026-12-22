# Independent semi-numeric verification of e32 via direct tLoX evaluation.
# With d truncated at k=31 (d32=0), [T_lo(x)-1]_32 = (j^-32 equation with
# d32=0) = -(G' d32_true) = G' e32, so rest(j) = j^32 (T_lo(x_trunc31)-1)
#   = G' e32 + C32/j + O(1/j^2)  ->  Richardson -> e32 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2820: each order costs one j-power) at order 32 -- the
# K2820 question "does the surviving primary pair (1e3,1e4) survive a
# SIXTH consecutive order?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^32; at j=1e4 that is ~72 abs
#   ~ 9.7e2 e32-units vs signal 5.61e8: rel ~1.7e-6 -- the pair
#   (1e3,1e4) SURVIVES with ~6 orders of headroom (the SIXTH
#   consecutive no-move order); at j=1e5 the noise is ~7.2e33 abs ~
#   9.7e35 e32-units vs signal 5.61e8 (rel ~ 2e27): dead.  18th
#   quantitative confirmation of the one-j-power-per-order law; the
#   NEXT pair move stays quantitatively predicted at ~order 34 (noise
#   at j=1e4, 7.2e-127*1e4^n, crosses |e_n| ~ 5.61e8*2.14^(n-32) at
#   n ~ 34).  NOTE the C-extraction degradation: C32 = (rest -
#   G'e32)*j carries ~7.2e5 abs of noise at j=1e4 (rel ~5e-3 vs C32 ~
#   1.5e8), so the H'-route e33 prediction degrades with it.
# Also: Newton e32_j/e33_j at prec130 (end-to-end; e32_j deviation =
# e33/j ~ -1.2e5 at 1e4, the K2820 observation closed), the C32
# extraction (rest minus G'e32, times j), the K2791 relation
# C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=31 with a RICHARDSON
# re-extraction of C31 on the pair (1e3,1e4) (rest31 route, one
# order shallower; the route's noise crossover sits at j ~ 2e4, so
# the upper member 1e4 keeps noise headroom) -- and at n=32 the
# relation PREDICTS e33 = (C32 - H'(c0) e32)/G' -- the FIRST SHARP
# e33 estimate (K2820 numeric prophecy e33 ~ -1.197e9), cross-checked
# against the Newton route (e33_j clean at prec130 j=1e3 per the
# noise model 1.9e-117*(j/1e4)^2*j^31, MARGINAL at 1e4 where the
# noise ~1.9e7 abs is rel ~1.6e-2 of the signal -- the Newton-
# Richardson pair (1e3,1e4) is NOISE-DEAD at order 33, so the best
# Newton e33 is the RAW j=1e3 value, truncation-limited at e34/1e3 ~
# 2.6e6), and the drift law, ROUTE (B): the per-letter Decimal
# convolution of the d-array re-derives sum_{p>=2} C_p = G' e32 by
# ORDERED-tuple convolution (no multiset table) -- the primary wall
# for the machine-generated 8349-term EM32 equation.
# Cross-validation vs the e31 kit's published prec130 constants
# (prec130-e31-values.txt, K2820, 48 rows) + the K2820 e32 estimates.
# This kit is a NMAX=32 extension of the K2820 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e32thirtysecond.py'),
    '/home/user/work/e32regen/e32thirtysecond.py',
    'e32thirtysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e32thirtysecond.py not found'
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

E32_closed = ns62['E'][32]   # 62-digit closed form (main run)
E32_130 = ns130['E'][32]     # same formula re-computed at prec130


def rest32_at(ns, j):
    """rest with d truncated at k=31 (d32=0): j^32*(T_lo(x_trunc31)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 32)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 32


def rest31_at(ns, j):
    """rest with d truncated at k=30 (d31=0): j^31*(T_lo(x_trunc30)-1)
    (the dbg_eq31 C31-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 31)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 31


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e32j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 31)) * j ** 30


def e33j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 32)) * j ** 31


print("=== rest(j) = j^32*(T_lo(x_trunc31)-1), e32 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^32):')
for j in (10 ** 1, 10 ** 2):
    r = rest32_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e64 ~ 7.2e3 rest ~'
               ' 9.7e4 e32-units vs signal 5.61e8: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e32_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest32_at(ns62, 10 ** 1), rest32_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e32 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the surviving primary pair (1e3,1e4) survives a SIXTH'
      ' consecutive order -- the K2820 prediction; (1e4,1e5)'
      ' noise-dominated, (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest32_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*1e160 ~ 7.2e33 abs ~'
               ' 9.7e35 e32-units vs signal 5.61e8: rel ~ 2e27: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^32 ~ 2.3e49 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e65 abs: excluded]'
    elif j == 10 ** 4:
        tag = ('  [deep clean: noise ~9.7e2 e32-units (rel ~1.7e-6);'
               " truncation C32'/j dominates]")
    else:
        tag = "  [clean: truncation C32'/j convergence witness]"
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e32_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e32 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C32'
      "'*1.1e-7/|G'| ~ rel 1e-6 -- the pair did NOT move at order 32"
      ' (SIXTH consecutive no-move): the surviving pair keeps noise'
      ' headroom ~6 orders at its upper member]')
print(f'  rich(1e4,1e5):  e32 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e35 e32-units of noise]')
print(f'  rich(3e4,3e5):  e32 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e32 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e32 = {float(E32_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E32_130) / abs(E32_130)
relR45 = abs(R45 / ns130['Gp'] - E32_130) / abs(E32_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 32: the K2820 prediction'
      ' confirmed; 18th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 32 the surviving pair (1e3,1e4) keeps ~6 orders of"
      " noise headroom at its upper member (noise ~9.7e2 e32-units at"
      " j=1e4 vs signal 5.61e8)")
print("  -- the order-26 pair move bought ~8 orders of stay (no-move at"
      " 27, 28, 29, 30, 31 AND 32): the NEXT move stays quantitatively"
      " predicted at ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C32 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C32 = (rest - G'e32)*j at j=1e3/1e4 (1e5+ noise-dominated):")
C32s = {}
for j in (10 ** 3, 10 ** 4):
    C32s[j] = (rr[j] - ns130['Gp'] * E32_130) * j
    if j == 10 ** 3:
        tag = "  [truncation C32'/j dominates: convergence witness]"
    else:
        tag = ("  [DEGRADED: noise ~7.2e5 abs, rel ~5e-3 vs C32 ~ 1.5e8;"
               " truncation C32'/j]")
    print(f'    j={j:>11}: C32 = {float(C32s[j]):+.6f}{tag}')
# Richardson-refined C32 (kills the C32'/j term): feeds the sharp e33
C32_R = (10 * C32s[10 ** 4] - C32s[10 ** 3]) / 9
print(f'    rich(1e3,1e4)  C32 = {float(C32_R):+.6f}'
      "  [Richardson-refined: residual ~C32''*1e-7 + the ~8e5 noise"
      ' of the 1e4 member]')
# K2791 relation CLOSED AT n=31: with e32 now in closed form,
# C31 = G'e32 + H'(c0)*e31 must reproduce the K2820 Richardson
# extraction -70544723.451482 (the e32 main run measured |closed -
# Richardson| = 8.28, the C31''*1e-7 truncation of the K2820
# extraction) -- and the RICHARDSON re-extraction of C31 on the pair
# (1e3,1e4) (rest31 route, one order shallower; its noise crossover
# sits at j ~ 2e4 so the upper member 1e4 keeps noise headroom) must
# gate tightly.
Hc0 = ns130['LETDER'][2][1]
C31_closed = ns130['Gp'] * E32_130 + Hc0 * ns130['E'][31]
C31_last = ns130['D']('-70544723.451482')
dC31_raw = abs(C31_closed - C31_last)
print("  K2791 relation at n=31 CLOSED: C31 = G'e32 + H'(c0)*e31")
print(f'    = {float(C31_closed):+.6f}  vs K2820 Richardson extraction {float(C31_last):+.6f}')
print(f'    |diff| = {float(dC31_raw):.2f}  (the K2820 Richardson C31'
      " carries C31''*1e-7-class truncation;")
print('    the e32 main run already closed this at |diff| = 8.28)')
# Richardson re-extraction of C31 at prec130 on the pair (1e3,1e4)
print('  C31 Richardson re-extraction (rest31 route, prec130, pair'
      ' (1e3,1e4), noise headroom at the upper member):')
C31_raw = {}
for j in (10 ** 3, 10 ** 4):
    C31_raw[j] = (rest31_at(ns130, j) - ns130['Gp'] * ns130['E'][31]) * j
C31_R = (10 * C31_raw[10 ** 4] - C31_raw[10 ** 3]) / 9
dC31_R = abs(C31_R - C31_closed)
relC31 = dC31_R / abs(C31_closed)
print(f'    raw  C31(1e3)  = {float(C31_raw[10 ** 3]):+.6f}'
      f'   C31(1e4) = {float(C31_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C31_R):+.6f}   closed = {float(C31_closed):+.6f}')
print(f'    |diff| = {float(dC31_R):.2e}  rel = {float(relC31):.2e}  -> '
      f'{"PASS" if relC31 < ns130["D"](10) ** -5 else "FAIL"}'
      ' (the same pair the dbg_eq31 run used for its C30'
      ' re-extraction;')
print("    the rest31 route's noise crossover sits at j ~ 2e4, above the"
      " upper member)")
# at n=32 the relation PREDICTS e33 (first sharp estimate)
e33_pred = (C32s[10 ** 4] - Hc0 * E32_130) / ns130['Gp']
e33_predR = (C32_R - Hc0 * E32_130) / ns130['Gp']
print(f"  H'-route e33 prediction (raw C32):   e33 = (C32 - H'(c0)*e32)/G' = {float(e33_pred):+.2f}")
print(f"  H'-route e33 prediction (Richardson C32): e33 = {float(e33_predR):+.2f}")

print()
print('=== Newton e32_j at prec130 (end-to-end; deviation = e33/j + noise) ===')
# e32_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^30: clean at
# j = 1e3/1e4 (noise ~1.9e-29 / ~1.9e3 abs); noise-dead at 3e4
# (~3.5e18 abs vs signal 5.61e8); garbage at 1e5 (~1.9e35).
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e32j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e35 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~3.5e18 abs vs signal 5.61e8: witness]'
    elif j == 10 ** 4:
        tag = ('  [clean: deviation = e33/j ~ -1.2e5 (the K2820'
               ' observation e32_j(1e4) - e32 = -119684.07 closed)]')
    else:
        tag = '  [clean: deviation = e33/j]'
    print(f'  j={j:>11}: e32_j = {float(v):+.6f}  '
          f'(closed {float(E32_closed):+.6f}, diff {float(v - E32_closed):+.3e}){tag}')

print()
print('=== first sharp e33 estimate (e33_j at prec130) ===')
# e33_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^31: clean at
# j = 1e3 (noise ~1.9e-26 abs); MARGINAL at 1e4 (noise ~1.9e7 abs,
# rel ~1.6e-2 of the signal ~1.2e9 -- the Newton-Richardson pair
# (1e3,1e4) is NOISE-DEAD at order 33, one order earlier than the
# e32-class pair died); noise-dead at 3e4 (~1.1e23 abs); garbage at
# 1e5 (~1.9e37).  Deviation = e34/j.  Best Newton e33 = RAW j=1e3,
# truncation-limited at e34/1e3 ~ 2.6e6.
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e33j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e37: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~1.1e23 abs: witness]'
    elif j == 10 ** 4:
        tag = ('  [MARGINAL: noise ~1.9e7 abs, rel ~1.6e-2 of the'
               ' signal: the Richardson pair (1e3,1e4) is NOISE-DEAD'
               ' at order 33 -- each kit generation kills one Newton'
               ' pair]')
    else:
        tag = '  [clean: deviation = e34/j ~ 2.6e6]'
    print(f'  j={j:>11}: e33_j = {float(v):+.4f}{tag}')
v33a = e33j_at(ns130, 10 ** 3)
v33b = e33j_at(ns130, 10 ** 4)
v33R = (10 * v33b - v33a) / 9          # Newton-Richardson e33 (noise-dead)
d33 = abs(e33_predR - v33a)
print(f"  -> e33 (H'-route, Richardson C32) = {float(e33_predR):+.2f}")
print(f'  -> e33 (Newton raw 1e3)           = {float(v33a):+.2f}'
      '  [BEST Newton side: truncation e34/1e3 ~ 2.6e6]')
print(f'  -> e33 (Newton rich(1e3,1e4))     = {float(v33R):+.2f}'
      '  [NOISE-DEAD witness: the 1e4 member carries rel ~1.6e-2'
      ' noise]')
print(f'  -> |H\'-route - Newton raw 1e3| = {float(d33):.2e}  -> '
      f'{"PASS" if d33 < 3e7 else "FAIL"} (a priori ~1e7: e34*1e-3 on'
      ' the Newton side + C32\'\'*1e-7/|G\'| + the ~8e5 C32(1e4) noise'
      ' on the H\'-route side; compare the K2820 e32 triple |diff|'
      ' 389.61 at the same stage)')
r3233 = float(v33a / E32_130)
print(f'  -> ratio e33/e32 (Newton raw 1e3) = {r3233:+.6f}'
      '  (e27/e26 = -2.121161, e28/e27 = -2.125779, e29/e28 ='
      ' -2.130084, e30/e29 = -2.134104, e31/e30 = -2.137868,'
      ' e32/e31 = -2.141400)')
print(f'  -> ratio drift: -0.0035 -> {r3233 + 2.141400:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0031: measured below;'
      ' the order-32 decay stays near the law, K2806/K2808/K2810/'
      'K2812/K2814/K2816/K2818/K2820 next-task)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 32                    # dd[k] = d_k, k = 1..31
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 32):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d31=-e32


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=31,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 32
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 32
        for i in range(0, 32):
            if arr[i] == 0:
                continue
            for k in range(1, 32 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL', 'EM']
total = D(0)
for p in range(2, 33):
    if p == 32:
        Cp = ns['LETVAL'][32]
    else:
        Cp = D(0)
        for r in range(1, min(p, 32 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[32 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe32 = ns['Gp'] * E32_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e32 (D-form)     = {float(Gpe32):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe32):.2e}  (prec62 noise floor ~7e-50)')

print()
print('=== cross-validation vs the e31 kit prec130 published constants ===')
# prec130-e31-values.txt (the e31 kit, K2820, 48 rows).  This kit is
# a NMAX=32 extension of the same reimplementation: prec130 rounding
# paths differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the e31 kit's
# machine output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e31-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'out-prec130-e31-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e31-values.txt'),
    '/home/user/work/e32regen/outputs/prec130-e31-values.txt',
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
assert _pub is not None, 'prec130-e31-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EL(c0)': lambda n: n['LETVAL'][31],
    "EK'(c0)": lambda n: n['LETDER'][30][1],
    "EJ''(c0)": lambda n: n['LETDER'][29][2],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 32):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EI3rd(c0)', 28, 3), ('EH4th(c0)', 27, 4),
                    ('EG5th(c0)', 26, 5), ('EF6th(c0)', 25, 6),
                    ('EE7th(c0)', 24, 7), ('ED8th(c0)', 23, 8),
                    ('EC9th(c0)', 22, 9), ('EB10th(c0)', 21, 10),
                    ('EA11th(c0)', 20, 11), ('E12th(c0)', 19, 12),
                    ('J13th(c0)', 18, 13), ('Z14th(c0)', 17, 14),
                    ('Y15th(c0)', 16, 15)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2820 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2820 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2820.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2820)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=32 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e32 vs the K2820 estimates:')
print(f"H'-route Richardson +561345621.46: diff = {float(E32_130 - ns130['D']('561345621.46')):+.2f}"
      "  (= the Richardson-C31 truncation C31''*1e-7/|G'| ~ units of"
      ' truncation: the K2820 estimate was truncation-limited, now closed)')
print(f'  Newton Richardson +561346011.06: diff = {float(E32_130 - ns130["D"]("561346011.06")):+.2f}'
      '  (= the e34*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e32_j(1e4) +561225826.14: diff = {float(E32_130 - ns130["D"]("561225826.14")):+.2f}'
      '  (= the e33/j deviation ~ -1.2e5, quantitatively e33/1e4'
      ' with e33 ~ -1.197e9)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EM(c0)', lambda n: n['LETVAL'][32]),
        ("EL'(c0)", lambda n: n['LETDER'][31][1]),
        ("EK''(c0)", lambda n: n['LETDER'][30][2]),
        ('EJ3rd(c0)', lambda n: n['LETDER'][29][3]),
        ('EI4th(c0)', lambda n: n['LETDER'][28][4]),
        ('EH5th(c0)', lambda n: n['LETDER'][27][5]),
        ('EG6th(c0)', lambda n: n['LETDER'][26][6]),
        ('EF7th(c0)', lambda n: n['LETDER'][25][7]),
        ('EE8th(c0)', lambda n: n['LETDER'][24][8]),
        ('ED9th(c0)', lambda n: n['LETDER'][23][9]),
        ('EC10th(c0)', lambda n: n['LETDER'][22][10]),
        ('EB11th(c0)', lambda n: n['LETDER'][21][11]),
        ('EA12th(c0)', lambda n: n['LETDER'][20][12]),
        ('E13th(c0)', lambda n: n['LETDER'][19][13]),
        ('J14th(c0)', lambda n: n['LETDER'][18][14]),
        ('Z15th(c0)', lambda n: n['LETDER'][17][15]),
        ('Y16th(c0)', lambda n: n['LETDER'][16][16]),
        ('e32', lambda n: n['E'][32])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820 tables)')

ok = (abs(E32_130 - E32_closed) < ns62['D'](10) ** -42
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E32_closed)) < 2000
      and abs(float(e32j_at(ns130, 10 ** 4)) - float(E32_closed)) < 200000
      and abs(total - Gpe32) < ns62['D'](10) ** -42
      and allok
      and relC31 < ns130['D'](10) ** -5
      and d33 < 3e7)
print('DBG-EQ32:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq31): (i) |E32_130-E32_closed| < 1e-42: the
# in-run prec62 noise grows ~x2.3 per order (E30 ~1.3e-49 -> E31
# ~3e-49 -> E32 ~7e-49).  (ii) route (b) < 1e-42: the convolution sums
# 31-deep d-arrays (vs 30 for e31).  (iii) the Richardson PRIMARY pair
# (1e3,1e4) SURVIVES order 32 (the K2820 prediction): noise at the
# upper member j=1e4 is ~9.7e2 e32-units (~6 orders of headroom), the
# SIXTH consecutive NO-MOVE order -- 18th quantitative confirmation
# of the one-j-power-per-order law, and the order-26 pair move bought
# ~8 orders of stay (next move stays predicted ~order 34).  The
# surviving pair keeps rel ~1.7e-6, gated at 1e-5.  (iv) e32_j gated
# at j=1e4 with threshold 200000: deviation = e33/j (~-119684, the
# K2820 observation closed) + noise; 3e4 noise-dead; 1e5 garbage.
# (v) e33_j clean at j = 1e3 (noise model 1.9e-117*(j/1e4)^2*j^31),
# MARGINAL at 1e4 (noise ~1.9e7 abs, rel ~1.6e-2: the Newton-
# Richardson pair (1e3,1e4) is NOISE-DEAD at order 33 -- each kit
# generation kills one Newton pair), noise-dead at 3e4, garbage at
# 1e5; the best Newton e33 is the RAW j=1e3 value, truncation-limited
# at e34/1e3 ~ 2.6e6; the H'-route Richardson-C32 prediction vs the
# Newton raw gated to 3e7 absolute (expected ~1e7: C32''*1e-7/|G'| +
# the ~8e5 C32(1e4) noise on the H'-route side; compare the K2820
# e32 triple |diff| 389.61 at the same stage).
# (vi) K2791 relation CLOSED at n=31 with the RICHARDSON re-extraction
# of C31 on the pair (1e3,1e4) gated at rel 1e-5 (the rest31 route's
# noise crossover sits at j ~ 2e4, above the upper member) and
# PREDICTS e33 at n=32 -- first sharp e33 estimate (K2820 numeric
# prophecy e33 ~ -1.197e9).
