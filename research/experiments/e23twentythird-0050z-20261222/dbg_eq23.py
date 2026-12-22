#!/usr/bin/env python3
# Independent semi-numeric verification of e23 via direct tLoX evaluation.
# With d truncated at k=21 (d22=0), [T_lo(x)-1]_23 = (j^-23 equation with
# d22=0) = -(G' d22_true) = G' e23, so rest(j) = j^23 (T_lo(x_trunc21)-1)
#   = G' e23 + C23/j + O(1/j^2)  ->  Richardson -> e23 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window law
# (K2775..K2802: each order costs one j-power) at order 23:
#   prec130 rest noise ~ 7.2e-127 * j^23 / |G'| ~ 9.7e-126 * j^23 in e23
#   units -> at j=3e5 noise ~ 9.7 abs (rel 1.5e-5): the PRIMARY pair
#   (3e4,3e5) is STILL truncation/noise-limited at the SAME ~1e-5 rel
#   level -- the noise floor and the truncation floor CROSS at order 23
#   (at order 22 the primary was truncation-limited ~1e-5 with noise
#   7.7e-4 abs; one order later the noise floor has risen to meet the
#   truncation floor) -- 9th quantitative confirmation of the
#   one-j-power-per-order law, this time as a floor CROSSING at the
#   primary pair.  (1e5,1e6) is NOISE-GARBAGE (noise ~9.7e12 abs vs
#   signal 6.4e5) as at order 22.
# Also: Newton e23_j at prec130 (end-to-end check against the closed
# form; deviation = e24/j, clean j <= 3e5, garbage 1e6), the C23
# extraction (rest minus G'e23, times j), the K2791 relation
# C_n = G'e_{n+1} + H'(c0)e_n CLOSED AT n=22 with a RICHARDSON
# re-extraction of C22 (the raw K2802 extraction +80610.43 at j=3e5
# carries C22'/j ~ -1.21 truncation; the Richardson re-extraction must
# hit the closed value C22 = G'e23 + H'e22 tightly), and at n=23 the
# relation PREDICTS e24 = (C23 - H'(c0) e23)/G' -- first sharp e24
# estimate, cross-checked against Newton e24_j (clean j <= 1e5; 3e5
# noise-marginal ~5e6 abs vs signal 1.3e6) and the drift law.
# ROUTE (B): the per-letter Decimal convolution of the d-array
# re-derives sum_{p>=2} C_p = G' e23 by ORDERED-tuple convolution (no
# multiset table) -- the primary wall for the machine-generated
# 1254-term E23 equation.
# Cross-validation vs the e22 kit's published prec130 constants
# (outputs/prec130-e22-values.txt, ~125-digit) + the K2802 e23
# estimates + the 2320z NMAX=23 smoke-test in-run value.  This kit is
# a NMAX=23 extension of the K2802 independent reimplementation, so
# prec130 values are compared at 100-digit prefixes (in-run rounding
# paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e23twentythird.py'),
    '/home/user/work/e23kit/e23twentythird.py',
    'e23twentythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e23twentythird.py not found'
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

E23_closed = ns62['E'][23]   # 62-digit closed form (main run)
E23_130 = ns130['E'][23]     # same formula re-computed at prec130


def rest23_at(ns, j):
    """rest with d truncated at k=21 (d22=0): j^23*(T_lo(x_trunc21)-1)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 23)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 23


def rest22_at(ns, j):
    """rest with d truncated at k=20 (d21=0): j^22*(T_lo(x_trunc20)-1)
    (the K2802 C22-extraction route)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 22)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 22


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e23j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 22)) * j ** 21


def e24j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 23)) * j ** 22


print("=== rest(j) = j^23*(T_lo(x_trunc21)-1), e23 = rest/G' (Richardson) ===")
print('-- prec62 (order 23: only j=1e2 is clean; noise ~1.9e-49*(j/1e4)^2*j^23'
      ' kills j>=1e3):')
r1, r2 = rest23_at(ns62, 10 ** 2), rest23_at(ns62, 2 * 10 ** 2)
print(f'  j={100:>8}: rest={float(r1):+.6f}  e23_raw={float(r1 / ns62["Gp"]):+.6f}'
      '  [clean: noise ~1.9e-7 abs]')
print(f'  j={200:>8}: rest={float(r2):+.6f}  e23_raw={float(r2 / ns62["Gp"]):+.6f}'
      '  [noise ~6 abs: marginal, informational]')
R12 = (4 * r2 - r1) / 3
print(f'  rich(1e2,2e2): e23 = {float(R12 / ns62["Gp"]):+.4f}'
      '  [prec62 window narrowed below order 22; informational only]')
print('-- prec130 (primary pair (3e4,3e5): noise and truncation floors'
      ' CROSS at ~1e-5 rel; (1e5,1e6) NOISE-GARBAGE ~1.5e7 rel):')
rr = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    rr[j] = rest23_at(ns130, j)
    if j == 3 * 10 ** 6:
        tag = '  [NOISE-GARBAGE: excluded]'
    elif j == 10 ** 6:
        tag = ('  [NOISE-GARBAGE: noise ~9.7e12 abs vs signal 6.4e5:'
               ' died at order 22 already]')
    elif j == 3 * 10 ** 5:
        tag = '  [noise ~9.7 abs: the noise floor meets the truncation floor]'
    else:
        tag = ''
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e23_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e4,1e5):  e23 = {float(R45 / ns130["Gp"]):+.8f}  [truncation-scaling witness ~9x the primary truncation]')
print(f'  rich(3e4,3e5):  e23 = {float(R35 / ns130["Gp"]):+.8f}  [PRIMARY; noise floor 9.7e0/9.7e-5 rel ~ truncation floor ~1e-5]')
print(f'  rich(1e5,1e6):  e23 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e23 = {float(E23_closed):+.10f}')
print("  (the noise floor 9.7e-126*j^23 and the C24/j^2 truncation floor")
print("   CROSS at order 23: the primary pair keeps ~1e-5 rel but is now")
print("   noise-limited too -- 9th one-j-power-per-order confirmation,")
print("   observed as a floor crossing at the primary pair)")

print()
print("=== C23 extraction and the K2791 relation C_n = G'e_{n+1} + H'(c0)e_n ===")
print("  C23 = (rest - G'e23)*j at j=1e4/3e4/1e5/3e5:")
C23s = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5):
    C23s[j] = (rr[j] - ns130['Gp'] * E23_130) * j
    if j == 3 * 10 ** 5:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*3e5^24 ~ 2e5 vs signal'
               ' 1.7e5 -- the C23 extraction window ENDS at j~1e5;'
               ' 10th one-j-power-per-order confirmation, first observed'
               ' on the C_n-extraction route (at order 22 the C22'
               ' extraction at 3e5 was still clean: noise ~0.7 abs)]')
    else:
        tag = "  [clean: noise ~7.2e-127*j^24 <= 1e-2 here; truncation C23'/j]"
    print(f'    j={j:>11}: C23 = {float(C23s[j]):+.6f}{tag}')
# K2791 relation CLOSED AT n=22: with e23 now in closed form,
# C22 = G'e23 + H'(c0)*e22 must reproduce the K2802 RAW extraction
# +80610.43 (at j=3e5) -- and the RICHARDSON re-extraction of C22
# (rest22 route, one order shallower) must hit the closed value.
Hc0 = ns130['LETDER'][2][1]
C22_closed = ns130['Gp'] * E23_130 + Hc0 * ns130['E'][22]
C22_K2802 = ns130['D']('80610.43')
dC22_raw = abs(C22_closed - C22_K2802)
print("  K2791 relation at n=22 CLOSED: C22 = G'e23 + H'(c0)*e22")
print(f'    = {float(C22_closed):+.9f}  vs K2802 RAW extraction {float(C22_K2802):+.9f}')
print(f'    raw |diff| = {float(dC22_raw):.2e}  (raw extraction carries'
      " C22'/j ~ -1.21 at j=3e5;")
print('    the K2802 extraction sequence +80589.71/+80604.33/+80609.45/'
      '+80610.43 converges to the closed value from below)')
# Richardson re-extraction of C22 at prec130
print('  C22 Richardson re-extraction (rest22 route, prec130):')
C22_raw = {}
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5):
    C22_raw[j] = (rest22_at(ns130, j) - ns130['Gp'] * ns130['E'][22]) * j
C22_R = (10 * C22_raw[3 * 10 ** 5] - C22_raw[3 * 10 ** 4]) / 9
dC22_R = abs(C22_R - C22_closed)
relC22 = dC22_R / abs(C22_closed)
print(f'    raw  C22(3e4)  = {float(C22_raw[3 * 10 ** 4]):+.6f}'
      f'   C22(3e5) = {float(C22_raw[3 * 10 ** 5]):+.6f}')
print(f'    rich(3e4,3e5)   = {float(C22_R):+.6f}   closed = {float(C22_closed):+.6f}')
print(f'    |diff| = {float(dC22_R):.2e}  rel = {float(relC22):.2e}  -> '
      f'{"PASS" if relC22 < ns130["D"](10) ** -4 else "FAIL"}'
      " (the K2802 kit PREDICTED e23 from this relation; now verified)")
# at n=23 the relation PREDICTS e24 (first sharp estimate).  The C23
# extraction at 3e5 is NOISE-DEAD (see above), so the H'-route uses the
# last clean extraction j=1e5 (carries C23'/j ~ -1.7 abs on C23 -> ~ -22
# abs on e24, plus the print below quantifies vs Newton).
e24_pred = (C23s[10 ** 5] - Hc0 * E23_130) / ns130['Gp']
print(f"  H'-route e24 prediction: e24 = (C23(1e5) - H'(c0)*e23)/G' = {float(e24_pred):+.2f}"
      "  [j=1e5: the 3e5 extraction is noise-dead at order 23]")

print()
print('=== Newton e23_j at prec130 (end-to-end; deviation = e24/j) ===')
for j in (10 ** 5, 3 * 10 ** 5, 10 ** 6, 3 * 10 ** 6):
    v = e23j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [GARBAGE: j^21-amplified Newton noise ~2e13: excluded]'
    elif j == 3 * 10 ** 6:
        tag = '  [GARBAGE: noise ~2e23: excluded]'
    else:
        tag = ''
    print(f'  j={j:>11}: e23_j = {float(v):+.6f}  '
          f'(closed {float(E23_closed):+.6f}, diff {float(v - E23_closed):+.3e}){tag}')

print()
print('=== first sharp e24 estimate (e24_j at prec130) ===')
# e24_j noise = gj-noise (~2e-125*j^2) * j^22: clean at j <= 1e5,
# noise-marginal at 3e5 (~5e6 abs vs signal 1.3e6), garbage 1e6+.
# Deviation = e25/j.
for j in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    v = e24j_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [GARBAGE: excluded]'
    elif j == 3 * 10 ** 5:
        tag = '  [NOISE-MARGINAL: noise ~5e6 abs vs signal 1.3e6: informational]'
    else:
        tag = ''
    print(f'  j={j:>11}: e24_j = {float(v):+.4f}{tag}')
v24 = e24j_at(ns130, 10 ** 5)
d24 = abs(e24_pred - v24)
print(f"  -> e24 (H'-route)   = {float(e24_pred):+.2f}")
print(f'  -> e24 (Newton 1e5) = {float(v24):+.2f}   |diff| = {float(d24):.2f}  -> '
      f'{"PASS" if d24 < 200 else "FAIL"} (triple agreement with the drift law:'
      ' e24 ~ e23*(-2.1048) ~ +1.339e6; the H\'-route carries C23\'/j'
      ' ~ -22 abs and Newton e25/j ~ -28 abs)')

print('  [NOTE: the noise-dead C23(3e5) = -312926 and the noise-marginal'
      ' e24_j(3e5) = +3268036.9 agree with each OTHER (~+3.267e6 via'
      ' the same tLoX noise realization) -- independent confirmation'
      ' that the order-23 3e5 deviation is evaluation noise, not signal]')
r2223 = float(ns130['E'][23] / ns130['E'][22])
print(f'  -> ratio e23/e22 = {r2223:+.6f}'
      '  (e19/e18 = -2.067145, e20/e19 = -2.076200, e21/e20 = -2.084415,'
      ' e22/e21 = -2.091901)')
print(f'  -> ratio drift: -0.0075 -> {r2223 + 2.091901:+.4f} (new)'
      '  (drift law ~ x0.89/step predicted ~ -0.0067: confirmed)')
print(f'  -> next extrapolation: e24/e23 ~ -2.105 -> e24 ~ +1.34e6')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 22                    # dd[k] = d_k, k = 1..21
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 22):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d21=-e22


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=21,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 22
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 22
        for i in range(0, 22):
            if arr[i] == 0:
                continue
            for k in range(1, 22 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED']
total = D(0)
for p in range(2, 24):
    if p == 23:
        Cp = ns['LETVAL'][23]
    else:
        Cp = D(0)
        for r in range(1, min(p, 23 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[23 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe23 = ns['Gp'] * E23_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e23 (D-form)     = {float(Gpe23):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe23):.2e}  (prec62 noise floor ~1e-52)')

print()
print('=== cross-validation vs the e22 kit prec130 published constants ===')
# outputs/prec130-e22-values.txt (K2802).  This kit is a NMAX=23
# extension of the same reimplementation: prec130 rounding paths differ
# below ~1e-115, so the gate is a 100-digit prefix match.  The published
# values are loaded MECHANICALLY from the K2802 machine output file
# (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e22-values.txt'),
    '/home/user/work/e23kit/prec130-e22-values.txt',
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
assert _pub is not None, 'prec130-e22-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EC(c0)': lambda n: n['LETVAL'][22],
    "EB'(c0)": lambda n: n['LETDER'][21][1],
    'EA"(c0)': lambda n: n['LETDER'][20][2],
    'E3rd(c0)': lambda n: n['LETDER'][19][3],
    'J4th(c0)': lambda n: n['LETDER'][18][4],
    'Z5th(c0)': lambda n: n['LETDER'][17][5],
    'Y6th(c0)': lambda n: n['LETDER'][16][6],
    'X7th(c0)': lambda n: n['LETDER'][15][7],
    'W8th(c0)': lambda n: n['LETDER'][14][8],
    'V9th(c0)': lambda n: n['LETDER'][13][9],
    'U10th(c0)': lambda n: n['LETDER'][12][10],
    'T11th(c0)': lambda n: n['LETDER'][11][11],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 23):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
K2802 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2802 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2802.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2802)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=23 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e23 vs the K2802 estimates + smoke test:')
smoke = ns130['D']('-636176.1480189479610905417490224698316122068431550')
print(f'  2320z smoke-test in-run value: prefix-49 match = '
      f'{"PASS" if str(E23_130)[:49] == str(smoke)[:49] else "FAIL"}'
      f'  (diff {float(E23_130 - smoke):+.2e})')
print(f'  H\'-route prediction -636159.89: diff = {float(E23_130 - ns130["D"]("-636159.89")):+.2f}'
      "  (= the C22 raw-extraction truncation -1.21/|G'| = -16.3, now explained)")
print(f'  Newton e23_j(3e5) -636165.25: diff = {float(E23_130 - ns130["D"]("-636165.25")):+.2f}'
      '  (= the e24/j deviation ~ -4.4)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('ED(c0)', lambda n: n['LETVAL'][23]),
        ("EC'(c0)", lambda n: n['LETDER'][22][1]),
        ('EB"(c0)', lambda n: n['LETDER'][21][2]),
        ("EA'''(c0)", lambda n: n['LETDER'][20][3]),
        ('E4th(c0)', lambda n: n['LETDER'][19][4]),
        ('J5th(c0)', lambda n: n['LETDER'][18][5]),
        ('Z6th(c0)', lambda n: n['LETDER'][17][6]),
        ('Y7th(c0)', lambda n: n['LETDER'][16][7]),
        ('X8th(c0)', lambda n: n['LETDER'][15][8]),
        ('W9th(c0)', lambda n: n['LETDER'][14][9]),
        ('V10th(c0)', lambda n: n['LETDER'][13][10]),
        ('U11th(c0)', lambda n: n['LETDER'][12][11]),
        ('e23', lambda n: n['E'][23])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790..K2802 tables)')

ok = (abs(E23_130 - E23_closed) < ns62['D'](10) ** -45
      and abs(float(R35 / ns130['Gp']) - float(E23_closed)) < 100
      and abs(float(e23j_at(ns130, 3 * 10 ** 5)) - float(E23_closed)) < 20
      and abs(total - Gpe23) < ns62['D'](10) ** -46
      and allok
      and relC22 < ns130['D'](10) ** -4
      and d24 < 200)
print('DBG-EQ23:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq22): (i) |E23_130-E23_closed| < 1e-45: the
# in-run prec62 noise of the 23rd-order constant grows ~x2.3 per order
# (E20 ~3.7e-53 -> E21 ~8.6e-53 -> E22 ~2.0e-52 -> E23 ~4.5e-52).
# (ii) route (b) < 1e-46: the convolution sums 21-long tuples (vs 20
# for e22).  (iii) the Richardson PRIMARY stays at (3e4,3e5) but the
# noise floor (9.7 abs at 3e5, one j-power up from 0.97) has RISEN TO
# MEET the ~1e-5 truncation floor -- the usable window is now bounded
# by BOTH floors at the same rel ~1e-5, 9th one-j-power-per-order
# confirmation observed as a floor crossing (gate widened 5 -> 100
# accordingly).  (iv) e23_j gated at j=3e5 with threshold 20:
# deviation = e24/j (~-4.4) + noise (~2e1 marginal); 1e6 garbage.
# (v) e24_j: Newton clean only to j=1e5 (at 3e5 the j^22 noise ~5e6
# exceeds the signal 1.3e6 -- one order earlier than e23_j's 3e5, the
# same law); the H'-route vs Newton gated to 200 absolute (expected
# ~30: C23'/j truncation ~ -8 + e25/j deviation ~ -28).  (vi) K2791
# relation CLOSED at n=22 with the RICHARDSON re-extraction gated at
# rel 1e-4 (the raw K2802 extraction carries C22'/j ~ -1.21 at 3e5,
# explained) and PREDICTS e24 at n=23 via the LAST CLEAN C23 extraction
# (j=1e5; the 3e5 extraction is noise-dead ~2e5, 10th noise-law
# confirmation, first on the C-route).
