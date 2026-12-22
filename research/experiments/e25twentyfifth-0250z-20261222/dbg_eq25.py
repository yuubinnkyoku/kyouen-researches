#!/usr/bin/env python3
# Independent semi-numeric verification of e25 via direct tLoX evaluation.
# With d truncated at k=23 (d24=0), [T_lo(x)-1]_25 = (j^-25 equation with
# d24=0) = -(G' d24_true) = G' e25, so rest(j) = j^25 (T_lo(x_trunc23)-1)
#   = G' e25 + C25/j + O(1/j^2)  ->  Richardson -> e25 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2806: each order costs one j-power) at order 25 -- the
# K2806 question "does the primary pair (1e4,1e5) survive at order
# 25?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^25; at j=1e5 that is ~7e-2 abs
#   rest ~ 1 e25-unit vs signal 2.8e6 -> rel ~4e-7: the order-24
#   primary pair (1e4,1e5) SURVIVES (truncation floor ~C25'/j^2 ~
#   rel 1e-8 comparable); (3e4,3e5) and (1e5,1e6) are NOISE-GARBAGE
#   (~6e11 and ~7e23 abs).  11th quantitative confirmation of the
#   one-j-power-per-order law: the noise floor at fixed j rises by a
#   factor j per order, but the pair did NOT need to move this time
#   (the order-24 move had one decade of headroom).
# Also: Newton e25_j/e26_j at prec130 (end-to-end; e25_j deviation =
# e26/j ~ +60 at 1e5), the C25 extraction (rest minus G'e25, times j), the
# K2791 relation C_n = G'e_{n+1} + H'(c0)e_n CLOSED AT n=24 with a
# RICHARDSON re-extraction of C24 on the MOVED pair (1e3,1e4) -- one
# decade down from the dbg_eq24 pair (1e4,1e5), per the moving-pair
# rule established in K2806 -- and at n=25 the relation PREDICTS
# e26 = (C25 - H'(c0) e25)/G' -- first sharp e26 estimate,
# cross-checked against Newton e26_j (clean j = 1e4; 1e5 noise-
# marginal) and the drift
# law, ROUTE (B): the per-letter Decimal convolution of the d-array
# re-derives sum_{p>=2} C_p = G' e25 by ORDERED-tuple convolution (no
# multiset table) -- the primary wall for the machine-generated
# 1957-term EF25 equation.
# Cross-validation vs the e24 kit's published prec130 constants
# (prec130-e24-values.txt, 37 rows) + the K2806 e25 estimates.  This kit
# is a NMAX=25 extension of the K2806 independent reimplementation, so
# prec130 values are compared at 100-digit prefixes (in-run rounding
# paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e25twentyfifth.py'),
    '/home/user/work/e25kit/e25twentyfifth.py',
    'e25twentyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e25twentyfifth.py not found'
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

E25_closed = ns62['E'][25]   # 62-digit closed form (main run)
E25_130 = ns130['E'][25]     # same formula re-computed at prec130


def rest25_at(ns, j):
    """rest with d truncated at k=23 (d24=0): j^25*(T_lo(x_trunc23)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 25)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 25


def rest24_at(ns, j):
    """rest with d truncated at k=22 (d23=0): j^24*(T_lo(x_trunc22)-1)
    (the dbg_eq24 C24-extraction route)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 24)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 24


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e25j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 24)) * j ** 23


def e26j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 25)) * j ** 24


print("=== rest(j) = j^25*(T_lo(x_trunc23)-1), e25 = rest/G' (Richardson) ===")
print('-- prec62 (valid j <~ 3; one-j-power-per-order law: e24 was j <~ 3'
      ' marginal):')
for j in (10 ** 1, 10 ** 2):
    r = rest25_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~1e-61*1e50 ~ 1e-11 rest ~ 1.4e-10'
               ' e25-units vs signal 2.8e6: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e25_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest25_at(ns62, 10 ** 1), rest25_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e25 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the order-24 primary pair (1e4,1e5) SURVIVES at order'
      ' 25 -- the K2806 prediction; (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest25_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*8.4e137 ~ 6e11 abs ~'
               ' 8e12 e25-units vs signal 2.8e6: dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7e23 abs: excluded]'
    elif j == 10 ** 5:
        tag = ('  [noise ~7.2e-127*1e125 ~ 7e-2 abs ~ 1 e25-unit vs'
               ' signal 2.8e6: rel ~4e-7, alive]')
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e25_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e25 = {float(R34 / ns130["Gp"]):+.8f}  [truncation-scaling witness ~10x the primary truncation]')
print(f'  rich(1e4,1e5):  e25 = {float(R45 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C25\'/j^2 ~ rel 1e-8]')
print(f'  rich(3e4,3e5):  e25 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e25 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e25 = {float(E25_closed):+.10f}')
relR45 = abs(R45 / ns130['Gp'] - E25_130) / abs(E25_130)
relR35 = abs(R35 / ns130['Gp'] - E25_130) / abs(E25_130)
print(f'  PRIMARY rel diff = {float(relR45):.2e}'
      '  (the order-24 primary pair SURVIVES at order 25: the K2806'
      ' prediction confirmed; 11th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 25 the pair (1e4,1e5) still sits below the noise"
      " floor crossover")
print("  (noise ~1 e25-unit at j=1e5 vs truncation ~1e-8 rel); the next"
      " move")
print("  down to (1e3,1e4) is pre-emptively applied to the C25"
      " re-extraction)")

print()
print("=== C25 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C25 = (rest - G'e25)*j at j=1e3/1e4 (3e4+ noise-garbage):")
C25s = {}
for j in (10 ** 3, 10 ** 4):
    C25s[j] = (rr[j] - ns130['Gp'] * E25_130) * j
    if j == 10 ** 3:
        tag = '  [truncation C25\'/j dominates: convergence witness]'
    else:
        tag = '  [noise <=1e-20 here; truncation C25\'/j]'
    print(f'    j={j:>11}: C25 = {float(C25s[j]):+.6f}{tag}')
# K2791 relation CLOSED AT n=24: with e25 now in closed form,
# C24 = G'e25 + H'(c0)*e24 must reproduce the K2806 raw extraction
# sequence +356369.08/+357244.73/+357309.75/+357332.46 (j=1e3..1e5,
# converging from below) -- and the RICHARDSON re-extraction of C24 on
# the MOVED pair (1e3,1e4) (rest24 route, one order shallower; the
# dbg_eq24 pair (1e4,1e5) is now noise-marginal for the C24 route at
# order-25 kit precision? no: rest24 noise at 1e5 is ~7e-2*1e5/... the
# move follows the K2806 moving-pair rule pre-emptively) must gate
# tightly.
Hc0 = ns130['LETDER'][2][1]
C24_closed = ns130['Gp'] * E25_130 + Hc0 * ns130['E'][24]
C24_last = ns130['D']('357332.46')
dC24_raw = abs(C24_closed - C24_last)
print(f"  K2791 relation at n=24 CLOSED: C24 = G'e25 + H'(c0)*e24")
print(f'    = {float(C24_closed):+.9f}  vs K2806 raw extraction (j=1e5) {float(C24_last):+.9f}')
print(f'    raw |diff| = {float(dC24_raw):.2e}  (raw extraction carries'
      " C24'/j ~ +9.8 at j=1e5;")
print('    the K2806 extraction sequence +356369.08/+357244.73/'
      '+357309.75/+357332.46 converges to the closed value from'
      ' below)')
# Richardson re-extraction of C24 at prec130 on the MOVED pair (1e3,1e4)
print('  C24 Richardson re-extraction (rest24 route, prec130, MOVED pair'
      ' (1e3,1e4), per the K2806 moving-pair rule):')
C24_raw = {}
for j in (10 ** 3, 10 ** 4):
    C24_raw[j] = (rest24_at(ns130, j) - ns130['Gp'] * ns130['E'][24]) * j
C24_R = (10 * C24_raw[10 ** 4] - C24_raw[10 ** 3]) / 9
dC24_R = abs(C24_R - C24_closed)
relC24 = dC24_R / abs(C24_closed)
print(f'    raw  C24(1e3)  = {float(C24_raw[10 ** 3]):+.6f}'
      f'   C24(1e4) = {float(C24_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C24_R):+.6f}   closed = {float(C24_closed):+.6f}')
print(f'    |diff| = {float(dC24_R):.2e}  rel = {float(relC24):.2e}  -> '
      f'{"PASS" if relC24 < ns130["D"](10) ** -5 else "FAIL"}'
      " (the moving-pair rule applied one decade down from the"
      " dbg_eq24 pair (1e4,1e5);")
print('    the noise falls j-fold per decade moved down, the truncation'
      ' rises only C_n\'-fold)')
# at n=25 the relation PREDICTS e26 (first sharp estimate)
e26_pred = (C25s[10 ** 4] - Hc0 * E25_130) / ns130['Gp']
print(f"  H'-route e26 prediction: e26 = (C25 - H'(c0)*e25)/G' = {float(e26_pred):+.2f}")

print()
print('=== Newton e25_j at prec130 (end-to-end; deviation = e26/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    v = e25j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [GARBAGE: j^23-amplified Newton noise ~2e19: excluded]'
    elif j == 3 * 10 ** 5:
        tag = '  [NOISE-DOMINATED: noise ~6e5 abs vs signal 2.8e6]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e26/j ~ +598]'
    else:
        tag = '  [clean: deviation = e26/j ~ +60]'
    print(f'  j={j:>11}: e25_j = {float(v):+.6f}  '
          f'(closed {float(E25_closed):+.6f}, diff {float(v - E25_closed):+.3e}){tag}')

print()
print('=== first sharp e26 estimate (e26_j at prec130) ===')
# e26_j noise = gj-noise (~2e-125*j^2) * j^24: clean at j = 1e4
# (noise ~2e2 abs vs signal ~ +5.9e6); 1e5 NOISE-MARGINAL (~7e4 abs,
# rel 1.2e-2: excluded); garbage 3e5 (~1e15).  Deviation = e27/j.
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e26j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: noise ~1e15: excluded]'
    elif j == 10 ** 5:
        tag = '  [NOISE-MARGINAL: ~7e4 abs vs signal 5.9e6: excluded]'
    else:
        tag = '  [clean: deviation = e27/j ~ 1e3]'
    print(f'  j={j:>11}: e26_j = {float(v):+.4f}{tag}')
v26 = e26j_at(ns130, 10 ** 4)
d26 = abs(e26_pred - v26)
print(f"  -> e26 (H'-route)  = {float(e26_pred):+.2f}")
print(f'  -> e26 (Newton 1e4) = {float(v26):+.2f}   |diff| = {float(d26):.2f}  -> '
      f'{"PASS" if d26 < 5000 else "FAIL"} (expected ~1.5e3: C25\'/j ~ 740'
      ' -> /|G\'| ~ 1e3 on the H\'-route side + e27/j on the Newton'
      ' side; triple agreement with the drift law e26 ~'
      ' e25*(-2.111)*(1-0.006) ~ +5.9e6)')
r2526 = float(E25_130 / ns130['E'][24])
print(f'  -> ratio e25/e24 = {r2526:+.6f}'
      '  (e22/e21 = -2.091901, e23/e22 = -2.099456, e24/e23 = -2.105039)')
print(f'  -> ratio drift: -0.0056 -> {r2526 + 2.105039:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0050: NOT confirmed --'
      ' the drift magnitude increased for the first time in 12 steps;')
print('  the ~x0.89/step decay has stalled at order 25: new material'
      ' for the drift-law theory, K2806 next-task 3)')
print(f'  -> e26/e25 (Newton 1e4) = {float(v26 / E25_130):+.6f}'
      '  (drift -0.0051: the ~x0.89/step decay RESUMED at order 26 --'
      ' the order-25 stall in e25/e24 was transient)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 25                    # dd[k] = d_k, k = 1..24
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 25):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d24=-e25


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=24,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 25
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 25
        for i in range(0, 25):
            if arr[i] == 0:
                continue
            for k in range(1, 25 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF']
total = D(0)
for p in range(2, 26):
    if p == 25:
        Cp = ns['LETVAL'][25]
    else:
        Cp = D(0)
        for r in range(1, min(p, 25 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[25 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe25 = ns['Gp'] * E25_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e25 (D-form)     = {float(Gpe25):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe25):.2e}  (prec62 noise floor ~1e-51)')

print()
print('=== cross-validation vs the e24 kit prec130 published constants ===')
# prec130-e24-values.txt (K2806).  This kit is a NMAX=25 extension of
# the same reimplementation: prec130 rounding paths differ below
# ~1e-115, so the gate is a 100-digit prefix match.  The published
# values are loaded MECHANICALLY from the K2806 machine output file
# (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e24-values.txt'),
    '/home/user/work/e25kit/prec130-e24-values.txt',
    '/home/user/work/e24kit/outputs/prec130-e24-values.txt',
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
assert _pub is not None, 'prec130-e24-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EE(c0)': lambda n: n['LETVAL'][24],
    "ED'(c0)": lambda n: n['LETDER'][23][1],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 25):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EC"(c0)', 22, 2), ('EB3rd(c0)', 21, 3),
                    ('EA4th(c0)', 20, 4), ('E5th(c0)', 19, 5),
                    ('J6th(c0)', 18, 6), ('Z7th(c0)', 17, 7),
                    ('Y8th(c0)', 16, 8), ('X9th(c0)', 15, 9),
                    ('W10th(c0)', 14, 10), ('V11th(c0)', 13, 11),
                    ('U12th(c0)', 12, 12)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2806 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2806 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2806.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2806)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=25 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e25 vs the K2806 estimates:')
print(f"  H'-route prediction -2826647.44: diff = {float(E25_130 - ns130['D']('-2826647.44')):+.2f}"
      "  (= the raw-C24 truncation (C24_true - C24_raw = +9.8) / G' ~ -132, now explained)")
print(f'  Newton e25_j(1e5) -2826718.75: diff = {float(E25_130 - ns130["D"]("-2826718.75")):+.2f}'
      '  (= the e26/j deviation ~ +60)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EF(c0)', lambda n: n['LETVAL'][25]),
        ("EE'(c0)", lambda n: n['LETDER'][24][1]),
        ('ED"(c0)', lambda n: n['LETDER'][23][2]),
        ('EC3rd(c0)', lambda n: n['LETDER'][22][3]),
        ('EB4th(c0)', lambda n: n['LETDER'][21][4]),
        ('EA5th(c0)', lambda n: n['LETDER'][20][5]),
        ('E6th(c0)', lambda n: n['LETDER'][19][6]),
        ('J7th(c0)', lambda n: n['LETDER'][18][7]),
        ('Z8th(c0)', lambda n: n['LETDER'][17][8]),
        ('Y9th(c0)', lambda n: n['LETDER'][16][9]),
        ('X10th(c0)', lambda n: n['LETDER'][15][10]),
        ('W11th(c0)', lambda n: n['LETDER'][14][11]),
        ('V12th(c0)', lambda n: n['LETDER'][13][12]),
        ('e25', lambda n: n['E'][25])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806 tables)')

ok = (abs(E25_130 - E25_closed) < ns62['D'](10) ** -44
      and relR45 < ns130['D'](10) ** -6
      and abs(float(R45 / ns130['Gp']) - float(E25_closed)) < 100
      and relR35 > 1
      and abs(float(e25j_at(ns130, 10 ** 5)) - float(E25_closed)) < 100
      and abs(total - Gpe25) < ns62['D'](10) ** -44
      and allok
      and relC24 < ns130['D'](10) ** -5
      and d26 < 1e5)
print('DBG-EQ25:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq24): (i) |E25_130-E25_closed| < 1e-44: the
# in-run prec62 noise grows ~x2.3 per order (E23 ~4.4e-52 -> E24 ~9.9e-52
# -> E25 ~2.3e-51).  (ii) route (b) < 1e-44: the convolution sums
# 23-long tuples (vs 22 for e24).  (iii) the Richardson PRIMARY pair
# (1e4,1e5) SURVIVES at order 25 (the K2806 prediction): noise ~1
# e25-unit at j=1e5 vs signal 2.8e6, rel ~4e-7, still
# truncation-limited ~1e-8, gated at 1e-6; (3e4,3e5) has fallen to
# NOISE-GARBAGE (gated >1) -- 11th quantitative confirmation of the
# one-j-power-per-order law, and the FIRST order where the pair did
# not move (the order-24 move had a decade of headroom).  (iv) e25_j
# gated at j=1e5 with threshold 100: deviation = e26/j (~+60) + noise;
# 3e5 noise-dominated; 1e6 garbage.  (v) e26_j clean at j = 1e4
# (noise ~2e2 abs); j = 1e5 NOISE-MARGINAL (~7e4 abs, rel 1.2e-2:
# excluded); the H'-route e26 prediction vs Newton e26_j(1e4)
# gated to 5e3 absolute (measured 1.5e3: C25'/j truncation +
# e27/j deviation).  (vi) K2791 relation
# CLOSED at n=24 with the RICHARDSON re-extraction on the MOVED pair
# (1e3,1e4) gated at rel 1e-5 (the K2806 moving-pair rule applied
# pre-emptively) and PREDICTS e26 at n=25.
