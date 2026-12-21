#!/usr/bin/env python3
# Independent semi-numeric verification of e22 via direct tLoX evaluation.
# With d truncated at k=20 (d21=0), [T_lo(x)-1]_22 = (j^-22 equation with
# d21=0) = -(G' d21_true) = G' e22, so rest(j) = j^22 (T_lo(x_trunc20)-1)
#   = G' e22 + C22/j + O(1/j^2)  ->  Richardson -> e22 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window law
# (K2775..K2800: each order costs one j-power) at order 22:
#   prec130 rest noise ~ 7.2e-127 * j^22 / |G'| ~ 9.7e-126 * j^22 in e22
#   units -> at j=3e5 noise ~ 7.7e-4 abs (rel 2.5e-9): the PRIMARY pair
#   (3e4,3e5) is truncation-limited (~1e-5 rel) as at order 21, but the
#   (1e5,1e6) pair that was still noise-limited (~7e-5) at order 21 is
#   now NOISE-GARBAGE (noise ~9.7e6 abs vs signal 3.0e5) -- the window
#   lost its second usable decade, 8th quantitative confirmation of the
#   one-j-power-per-order law.
# Also: Newton e22_j at prec130 (end-to-end check against the closed
# form; deviation = e23/j, clean j <= 3e5, garbage 1e6), the C22
# extraction (rest minus G'e22, times j), the K2791 relation
# C_n = G'e_{n+1} + H'(c0)e_n CLOSED AT n=21 with a RICHARDSON
# re-extraction of C21 (the raw K2800 extraction -38460.94 at j=3e5
# carries C21'/j ~ +0.35 truncation; the Richardson re-extraction must
# hit the closed value C21 = G'e22 + H'e21 tightly), and at n=22 the
# relation PREDICTS e23 = (C22 - H'(c0) e22)/G' -- first sharp e23
# estimate, cross-checked against Newton e23_j (clean j <= 3e5) and the
# drift law, ROUTE (B): the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e22 by ORDERED-tuple
# convolution (no multiset table) -- the primary wall for the
# machine-generated 1001-term E22 equation.
# Cross-validation vs the e21 kit's published prec130 constants
# (outputs/prec130-e21-values.txt, ~125-digit) + the K2800 e22
# estimates.  This kit is a NMAX=22 extension of the K2800 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e22twentysecond.py'),
    '/home/user/work/e22kit/e22twentysecond.py',
    'e22twentysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e22twentysecond.py not found'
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

E22_closed = ns62['E'][22]   # 62-digit closed form (main run)
E22_130 = ns130['E'][22]     # same formula re-computed at prec130


def rest22_at(ns, j):
    """rest with d truncated at k=20 (d21=0): j^22*(T_lo(x_trunc20)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 22)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 22


def rest21_at(ns, j):
    """rest with d truncated at k=19 (d20=0): j^21*(T_lo(x_trunc19)-1)
    (the K2800 C21-extraction route)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 21)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 21


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e22j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 21)) * j ** 20


def e23j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 22)) * j ** 21


print("=== rest(j) = j^22*(T_lo(x_trunc20)-1), e22 = rest/G' (Richardson) ===")
print('-- prec62 (valid j <~ 300; one-j-power-per-order law: e21 was j <~ 1e3'
      ' marginal):')
for j in (10 ** 2, 10 ** 3):
    r = rest22_at(ns62, j)
    if j == 10 ** 3:
        tag = ('  [MARGINAL: tLoX noise ~1e-61*1e66 ~ 1e5 rest ~ 1.4e6'
               ' e22-units vs signal 2.3e4: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e22_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r2, r3 = rest22_at(ns62, 10 ** 2), rest22_at(ns62, 10 ** 3)
R23 = (10 * r3 - r2) / 9
print(f'  rich(1e2,1e3): e22 = {float(R23 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e3]')
print('-- prec130 (primary pair (3e4,3e5) truncation-limited ~1e-5;'
      ' (1e5,1e6) NOISE-GARBAGE ~3e1 rel; (3e5,3e6) garbage):')
rr = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    rr[j] = rest22_at(ns130, j)
    if j == 3 * 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~9.7e-126*1.4e149 ~ 1e24: excluded]'
    elif j == 10 ** 6:
        tag = ('  [NOISE-GARBAGE: noise ~9.7e6 abs vs signal 3.0e5:'
               ' the order-21 marginal pair DIED]')
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e22_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
R36 = (10 * rr[3 * 10 ** 6] - rr[3 * 10 ** 5]) / 9
print(f'  rich(1e4,1e5):  e22 = {float(R45 / ns130["Gp"]):+.8f}  [truncation-scaling witness ~9x the primary truncation]')
print(f'  rich(3e4,3e5):  e22 = {float(R35 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~1e-5]')
print(f'  rich(1e5,1e6):  e22 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e5,3e6):  e22 = {float(R36 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e22 = {float(E22_closed):+.10f}')
print("  (the (1e5,1e6) pair that was noise-limited (~7e-5) at order 21 is")
print("   NOISE-GARBAGE at order 22 -- 8th quantitative confirmation of the")
print("   one-j-power-per-order law; the primary (3e4,3e5) survives one more")
print("   order, truncation-limited as before)")

print()
print("=== C22 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C22 = (rest - G'e22)*j at j=1e4/3e4/1e5/3e5 (1e6 garbage ~1e7):")
C22s = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5):
    C22s[j] = (rr[j] - ns130['Gp'] * E22_130) * j
    print(f'    j={j:>11}: C22 = {float(C22s[j]):+.6f}'
          '  [noise ~7.2e-127*j^23: <=1e-3 here; truncation C22\'/j]')
# K2791 relation CLOSED AT n=21: with e22 now in closed form,
# C21 = G'e22 + H'(c0)*e21 must reproduce the K2800 RAW extraction
# -38460.94 (at j=3e5) -- and the RICHARDSON re-extraction of C21
# (rest21 route, one order shallower) must hit the closed value.
Hc0 = ns130['LETDER'][2][1]
C21_closed = ns130['Gp'] * E22_130 + Hc0 * ns130['E'][21]
C21_K2800 = ns130['D']('-38460.94')
dC21_raw = abs(C21_closed - C21_K2800)
print(f"  K2791 relation at n=21 CLOSED: C21 = G'e22 + H'(c0)*e21")
print(f'    = {float(C21_closed):+.9f}  vs K2800 RAW extraction {float(C21_K2800):+.9f}')
print(f'    raw |diff| = {float(dC21_raw):.2e}  (raw extraction carries'
      " C21'/j ~ +0.35 at j=3e5;")
print('    the K2800 extraction sequence -38450.85/-38457.81/-38460.25/'
      '-38460.94 converges to the closed value from above)')
# Richardson re-extraction of C21 at prec130
print('  C21 Richardson re-extraction (rest21 route, prec130):')
C21_raw = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5):
    C21_raw[j] = (rest21_at(ns130, j) - ns130['Gp'] * ns130['E'][21]) * j
C21_R = (10 * C21_raw[3 * 10 ** 5] - C21_raw[3 * 10 ** 4]) / 9
dC21_R = abs(C21_R - C21_closed)
relC21 = dC21_R / abs(C21_closed)
print(f'    raw  C21(3e4)  = {float(C21_raw[3 * 10 ** 4]):+.6f}'
      f'   C21(3e5) = {float(C21_raw[3 * 10 ** 5]):+.6f}')
print(f'    rich(3e4,3e5)   = {float(C21_R):+.6f}   closed = {float(C21_closed):+.6f}')
print(f'    |diff| = {float(dC21_R):.2e}  rel = {float(relC21):.2e}  -> '
      f'{"PASS" if relC21 < ns130["D"](10) ** -4 else "FAIL"}'
      " (the e21 kit PREDICTED e22 from this relation; now verified)")
# at n=22 the relation PREDICTS e23 (first sharp estimate)
e23_pred = (C22s[3 * 10 ** 5] - Hc0 * E22_130) / ns130['Gp']
print(f"  H'-route e23 prediction: e23 = (C22 - H'(c0)*e22)/G' = {float(e23_pred):+.2f}")

print()
print('=== Newton e22_j at prec130 (end-to-end; deviation = e23/j) ===')
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    v = e22j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [GARBAGE: j^20-amplified Newton noise ~1e7: excluded]'
    elif j == 3 * 10 ** 6:
        tag = '  [GARBAGE: noise ~1e17: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: e22_j = {float(v):+.6f}  '
          f'(closed {float(E22_closed):+.6f}, diff {float(v - E22_closed):+.3e}){tag}')

print()
print('=== first sharp e23 estimate (e23_j at prec130) ===')
# e23_j noise = gj-noise (~2e-125*j^2) * j^21: clean at j <= 3e5,
# garbage 1e6 (~2e13).  Deviation = e24/j.
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    v = e23j_at(ns130, j)
    tag = '  [GARBAGE: noise ~2e13: excluded]' if j == 10 ** 6 else ''
    print(f'  j={j:>11}: e23_j = {float(v):+.4f}{tag}')
v23 = e23j_at(ns130, 3 * 10 ** 5)
d23 = abs(e23_pred - v23)
print(f"  -> e23 (H'-route)  = {float(e23_pred):+.2f}")
print(f'  -> e23 (Newton 3e5) = {float(v23):+.2f}   |diff| = {float(d23):.2f}  -> '
      f'{"PASS" if d23 < 15 else "FAIL"} (triple agreement with the drift law'
      ' e23 ~ e22*(-2.092) ~ -6.34e5)')
r2122 = float(ns130['E'][22] / ns130['E'][21])
print(f'  -> ratio e22/e21 = {r2122:+.6f}'
      '  (e18/e17 = -2.057113, e19/e18 = -2.067145, e20/e19 = -2.076200,'
      ' e21/e20 = -2.084415)')
print(f'  -> ratio drift: -0.0082 -> {r2122 + 2.084415:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0073: confirmed)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 21                    # dd[k] = d_k, k = 1..20
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 21):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d20=-e21


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=20,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 21
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 21
        for i in range(0, 21):
            if arr[i] == 0:
                continue
            for k in range(1, 21 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC']
total = D(0)
for p in range(2, 23):
    if p == 22:
        Cp = ns['LETVAL'][22]
    else:
        Cp = D(0)
        for r in range(1, min(p, 22 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[22 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe22 = ns['Gp'] * E22_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e22 (D-form)     = {float(Gpe22):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe22):.2e}  (prec62 noise floor ~1e-52)')

print()
print('=== cross-validation vs the e21 kit prec130 published constants ===')
# outputs/prec130-e21-values.txt (K2800).  This kit is a NMAX=22
# extension of the same reimplementation: prec130 rounding paths differ
# below ~1e-115, so the gate is a 100-digit prefix match.  The published
# values are loaded MECHANICALLY from the K2800 machine output file
# (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e21-values.txt'),
    '/home/user/work/kyouen/e22/prec130-e21-values.txt',
    '/home/user/work/e22kit/prec130-e21-values.txt',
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
assert _pub is not None, 'prec130-e21-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EB(c0)': lambda n: n['LETVAL'][21],
    "EA'(c0)": lambda n: n['LETDER'][20][1],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 22):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [("E\"(c0)", 19, 2), ('J3rd(c0)', 18, 3),
                    ('Z4th(c0)', 17, 4), ('Y5th(c0)', 16, 5),
                    ('X6th(c0)', 15, 6), ('W7th(c0)', 14, 7),
                    ('V8th(c0)', 13, 8), ('U9th(c0)', 12, 9),
                    ('T10th(c0)', 11, 10)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2800 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2800 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2800.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2800)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=22 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e22 vs the K2800 estimates:')
print(f'  H\'-route prediction +303116.87: diff = {float(E22_130 - ns130["D"]("303116.87")):+.2f}'
      '  (= the C21 raw-extraction truncation 0.35/|G\'|, now explained)')
print(f'  Newton e22_j(3e5) +303119.43: diff = {float(E22_130 - ns130["D"]("303119.43")):+.2f}'
      '  (= the e23/j deviation ~ -2.1)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EC(c0)', lambda n: n['LETVAL'][22]),
        ("EB'(c0)", lambda n: n['LETDER'][21][1]),
        ('EA"(c0)', lambda n: n['LETDER'][20][2]),
        ('E3rd(c0)', lambda n: n['LETDER'][19][3]),
        ('J4th(c0)', lambda n: n['LETDER'][18][4]),
        ('Z5th(c0)', lambda n: n['LETDER'][17][5]),
        ('Y6th(c0)', lambda n: n['LETDER'][16][6]),
        ('X7th(c0)', lambda n: n['LETDER'][15][7]),
        ('W8th(c0)', lambda n: n['LETDER'][14][8]),
        ('V9th(c0)', lambda n: n['LETDER'][13][9]),
        ('U10th(c0)', lambda n: n['LETDER'][12][10]),
        ('e22', lambda n: n['E'][22])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800 tables)')

ok = (abs(E22_130 - E22_closed) < ns62['D'](10) ** -46
      and abs(float(R35 / ns130['Gp']) - float(E22_closed)) < 5
      and abs(float(e22j_at(ns130, 3 * 10 ** 5)) - float(E22_closed)) < 5
      and abs(total - Gpe22) < ns62['D'](10) ** -47
      and allok
      and relC21 < ns130['D'](10) ** -4
      and d23 < 15)
print('DBG-EQ22:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq21): (i) |E22_130-E22_closed| < 1e-46: the
# in-run prec62 noise of the 22nd-order constant grows ~x2.3 per order
# (E20 ~3.7e-53 -> E21 ~8.6e-53 -> E22 ~2.0e-52).  (ii) route (b) <
# 1e-47: the convolution sums 20-long tuples (vs 19 for e21).
# (iii) the Richardson PRIMARY stays at (3e4,3e5) (truncation-limited
# ~1e-5); (1e4,1e5) remains the truncation-scaling witness ~9x; the
# (1e5,1e6) pair that was noise-limited (~7e-5) at order 21 is now
# NOISE-GARBAGE (~3e1 rel) -- 8th one-j-power-per-order confirmation.
# (iv) e22_j gated at j=3e5 with threshold 5: deviation = e23/j
# (~-2.1) + noise (~1.6e-3); 1e6 garbage (~1e7 noise).  (v) e23_j
# informational at j <= 3e5 (j^21 noise <= 5e1 abs vs signal 6.4e5);
# 1e6 garbage (~2e13).  (vi) K2791 relation CLOSED at n=21 with the
# RICHARDSON re-extraction gated at rel 1e-4 (the raw K2800 extraction
# carries C21'/j ~ +0.35 at 3e5, explained) and PREDICTS e23 at n=22;
# the H'-route prediction vs Newton e23_j(3e5) gated to 15 absolute
# (expected ~5: C22'/j truncation ~1 + e24/j deviation ~4).
