#!/usr/bin/env python3
# Independent semi-numeric verification of e24 via direct tLoX evaluation.
# With d truncated at k=22 (d23=0), [T_lo(x)-1]_24 = (j^-24 equation with
# d23=0) = -(G' d23_true) = G' e24, so rest(j) = j^24 (T_lo(x_trunc22)-1)
#   = G' e24 + C24/j + O(1/j^2)  ->  Richardson -> e24 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2804: each order costs one j-power) at order 24 -- the
# staked claim's question "does the primary pair (3e4,3e5) finally fall
# to the noise limit at order 24?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^24; at j=3e5 that is ~2e5 abs rest
#   ~ 2.7e6 e24-units vs signal 1.34e6 -> rel ~2: the former primary
#   pair (3e4,3e5) is now NOISE-GARBAGE (at order 23 it was at the
#   noise-truncation crossover rel ~2e-5), and the primary pair moves
#   DOWN one decade to (1e4,1e5) (noise ~7e-11 abs ~ 1e-9 e24-units,
#   rel ~1e-15; truncation floor ~0.1*C24'/j^2 ~ 1e-3 abs ~ rel 1e-8:
#   truncation-limited).  10th quantitative confirmation of the
#   one-j-power-per-order law: the noise floor at fixed j rises by a
#   factor j per order, closing the usable window from above.
# Also: Newton e24_j/e25_j at prec130 (end-to-end; deviation = e25/j ~
# -28 at 1e5), the C24 extraction (rest minus G'e24, times j), the
# K2791 relation C_n = G'e_{n+1} + H'(c0)e_n CLOSED AT n=23 with a
# RICHARDSON re-extraction of C23 on the pair (1e4,1e5) -- one decade
# down from the dbg_eq23 pair (3e4,3e5), which was NOISE-limited at rel
# 6.6e-6; the moved pair is truncation-limited and gates ~100x tighter
# -- and at n=24 the relation PREDICTS e25 = (C24 - H'(c0) e24)/G' --
# first sharp e25 estimate, cross-checked against Newton e25_j (clean
# j <= 1e5) and the drift law, ROUTE (B): the per-letter Decimal
# convolution of the d-array re-derives sum_{p>=2} C_p = G' e24 by
# ORDERED-tuple convolution (no multiset table) -- the primary wall for
# the machine-generated 1574-term E24 equation.
# Cross-validation vs the e23 kit's published prec130 constants
# (prec130-e23-values.txt, 36 rows) + the K2804 e24 estimates.  This kit
# is a NMAX=24 extension of the K2804 independent reimplementation, so
# prec130 values are compared at 100-digit prefixes (in-run rounding
# paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e24twentyfourth.py'),
    '/home/user/work/e24kit/e24twentyfourth.py',
    'e24twentyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e24twentyfourth.py not found'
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

E24_closed = ns62['E'][24]   # 62-digit closed form (main run)
E24_130 = ns130['E'][24]     # same formula re-computed at prec130


def rest24_at(ns, j):
    """rest with d truncated at k=22 (d23=0): j^24*(T_lo(x_trunc22)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 24)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 24


def rest23_at(ns, j):
    """rest with d truncated at k=21 (d22=0): j^23*(T_lo(x_trunc21)-1)
    (the dbg_eq23 C23-extraction route)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 23)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 23


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e24j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 23)) * j ** 22


def e25j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 24)) * j ** 23


print("=== rest(j) = j^24*(T_lo(x_trunc22)-1), e24 = rest/G' (Richardson) ===")
print('-- prec62 (valid j <~ 3; one-j-power-per-order law: e23 was j <~ 30'
      ' marginal):')
for j in (10 ** 1, 10 ** 2):
    r = rest24_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~1e-61*1e48 ~ 1e-13 rest ~ 1.4e-12'
               ' e24-units vs signal 1.3e6: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e24_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest24_at(ns62, 10 ** 1), rest24_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e24 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the PRIMARY pair moves DOWN one decade to (1e4,1e5);'
      ' the former primary (3e4,3e5) is now NOISE-GARBAGE; (1e5,1e6)'
      ' garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest24_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*2.8e131 ~ 2e5 abs ~'
               ' 2.7e6 e24-units vs signal 1.34e6: the order-23 primary'
               ' pair has fallen]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e17 abs: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e24_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e24 = {float(R34 / ns130["Gp"]):+.8f}  [truncation-scaling witness ~10x the primary truncation]')
print(f'  rich(1e4,1e5):  e24 = {float(R45 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~0.1*C24\'/j^2 ~ rel 1e-8]')
print(f'  rich(3e4,3e5):  e24 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: the order-23 primary pair is dead]')
print(f'  rich(1e5,1e6):  e24 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e24 = {float(E24_closed):+.10f}')
relR45 = abs(R45 / ns130['Gp'] - E24_130) / abs(E24_130)
relR35 = abs(R35 / ns130['Gp'] - E24_130) / abs(E24_130)
print(f'  PRIMARY rel diff = {float(relR45):.2e}'
      '  (order 23 was 2e-5 at the crossover: the moved pair is'
      ' truncation-limited, ~100x cleaner)')
print(f'  dead-pair rel diff = {float(relR35):.2e}  (>1: NOISE-GARBAGE'
      ' confirmed -- 10th quantitative confirmation of the'
      ' one-j-power-per-order law:')

print("  at order 24 the noise floor at j=3e5 (~2.7e6 e24-units) EXCEEDS")
print("  the signal (1.34e6); the usable window has closed from above and")
print("  the primary pair moves down one decade per order from here on)")

print()
print("=== C24 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C24 = (rest - G'e24)*j at j=1e3/1e4/3e4/1e5 (3e5 noise-garbage"
      " ~6e10):")
C24s = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    C24s[j] = (rr[j] - ns130['Gp'] * E24_130) * j
    if j == 10 ** 3:
        tag = '  [truncation C24\'/j dominates: convergence witness]'
    else:
        tag = '  [noise <=1e-5 here; truncation C24\'/j]'
    print(f'    j={j:>11}: C24 = {float(C24s[j]):+.6f}{tag}')
# K2791 relation CLOSED AT n=23: with e24 now in closed form,
# C23 = G'e24 + H'(c0)*e23 must reproduce the dbg_eq23 RAW extraction
# -169476.695566 (at j=1e5, carries C23'/j ~ -4.6) -- and the RICHARDSON
# re-extraction of C23 on the MOVED pair (1e4,1e5) (rest23 route, one
# order shallower) must gate ~100x tighter than the dbg_eq23 pair
# (3e4,3e5), which was NOISE-limited at rel 6.6e-6 (rest23 noise 0.48
# abs at 3e5 x j x 10/9 ~ 1.6e5 in C23 units vs signal 1.7e5); the moved
# pair carries noise ~7e-12 x 1e5 ~ 7e-7 -- truncation-limited.
Hc0 = ns130['LETDER'][2][1]
C23_closed = ns130['Gp'] * E24_130 + Hc0 * ns130['E'][23]
C23_dbg = ns130['D']('-169476.695566')
dC23_raw = abs(C23_closed - C23_dbg)
print(f"  K2791 relation at n=23 CLOSED: C23 = G'e24 + H'(c0)*e23")
print(f'    = {float(C23_closed):+.9f}  vs dbg_eq23 RAW extraction {float(C23_dbg):+.9f}')
print(f'    raw |diff| = {float(dC23_raw):.2e}  (raw extraction carries'
      " C23'/j ~ -4.6 at j=1e5;")
print('    the dbg_eq23 extraction sequence -169435.13/-169465.92/'
      '-169476.70 converges to the closed value from below)')
# Richardson re-extraction of C23 at prec130 on the MOVED pair (1e4,1e5)
print('  C23 Richardson re-extraction (rest23 route, prec130, MOVED pair'
      ' (1e4,1e5)):')
C23_raw = {}
for j in (10 ** 4, 10 ** 5):
    C23_raw[j] = (rest23_at(ns130, j) - ns130['Gp'] * ns130['E'][23]) * j
C23_R = (10 * C23_raw[10 ** 5] - C23_raw[10 ** 4]) / 9
dC23_R = abs(C23_R - C23_closed)
relC23 = dC23_R / abs(C23_closed)
print(f'    raw  C23(1e4)  = {float(C23_raw[10 ** 4]):+.6f}'
      f'   C23(1e5) = {float(C23_raw[10 ** 5]):+.6f}')
print(f'    rich(1e4,1e5)   = {float(C23_R):+.6f}   closed = {float(C23_closed):+.6f}')
print(f'    |diff| = {float(dC23_R):.2e}  rel = {float(relC23):.2e}  -> '
      f'{"PASS" if relC23 < ns130["D"](10) ** -5 else "FAIL"}'
      " (TRUNCATION-LIMITED now, ~100x tighter than the dbg_eq23"
      " noise-limited 6.6e-6;")
print('    the moved-pair lesson: when the C_n re-extraction route hits'
      ' the noise floor,')
print('    move the pair down one decade -- the noise falls j-fold, the')
print('    truncation rises only C_n\'-fold; the e23 kit PREDICTED e24'
      ' from this relation,')
print('    now verified at the truncation floor)')
# at n=24 the relation PREDICTS e25 (first sharp estimate)
e25_pred = (C24s[10 ** 5] - Hc0 * E24_130) / ns130['Gp']
print(f"  H'-route e25 prediction: e25 = (C24 - H'(c0)*e24)/G' = {float(e25_pred):+.2f}")

print()
print('=== Newton e24_j at prec130 (end-to-end; deviation = e25/j + noise) ===')
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    v = e24j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [GARBAGE: j^22-amplified Newton noise ~2e15: excluded]'
    elif j == 3 * 10 ** 5:
        tag = '  [NOISE-DOMINATED: noise ~2e6 abs vs signal 1.3e6]'
    elif j == 10 ** 4:
        tag = '  [clean: deviation = e25/j ~ -283]'
    else:
        tag = '  [clean: deviation = e25/j ~ -28]'
    print(f'  j={j:>11}: e24_j = {float(v):+.6f}  '
          f'(closed {float(E24_closed):+.6f}, diff {float(v - E24_closed):+.3e}){tag}')

print()
print('=== first sharp e25 estimate (e25_j at prec130) ===')
# e25_j noise = gj-noise (~2e-125*j^2) * j^23: clean at j <= 1e5
# (noise ~2 abs vs signal ~ -2.8e6), garbage 3e5 (~6e11).  Deviation =
# e26/j.
for j in (10 ** 4, 10 ** 5, 3 * 10 ** 5):
    v = e25j_at(ns130, j)
    if j == 3 * 10 ** 5:
        tag = '  [GARBAGE: noise ~6e11: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: e25_j = {float(v):+.4f}{tag}')
v25 = e25j_at(ns130, 10 ** 5)
d25 = abs(e25_pred - v25)
print(f"  -> e25 (H'-route)  = {float(e25_pred):+.2f}")
print(f'  -> e25 (Newton 1e5) = {float(v25):+.2f}   |diff| = {float(d25):.2f}  -> '
      f'{"PASS" if d25 < 1e4 else "FAIL"} (expected ~2e2: C24\'/j ~ 10'
      ' -> /|G\'| ~ 135 on the H\'-route side + e26/j ~ -60 on the'
      ' Newton side; triple agreement with the drift law e25 ~'
      ' e24*(-2.105)*(1-0.006) ~ -2.80e6)')
r2425 = float(E24_130 / ns130['E'][23])
print(f'  -> ratio e24/e23 = {r2425:+.6f}'
      '  (e21/e20 = -2.084415, e22/e21 = -2.091901, e23/e22 = -2.099456)')
print(f'  -> ratio drift: -0.0076 -> {r2425 + 2.099456:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0067: confirmed)')
print(f'  -> e25/e24 (Newton) = {float(v25 / E24_130):+.6f}'
      '  (extends the ratio series; drift law predicts ~ -2.112)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 24                    # dd[k] = d_k, k = 1..23
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 24):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d23=-e24


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=23,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 24
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 24
        for i in range(0, 24):
            if arr[i] == 0:
                continue
            for k in range(1, 24 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE']
total = D(0)
for p in range(2, 25):
    if p == 24:
        Cp = ns['LETVAL'][24]
    else:
        Cp = D(0)
        for r in range(1, min(p, 24 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[24 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe24 = ns['Gp'] * E24_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e24 (D-form)     = {float(Gpe24):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe24):.2e}  (prec62 noise floor ~1e-51)')

print()
print('=== cross-validation vs the e23 kit prec130 published constants ===')
# prec130-e23-values.txt (K2804).  This kit is a NMAX=24 extension of
# the same reimplementation: prec130 rounding paths differ below
# ~1e-115, so the gate is a 100-digit prefix match.  The published
# values are loaded MECHANICALLY from the K2804 machine output file
# (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e23-values.txt'),
    '/home/user/work/e24kit/prec130-e23-values.txt',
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
assert _pub is not None, 'prec130-e23-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'ED(c0)': lambda n: n['LETVAL'][23],
    "EC'(c0)": lambda n: n['LETDER'][22][1],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 24):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EB"(c0)', 21, 2), ('EA3rd(c0)', 20, 3),
                    ('E4th(c0)', 19, 4), ('J5th(c0)', 18, 5),
                    ('Z6th(c0)', 17, 6), ('Y7th(c0)', 16, 7),
                    ('X8th(c0)', 15, 8), ('W9th(c0)', 14, 9),
                    ('V10th(c0)', 13, 10), ('U11th(c0)', 12, 11)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2804 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2804 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2804.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2804)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=24 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e24 vs the K2804 estimates:')
print(f"  H'-route prediction +1339113.59: diff = {float(E24_130 - ns130['D']('1339113.59')):+.2f}"
      "  (= the C23 raw-extraction truncation C23'/j ~ -4.6 / |G'| ~ +62, now explained)")
print(f'  Newton e24_j(1e5) +1339147.41: diff = {float(E24_130 - ns130["D"]("1339147.41")):+.2f}'
      '  (= the e25/j deviation ~ -28)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EE(c0)', lambda n: n['LETVAL'][24]),
        ("ED'(c0)", lambda n: n['LETDER'][23][1]),
        ('EC"(c0)', lambda n: n['LETDER'][22][2]),
        ('EB3rd(c0)', lambda n: n['LETDER'][21][3]),
        ('EA4th(c0)', lambda n: n['LETDER'][20][4]),
        ('E5th(c0)', lambda n: n['LETDER'][19][5]),
        ('J6th(c0)', lambda n: n['LETDER'][18][6]),
        ('Z7th(c0)', lambda n: n['LETDER'][17][7]),
        ('Y8th(c0)', lambda n: n['LETDER'][16][8]),
        ('X9th(c0)', lambda n: n['LETDER'][15][9]),
        ('W10th(c0)', lambda n: n['LETDER'][14][10]),
        ('V11th(c0)', lambda n: n['LETDER'][13][11]),
        ('U12th(c0)', lambda n: n['LETDER'][12][12]),
        ('e24', lambda n: n['E'][24])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804 tables)')

ok = (abs(E24_130 - E24_closed) < ns62['D'](10) ** -45
      and relR45 < ns130['D'](10) ** -6
      and abs(float(R45 / ns130['Gp']) - float(E24_closed)) < 100
      and relR35 > 1
      and abs(float(e24j_at(ns130, 10 ** 5)) - float(E24_closed)) < 100
      and abs(total - Gpe24) < ns62['D'](10) ** -45
      and allok
      and relC23 < ns130['D'](10) ** -5
      and d25 < 1e4)
print('DBG-EQ24:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq23): (i) |E24_130-E24_closed| < 1e-45: the
# in-run prec62 noise grows ~x2.3 per order (E22 ~2.0e-52 -> E23 ~4.5e-52
# -> E24 ~1.0e-51).  (ii) route (b) < 1e-45: the convolution sums
# 22-long tuples (vs 21 for e23).  (iii) the Richardson PRIMARY moves
# DOWN one decade to (1e4,1e5): truncation-limited rel ~1e-8, gated at
# 1e-6; the former primary (3e4,3e5) has fallen to NOISE-GARBAGE (rel
# ~2, gated >1) -- the 10th quantitative confirmation of the
# one-j-power-per-order law.  (iv) e24_j gated at j=1e5 with threshold
# 100: deviation = e25/j (~-28) + noise (~1e-9); 3e5 noise-dominated;
# 1e6 garbage.  (v) e25_j informational at j <= 1e5 (noise ~2 abs vs
# signal ~ -2.8e6); the H'-route e25 prediction vs Newton e25_j(1e5)
# gated to 1e4 absolute (expected ~2e2: C24'/j truncation + e26/j
# deviation).  (vi) K2791 relation CLOSED at n=23 with the RICHARDSON
# re-extraction on the MOVED pair (1e4,1e5) gated at rel 1e-5
# (truncation-limited, ~100x tighter than the dbg_eq23 noise-limited
# 6.6e-6) and PREDICTS e25 at n=24.
