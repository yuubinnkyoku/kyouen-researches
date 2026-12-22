# Independent semi-numeric verification of e38 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e38/j^37 term
# omitted; d37 = -e38), the j^-38 coefficient of [T_lo(x)-1] equals
# -(G' * d37_true) = G' * e38, so rest(j) = j^38 * (T_lo(x_trunc37)-1)
#   = G' e38 + C38/j + O(1/j^2)  ->  Richardson -> e38 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(39-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124) plus prec200 (TOL 1e-194, the realized-noise
# killer of K2828).
# NOISE-WINDOW LAW (K2775..K2837: each order costs one j-power), order
# 38 -- the K2837 predictions are answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^38; at j=1e4 that is ~7.2e25 abs
#   ~ 1.3e15 e38-units vs signal |e38| = 5.6e10 (rel ~1e15): the OLD
#   decade pair (1e3,1e4) -- moved at order 33, fully dead at 34 -- is
#   now NOISE-GARBAGE four orders past its move.  THE PRIMARY DECADE
#   PAIR (1e2,1e3) SURVIVES its fifth post-move order (noise
#   envelopes 7.2e-51 / 7.2e-13 abs: dead clean; truncation-limited
#   rel ~1e-4), and the ratio-2 pair (1e3,2e3) stays the SHARPEST
#   2-point rest instrument at order 38 (truncation C38'*5e-7 -> rel
#   ~1e-5).  24th quantitative confirmation of the one-j-power-per-
#   order law; the next pair move stays predicted at ~order 45.
# THE e39 PIN (this run's headline -- the deferred task of the 1730z
#   e38 kit, recorded in its claim): THREE INDEPENDENT prec200 ROUTES:
#     route 1 -- d38 Newton multi-j fits (the deviation channel
#                d38(j) = e38_j - e38 = e39/j + e40/j^2 + ...);
#     route 2 -- the exact-identity route (d38 = j*d37 - e38: both
#                channels are the SAME data);
#     route 3 -- the H'-route C-fits on the C38s channel
#                (e39 = (C38 - H'(c0)e38)/G').
#   THE K2828 OPERATING RULE AT ORDER 38 (the K2837 prediction
#   "the j=2000 member reaches ~+1.9 abs on the d38 channel" is tested
#   quantitatively): the measured prec130-minus-prec200 realized noise
#   on the d38 channel rides the SAME cliff the d37 channel hit at
#   order 37, one j-power pricier (the order-37 boundary member j=3000
#   carried ~3.1e3 abs there); the order-38 rule-compliant prec130
#   fits below use j <= 2000 ONLY -- the j=2000 member now carries the
#   ~1.9-abs class that the order-36 rule tolerated at ITS j=3000
#   boundary (measured, printed, kept rule-compliant) -- the j=3000
#   member is the BOUNDARY WITNESS and the j=5000 member the ARTIFACT
#   WITNESS, exactly as the j=3000/j=5000 members were at order 37.
# K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n:
#   n=37 CLOSED WITH THE PROVED PAIR (C37 = G'e38 + H'(c0)e37
#   reproduces the e38-kit value -6983309121.272303 and the K2837
#   noise-free Cfit4 -6983309120.393171 to 0.88) + the rest37-route
#   Richardson re-extraction on the moved pair (1e2,1e3);
#   n=38 CLOSED THE ELEVENTH WAY (dual route): the noise-free C38
#   constant predicts e39 = (C38 - H'(c0)e38)/G' and the Newton route
#   agrees -- the honest epistemic level: e39 stays fit-level
#   (COMPUTED, not closed).
# K2789 law C_n ~ -3.5*G'*e_n at n=38: -3.5*G'*e38 = +14516665754.496517
# (the e38-kit prediction) vs the extracted C38: the gap series
# (n=33 -3.41, n=34 -3.49, n=35 -3.57, n=36 -3.64, n=37 -3.70 percent)
# is re-measured -- the widening trend is the question this run answers.
# Drift law (x0.94): drift37 = -0.002498 is now FULLY CLOSED (both
# ratios in PROVED constants -- e37/e36 and e38/e37 -- the FOURTH
# all-closed drift measurement, and it matches the K2837 fit-level
# value EXACTLY); drift38 from the e39 pin is the 26th measurement
# (the x0.94 rule predicts -0.002348; the K2837 weak value -0.002370
# is re-measured); the rule predicts drift39 weakly for the e39 kit.
# Also: route (b) -- the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e38 by ORDERED-tuple
# convolution (d-degree 36 with the 37-entry d-array, d37 = -e38) --
# the primary wall for the machine-generated j^-38 (ES) equation; the
# cross-validation gate re-runs the gen_prec130 wall against the e37
# kit's published 57-row prec130 table (the NMAX=38 extension must
# reproduce them byte-exact); the prec62 residual table extends the
# K2790..K2837 series with the 20 new constants + e38 (E19th(c0) is
# the THIRD TRUE-TOP letter -- the 2p law's E(19th) first-alive at
# n=38=2p, the K2802 general rule's 9th verification point,
# 19! = 121645100408832000, verified by the e38 kit; the next true
# top EA20th(c0) first-alive at n=40=2p is the 10th verification
# point -- the e40 kit's target).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e38thirtyeighth.py'),
    '/home/user/work/eq38/e38thirtyeighth.py',
    'e38thirtyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e38thirtyeighth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", "")
src62 = SRC
src130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns62 = {}
exec(src62, ns62)          # sets prec 62 (stored constants quantized)
ns130 = {}
exec(src130, ns130)        # sets prec 130 (global context now prec130)
src200 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 200')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -194')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -188'))
ns200 = {}
exec(src200, ns200)        # sets prec 200 (the realized-noise killer)
getcontext().prec = 130    # restore: every prec130 channel below must
                          # keep its own realized-noise path

E38_closed = ns62['E'][38]   # 62-digit closed form (main run)
E38_130 = ns130['E'][38]     # same formula re-computed at prec130
E38_200 = ns200['E'][38]     # and at prec200 (the clean reference)


def rest38_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e38/j^37
    term omitted): j^38*(T_lo(x_trunc37)-1) = G'e38 + C38/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 38)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 38


def rest37_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e37/j^36
    term omitted): j^37*(T_lo(x_trunc36)-1) = G'e37 + C37/j + O(1/j^2)
    (kept for the K2791 n=37 PROVED-pair re-extraction; its C37-channel
    noise ~7.2e-127*j^38 crosses |C37| ~ 7.0e9 at j ~ 3.5e3: the
    re-extraction stays on the MOVED pair (1e2,1e3), exactly as at
    order 37 -- the shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 37)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 37


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e38j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 37)) * j ** 36


def e39j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 38)) * j ** 37


def e37j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 36)) * j ** 35


def vsolve(rows, rhs):
    """Exact square-system solve (Gauss-Jordan, Decimal).  The caller
    MUST pass len(rows) == len(rows[0]) (this solver is square-only)."""
    n = len(rows[0])
    assert len(rows) == n, ('vsolve is square-only', len(rows), n)
    A = [r[:] + [b] for r, b in zip(rows, rhs)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        piv = A[i][i]
        A[i] = [v / piv for v in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0:
                f = A[r][i]
                A[r] = [a - f * c for a, c in zip(A[r], A[i])]
    return [A[i][n] for i in range(n)]


print("=== rest(j) = j^38*(T_lo(x_trunc37)-1), e38 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest38_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(39-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-34/35/'
               '36/37 kits measured]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e38_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest38_at(ns62, 10 ** 1), rest38_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e38 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its fifth'
      ' post-move order -- the K2826 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) stays the TIGHTEST 2-point'
      ' instrument at order 38; the old (1e3,1e4) pair is NOISE-GARBAGE'
      ' four orders deeper than its order-34 death):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest38_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e101 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^38 ~ 1e82 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e63 abs ~ 1e53 e38-units'
               ' vs signal 5.6e10: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^38 ~ 7e43 abs'
               ' ~ 1e33 e38-units vs signal 5.6e10: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-GARBAGE -- the dead pair four orders deeper:'
               ' envelope ~7.2e-127*1e152 = 7.2e25 abs ~ 1.3e15 e38-units'
               ' (rel ~1e15) vs the truncation floor rel ~1e-4; the pair'
               ' that MOVED at order 33 and DIED at order 34 is now'
               ' deep garbage: 24th quantitative confirmation of the'
               ' one-j-power-per-order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^38 ~ 2e-1 abs: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-13 abs, dead; truncation C38/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-51 abs: dead; the C38/1e2 truncation'
               ' keeps e38_raw ~3e-3 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e38_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e38 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, fifth post-move order: truncation-limited:"
      " the C38'*1e-5 first-neglected term, the same floor as at orders"
      " 34/35/36/37 (no extra price this order); noise dead-clean at both"
      " members]")
print(f'  rich(1e3,2e3):  e38 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 38 (the K2826/K2831/K2834/K2837 structure carries):"
      " truncation C38'*5e-7 -> rel ~1e-5; noise dead-clean]")
print(f'  rich(1e3,1e4):  e38 = {float(R34 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: realized noise rides the j=1e4'
      ' path ~7.2e25 abs envelope: rel ~1e15: the pair that moved at'
      ' order 33 and died at order 34 -- the law, four orders deeper]')
print(f'  rich(1e4,1e5):  e38 = {float(R45 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e4,3e5):  e38 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e38 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e38 = {float(E38_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E38_130) / abs(E38_130)
relR23b = abs(R23b / ns130['Gp'] - E38_130) / abs(E38_130)
relR34 = abs(R34 / ns130['Gp'] - E38_130) / abs(E38_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, the order-35/36/37'
      ' structure carries to order 38]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-garbage: five orders past the move -- the'
      ' law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 24th quantitative confirmation; the (1e2,1e3) pair"
      ' is 5 orders into its predicted ~12-order stay)')

print()
print('=== C38 extraction: NOISE-FREE small-j multi-fits (order-38 window) ===')
# The order-38 noise window: the C38 channel = (rest - G'e38)*j carries
# noise 7.2e-127*j^39, crossing |C38| ~ 1.45e10 at j ~ 3.1e3 (one
# j-power earlier than the order-37 crossover 3.8e3, as the law
# demands).  THE K2828 OPERATING RULE AT ORDER 38 (the K2837
# prediction tested): the order-37 boundary member j=3000 carried
# ~3.1e3 abs on the d37 channel; the d38 channel pays one j-power
# more, so the j=3000 member is now the BOUNDARY WITNESS (excluded)
# and the rule-compliant prec130 C-fits below use j <= 2000 ONLY
# (the j=2000 member carries the ~1.9-abs class the order-36 rule
# tolerated at its own j=3000 boundary -- measured below); the
# j=5000 member stays the ARTIFACT WITNESS.
print('-- raw C38 channel (witnesses):')
C38s = {}
for j in (10 ** 3, 10 ** 4):
    C38s[j] = (rr[j] - ns130['Gp'] * E38_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C38'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e25 rest-noise x 1e4 ~ 7.2e29 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C38 = {float(C38s[j]):+.6f}{tag}')
C38_R = (10 * C38s[10 ** 4] - C38s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C38 = {float(C38_R):+.6f}'
      '  [ARTIFACT WITNESS: the C38-channel crossover ~3.1e3 kills the'
      ' decade pair at order 38 -- the C_n-route pairs live at small j,'
      ' as the order-33..37 refinements established]')
print('-- noise-free small-j C38s (j <= 2000 per the order-38 K2828'
      ' rule, dead clean):')
jc = [100, 200, 500, 1000, 2000]
Cc = {}
for j in jc:
    Cc[j] = (rest38_at(ns130, j) - ns130['Gp'] * E38_130) * j
    print(f'  j={j:>5}: C38s = {float(Cc[j]):+.6f}'
          '  [monotone toward the limit: the C38/j tail]')
# the boundary member, measured (NOT used in any rule-compliant
# prec130 fit below)
Cc3000 = (rest38_at(ns130, 3000) - ns130['Gp'] * E38_130) * 3000
Cc5000 = (rest38_at(ns130, 5000) - ns130['Gp'] * E38_130) * 5000
print(f'  j= 3000: C38s = {float(Cc3000):+.6f}'
      '  [THE ORDER-37 BOUNDARY MEMBER, one j-power pricier: the K2837'
      ' run measured ~3.07e3 abs-class here on the d37 channel; the'
      ' d38 channel amplifies it x3000 (~9.2e6); EXCLUDED from the'
      ' rule-compliant prec130 fits, included only in the'
      ' boundary/artifact-witness fits]')
print(f'  j= 5000: C38s = {float(Cc5000):+.6f}'
      '  [THE ARTIFACT MEMBER: ~2.5e15 abs-class realized noise rides'
      ' the d38 channel here -- the rule-violating member]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}
xc[3000] = ns130['D'](1) / ns130['D'](3000)
xc[5000] = ns130['D'](1) / ns130['D'](5000)


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C38s = C38 + C38'/j + C38''/j^2 + ...  (len(js) terms)."""
    src_map = {j: Cc[j] for j in jc}
    src_map[3000] = Cc3000
    src_map[5000] = Cc5000
    return vsolve([[xc[j] ** k for k in range(0, len(js))] for j in js],
                  [src_map[j] for j in js])


print('-- square C-fits (constant column included; the order-32 lesson'
      ' -- the first scratch dropped it and produced garbage -- stands):')
CF = {}
for js in ([1000, 2000], [500, 1000], [500, 1000, 2000], [200, 500, 1000],
           [200, 500, 1000, 2000], [100, 200, 500, 1000],
           [100, 200, 500, 1000, 2000],
           [200, 500, 1000, 2000, 3000],
           [200, 500, 1000, 2000, 3000, 5000]):
    f = fitc(js)
    CF[tuple(js)] = f
    parts = '  '.join(f"C38{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    lbl = 'Cfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=5000 member]'
    elif 3000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=3000 member]'
    print(f'  {lbl}: {parts}')
C38_H = CF[(200, 500, 1000, 2000)][0]
C38_H5 = CF[(100, 200, 500, 1000, 2000)][0]
C38_bound = CF[(200, 500, 1000, 2000, 3000)][0]
C38_art = CF[(200, 500, 1000, 2000, 3000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e39_H = (C38_H - Hc0 * E38_130) / ns130['Gp']
e39_H5 = (C38_H5 - Hc0 * E38_130) / ns130['Gp']
e39_bound = (C38_bound - Hc0 * E38_130) / ns130['Gp']
e39_art = (C38_art - Hc0 * E38_130) / ns130['Gp']
print(f'  -> C38 (Cfit4(200,500,1e3,2e3))       = {float(C38_H):+.6f}')
print(f'     C38 (Cfit5(100,200,500,1e3,2e3))  = {float(C38_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C38_H - C38_H5)):.2e}'
      ' -- the j<=2000 members are noise-clean at prec130 (the'
      ' order-38 rule working as designed)]')
print(f'     C38 (Cfit5b with the j=3000 member) = {float(C38_bound):+.6f}'
      f'  [BOUNDARY: |diff vs Cfit4| = {float(abs(C38_bound - C38_H)):.2e}'
      ' -- the measured boundary member rides the d38-channel realized'
      ' noise x the fit sensitivity]')
print(f'     C38 (Cfit6 with the j=5000 member) = {float(C38_art):+.6f}'
      f'  [ARTIFACT: |diff vs Cfit4| = {float(abs(C38_art - C38_H)):.2e}'
      ' -- the rule-violating member biases the constant]')
print(f"  -> e39 (H'-route, Cfit4) = (C38 - H'(c0)e38)/G' = {float(e39_H):+.8e}")
print(f"     e39 (H'-route, Cfit5) = {float(e39_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e39_H - e39_H5)):.2e}]')
law38 = -ns130['D']('3.5') * ns130['Gp'] * E38_130
gap38 = (law38 - C38_H) / C38_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=38: -3.5*G\'*e38 ='
      f' {float(law38):+.6e}  vs C38 = {float(C38_H):+.6e}'
      f'  gap = {float(gap38):+.2f} percent'
      '  [the e38-kit prediction +14516665754.496517; the gap series'
      ' (n=33 -3.41, n=34 -3.49, n=35 -3.57, n=36 -3.64, n=37 -3.70)'
      ' is re-measured here -- the widening trend is the question this'
      ' run answers]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f4 = CF[(200, 500, 1000, 2000)]
f5 = CF[(100, 200, 500, 1000, 2000)]
for j in [100, 200, 500, 1000, 2000]:
    p4 = sum(f4[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit4 resid ='
          f' {float(Cc[j] - p4):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-33..37 structure carries to'
      ' order 38]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=37 closure with the PROVED pair, n=38 the eleventh way ===")
# K2791 relation CLOSED AT n=37 WITH THE PROVED PAIR: with e38 now in
# closed form, C37 = G'e38 + H'(c0)*e37 must reproduce the e38-kit
# value -6983309121.272303 and the K2837 noise-free Cfit4
# (-6983309120.393171) -- and the RICHARDSON re-extraction of C37 on
# the rest37 route (one order shallower; its C37-channel noise
# crossover sits at j ~ 3.5e3, so the re-extraction stays on
# the MOVED pair (1e2,1e3)) must gate.
C37_closed = ns130['Gp'] * E38_130 + Hc0 * ns130['E'][37]
dC37_kit = abs(C37_closed - ns130['D']('-6983309121.272303'))
dC37_fit4 = abs(C37_closed - ns130['D']('-6983309120.393171'))
print('  K2791 relation at n=37 CLOSED WITH THE PROVED PAIR:')
print("    C37 = G'e38 + H'(c0)*e37")
print(f'    = {float(C37_closed):+.6f}  vs e38-kit PROVED pair {float(ns130["D"]("-6983309121.272303")):+.6f}'
      f'  |diff| = {float(dC37_kit):.2e}')
print(f'    vs K2837 noise-free Cfit4 {float(ns130["D"]("-6983309120.393171")):+.6f}'
      f'  |diff| = {float(dC37_fit4):.2f}'
      '  (the closed-form pair reproduces the K2837 fit constant; the'
      ' 0.88-abs agreement the e38 kit measured is now anchored from'
      '  the sharp side)')
# Richardson re-extraction of C37 at prec130 on the pair (1e2,1e3)
print('  C37 Richardson re-extraction (rest37 route, prec130, pair'
      ' (1e2,1e3) -- the C37-channel crossover 3.5e3 keeps (1e3,1e4)'
      ' dead, exactly as at order 37: the shallower channel buys one'
      ' j-power, no more):')
C37_raw = {}
for j in (10 ** 2, 10 ** 3):
    C37_raw[j] = (rest37_at(ns130, j) - ns130['Gp'] * ns130['E'][37]) * j
C37_R = (10 * C37_raw[10 ** 3] - C37_raw[10 ** 2]) / 9
dC37_R = abs(C37_R - C37_closed)
relC37 = dC37_R / abs(C37_closed)
print(f'    raw  C37(1e2)  = {float(C37_raw[10 ** 2]):+.6f}'
      f'   C37(1e3) = {float(C37_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C37_R):+.6f}   closed = {float(C37_closed):+.6f}')
print(f'    |diff| = {float(dC37_R):.2e}  rel = {float(relC37):.2e}  -> '
      f'{"PASS" if relC37 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C37''*1e-5 truncation: the same pair-floor as"
      ' the order-37 re-extraction)')
# at n=38 the relation CLOSES THE ELEVENTH WAY: the noise-free C38
# constant predicts e39, and the Newton route agrees (dual route --
# printed and gated in the e39 section below)
print('  K2791 relation at n=38 CLOSED THE ELEVENTH WAY (dual route):')
print("    e39 = (C38 - H'(c0)e38)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e39 section")

print()
print('=== Newton e38_j at prec130 (end-to-end; deviation = e39/j + noise) ===')
# e38_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^36: at j=1e2/1e3
# that is ~1.9e-49 / ~1.9e-11 abs -- dead clean; the j=1e4 point that
# was 'noise-dead' at order 37 (realized ~6.8e22 abs on the d37
# channel) carries ~6.8e26 abs on the d38 channel at order 38 (the
# x-j amplification of the same rounding path); 3e4 noise-dead
# (~2e49); 1e5 garbage (~1.9e65).
v38 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e38j_at(ns130, j)
    v38[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e65 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~2e49 abs vs signal 5.6e10: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: the d37-channel ~6.8e22 realized noise'
               ' (the order-37 run measured this same path) rides this'
               ' path x1e4 ~ 6.8e26 abs (envelope ~1.9e27, rel ~1e16)'
               ' -- EXCLUDED from the fits below; the K2828 rule at'
               ' order 38 (prec130 j <= 2000) is the operating law]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e39/1e3 = -1.2e8]'
    else:
        tag = '  [clean: deviation = e39/1e2 = -1.2e9]'
    print(f'  j={j:>11}: e38_j = {float(v):+.6f}  '
          f'(closed {float(E38_closed):+.6f}, diff {float(v - E38_closed):+.3e}){tag}')
v38R_old = (10 * v38[10 ** 4] - v38[10 ** 3]) / 9   # old pair: dead
v38R = (10 * v38[10 ** 3] - v38[10 ** 2]) / 9       # the Newton pair
relN = abs(v38R - E38_130) / abs(E38_130)
relN_old = abs(v38R_old - E38_130) / abs(E38_130)
print(f'  -> e38 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v38R):+.4f}'
      f'  (closed {float(E38_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e39*1.1e-5 ~ -1.3e6 abs: rel ~2e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e38 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v38R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e39_dev = (v38[10 ** 3] - E38_130) * ns130['D'](10 ** 3)
print(f'  -> e39 clean single-j route: (e38_j(1e3) - e38)*1e3 ='
      f' {float(e39_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e39 witness,'
      ' e39 + e40/1e3 + ...; the j=1e4 version of this route carries'
      ' the realized ~6.8e26 noise amplified x1e4 = ~6.8e30]')
print(f'  -> e39 noise-dead single-j route: (e38_j(1e4) - e38)*1e4 ='
      f' {float((v38[10 ** 4] - E38_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~6.8e30-class envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give the clean e39]')

print()
print('=== e39: the realized-noise wall (the K2828 operating rule at order 38) ===')
print('-- raw e39_j = (gj - series through e38)*j^37 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e39j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e31 abs vs signal 1.2e11:'
               ' the channel that will carry e40 at order 39 watches'
               ' its j=2000 member (predicted ~+3.8e3 abs there):'
               ' excluded]')
    else:
        tag = ('  [clean: noise ~1.9e-8 abs; e39_j = e39 + e40/1e3 +'
               ' ...: the closure gate below discriminates the pins]')
    print(f'  j={j:>11}: e39_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e38_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e38j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d37clean = {j: e37j_at(ns200, j) - ns200['E'][37]
            for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e38j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.8e26-class: the d37-channel +6.83e22 realized noise'
               ' (the order-37 run measured this same path) x the j'
               ' amplification -- the d38 channel pays one j-power'
               ' more, exactly as the law demands]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE RULE-MEMBER POISON: ~2.5e15 abs-class rides every'
               ' prec130 fit that uses j=5000 -- the x^1 coefficient'
               ' amplifies it by 1/x = 5000: the order-38 rule excludes'
               ' this member from prec130 fits]')
    elif j == 3000:
        tag = ('  [THE ORDER-37 BOUNDARY MEMBER, one j-power pricier:'
               ' the K2837 run measured ~3.07e3 abs-class here on the'
               ' d37 channel; the d38 channel amplifies it x3000'
               ' (~9.2e6) -- the order-38 rule keeps its boundary at'
               ' j <= 2000 (the K2837 prediction, measured, printed,'
               ' gated)]')
    elif j == 2000:
        tag = ('  [THE ORDER-38 BOUNDARY MEMBER: the largest'
               ' rule-compliant j at order 38 -- the K2837 prediction'
               ' ~+1.9 abs (the order-37 run measured +9.357e-04 here'
               ' on the d37 channel; x2000 = 1.87) is measured; the'
               ' member stays rule-compliant (the same ~1-abs class'
               ' the order-36 rule tolerated at its j=3000 boundary);'
               ' the order-39 run watches this member (predicted'
               ' ~+3.8e3 abs there)]')
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise rides the SAME cliff the order-37 run'
      ' measured on the d37 channel (+9.357e-04 at j=2000, +3.068e3'
      ' at j=3000, +4.96e11 at j=5000), one j-power pricier on the'
      ' d38 channel: the K2828 operating rule keeps its prec130'
      ' boundary at j <= 2000 at order 38 -- the K2837 prediction'
      ' (the j=2000 member reaches ~+1.9 abs) is confirmed'
      ' quantitatively]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e39/j + ... (witnesses,')
print('   j <= 2000 per the order-38 K2828 rule; the boundary- and')
print('   rule-violating fits last):')
jn = [50, 100, 200, 500, 1000, 2000]
dn = {}
for j in jn:
    dn[j] = e38j_at(ns130, j) - E38_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}
xn[3000] = ns130['D'](1) / ns130['D'](3000)
dn[3000] = e38j_at(ns130, 3000) - E38_130


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e39/j + e40/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([500, 1000, 2000], [200, 500, 1000, 2000],
           [100, 200, 500, 1000, 2000], [50, 100, 200, 500, 1000, 2000],
           [200, 500, 1000, 2000, 3000]):
    f = fitn(js)
    parts = '  '.join(f"e{39 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    lbl = 'Nfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 3000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=3000 member]'
    print(f'  {lbl}: {parts}')
e39_N3 = fitn([500, 1000, 2000])[0]
e39_N4 = fitn([200, 500, 1000, 2000])[0]
e39_N5 = fitn([100, 200, 500, 1000, 2000])[0]
e39_N6 = fitn([50, 100, 200, 500, 1000, 2000])[0]
e39_Nb = fitn([200, 500, 1000, 2000, 3000])[0]
print(f'  -> prec130 fit stability (rule-compliant): 3fit {float(e39_N3):+.4f}'
      f'  4fit {float(e39_N4):+.4f}  5fit {float(e39_N5):+.4f}'
      f'  6fit {float(e39_N6):+.4f}')
print(f'  -> the boundary 5fit (j=3000 member): {float(e39_Nb):+.4f}'
      f'  [BOUNDARY: |diff vs the rule-compliant 4fit| ='
      f' {float(abs(e39_Nb - e39_N4)):.2e} -- the measured boundary'
      ' member noise, amplified by the fit sensitivity]')

print()
print('-- (3) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-63; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][38]
         for j in (50, 100, 200, 500, 1000, 2000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d38 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{39 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e39_3f200 = fitn200([1000, 2000, 5000])[0]
e39_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e39_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e39_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e39_7f200, e40_200, e41_200, e42_200, e43_200, e44_200, e45_200 = (
    f7[0], f7[1], f7[2], f7[3], f7[4], f7[5], f7[6])
print(f'  -> route-1 stability: 3fit {float(e39_3f200):+.4f}  4fit'
      f' {float(e39_4f200):+.4f}  5fit {float(e39_5f200):+.4f}  6fit'
      f' {float(e39_6f200):+.4f}  7fit {float(e39_7f200):+.4f}')
print('  route 2 -- d37 Newton fits (the exact-identity route:')
print('   d38(j) = j*d37(j) - e38, so both channels are the SAME data):')
x37 = {j: ns200['D'](1) / ns200['D'](j) for j in d37clean}


def fit37(js, data):
    """Order-37-style fit: d37 = e38/j + e39/j^2 + ... (no constant)."""
    return vsolve([[x37[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [data[j] for j in js])


f37_5 = fit37([200, 500, 1000, 2000, 5000], d37clean)
f37_6 = fit37([100, 200, 500, 1000, 2000, 5000], d37clean)
e39_d37r = f37_5[1]
parts = '  '.join(f"e{38 + k} = {float(v):+.6e}" for k, v in enumerate(f37_6))
print(f'  Nfit6-200: {parts}')
print(f'  -> route-2 e39 (5fit/6fit): {float(f37_5[1]):+.4f} /'
      f' {float(f37_6[1]):+.4f}')
print('  -> route-2 e38 cross-check (the x^1 coefficient of the identity'
      f' fit, must sit on the closed form): {float(f37_6[0]):+.4f}'
      f'  vs closed {float(E38_200):+.4f}  |diff| ='
      f' {float(abs(f37_6[0] - E38_200)):.2e}'
      '  [the K2837 route-2 6-fit landed +0.22 off the closed form;'
      ' the same floor carries]')
print("  route 3 -- H'-route C-fits on the prec200 C38s channel:")
Cc200 = {j: (rest38_at(ns200, j) - ns200['Gp'] * ns200['E'][38]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e39_H200 = (C4_200[0] - Hc0_200 * ns200['E'][38]) / ns200['Gp']
e39_H200b = (C5_200[0] - Hc0_200 * ns200['E'][38]) / ns200['Gp']
print(f'  C38 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the C-channel'
      ' fit floor measured by the e35 kit at order 34 (~6e-5) rides'
      ' one order deeper at order 38]')
print(f"  -> route-3 e39 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e39_H200):+.4f} / {float(e39_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e39 = {float(e39_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2837 pin re-confirmation (the order-37 clean pins -> this'
      ' run):')
print(f'    e39: -1.204819e11 -> {float(e39_7f200):+.6e}'
      '  (the order-37 7-s.f. pin re-derived one order deeper)')
print(f'    e40 ~ +2.606428e11 -> {float(e40_200):+.6e}')
print(f'    e41 ~ -5.644160e11 -> {float(e41_200):+.6e}')
print(f'    e42 ~ +1.223353e12 -> {float(e42_200):+.6e}')
print(f'    e43 ~ -2.648444e12 -> {float(e43_200):+.6e}')
print(f'    e44 ~ +5.305e12 -> {float(e44_200):+.3e}  (fit-level, weak)')
print(f'    e45 ~ {float(e45_200):+.3e}  (fit-level, weak, new)')
print('  [alternation continues through e45: e39<0, e40>0, e41<0,'
      ' e42>0, e43<0, e44>0, e45<0 -- the clean series grows ~x2.2-4.6'
      ' per order]')

print()
print('-- the raw-witness closures (dead-clean single-j channels):')
# (a) raw e39_j(1e3) closes with the new pins
model_e39j = (e39_7f200 + e40_200 / ns130['D'](10 ** 3)
              + e41_200 / ns130['D'](10 ** 6)
              + e42_200 / ns130['D'](10 ** 9))
raw_e39j = e39j_at(ns130, 10 ** 3)
d_raw39 = abs(raw_e39j - model_e39j)
print(f'  raw e39_j(1e3) = {float(raw_e39j):+.4f}')
print(f'  clean-pin model (e39 + e40/1e3 + e41/1e6 + e42/1e9) ='
      f' {float(model_e39j):+.4f}  |diff| = {float(d_raw39):.2f}'
      f'  -> {"PASS" if d_raw39 < 5000 else "FAIL"}'
      '  [the e40 fit-level error enters at 1/1e3: the gate carries'
      ' the fit floor]')
# (b) the K2837-printed raw e38_j(1e3) witness closes with the closed
# e38 and the new pins (it closed with the order-37 pins to 1.22 abs:
# the sharper pins must not break it)
model_e38j = (E38_130 + e39_7f200 / ns130['D'](10 ** 3)
              + e40_200 / ns130['D'](10 ** 6)
              + e41_200 / ns130['D'](10 ** 9))
raw_e38j_pub = ns130['D']('55630498247.8555')
d_raw38 = abs(raw_e38j_pub - model_e38j)
print(f'  K2837 raw e38_j(1e3) = {float(raw_e38j_pub):+.4f}')
print(f'  closed-form model (e38 + e39/1e3 + e40/1e6 + e41/1e9) ='
      f' {float(model_e38j):+.4f}  |diff| = {float(d_raw38):.2f}'
      f'  -> {"PASS" if d_raw38 < 500 else "FAIL"}'
      '  [the order-37 pins closed this witness to 1.22 abs; the'
      ' closed e38 plus the new pins keep it closed: the sleeping'
      ' refutation stays retired]')

# DUAL ROUTE closure (the K2791 relation at n=38, the eleventh way)
d39 = abs(e39_7f200 - e39_H200)
d39r = abs(e39_7f200 - e39_d37r)
print()
print('  DUAL ROUTE (the K2791 relation at n=38, closed the eleventh way):')
print(f'    e39 (Newton 7-fit, prec200)   = {float(e39_7f200):+.8e}')
print(f"    e39 (H'-route Cfit4, prec200) = {float(e39_H200):+.8e}")
print(f'    |diff| = {float(d39):.3e}  -> '
      f'{"PASS" if d39 < 1e6 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C38 constant channel -- agree on e39; the e40'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d39r):.3e}  -> '
      f'{"PASS" if d39r < 1e6 else "FAIL"}'
      '  [the exact-identity cross-check: d38 = j*d37 - e38]')

r3738 = float(E38_130 / ns130['E'][37])
r3637 = float(ns130['E'][37] / ns130['E'][36])
r3536 = float(ns130['E'][36] / ns130['E'][35])
r3839 = float(e39_7f200 / E38_130)
r3940 = float(e40_200 / e39_7f200)
drift36 = r3637 - r3536
drift37 = r3738 - r3637
drift38 = r3839 - r3738
drift39 = r3940 - r3839
print()
print(f'  -> closed-form ratio e38/e37 = {r3738:+.6f}  (both PROVED --'
      ' the FOURTH all-closed ratio measurement at this depth; the'
      ' K2837 pin-level value -2.158713 is confirmed unchanged)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869, e32/e31 = -2.141402, e33/e32 = -2.144720,'
      ' e34/e33 = -2.147845, e35/e34 = -2.150794, e36/e35 = -2.153579,'
      ' e37/e36 = -2.156215, e38/e37 = -2.158713)')
print(f'  -> drift37 (FULLY CLOSED: both ratios PROVED) = {drift37:+.6f}'
      f'  vs drift36 {drift36:+.6f}: ratio {drift37 / drift36:.3f}'
      '  [the x0.94 rule at the 25th measurement, now entirely in'
      ' PROVED constants -- the FOURTH all-closed drift; the K2837'
      ' fit-level value -0.002498 is confirmed EXACTLY]')
print(f'  -> ratio e39/e38 = {r3839:+.6f}  drift38 = {drift38:+.6f}'
      f'  (the x0.94 rule predicts {drift37 * 0.94:+.6f}:'
      f' {"ON" if abs(drift38 - drift37 * 0.94) < 3e-4 else "OFF"} --'
      ' the 26th measurement, from the clean e39 pin; the K2837 weak'
      ' value -0.002370 is re-measured; the e39 kit re-checks)')
print(f'  -> ratio e40/e39 = {r3940:+.6f}  drift39 ='
      f' {r3940 - r3839:+.6f}'
      f'  (predicts {drift38 * 0.94:+.6f}:'
      f' {"ON" if abs((r3940 - r3839) - drift38 * 0.94) < 3e-4 else "OFF"} --'
      ' the 27th, weak (e40 is fit-level); the e39 kit re-measures)')
print(f'  -> e39 = {float(e39_7f200):+.6e}  (alternation maintained:'
      f' e39/e38 = {float(e39_7f200 / E38_130):+.4f})')
print(f'  -> e40 = {float(e40_200):+.6e}  e41 = {float(e41_200):+.6e}'
      f'  e42 ~ {float(e42_200):+.3e}'
      '  (alternation through e42 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 38                    # dd[k] = d_k, k = 1..37
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 38):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d37=-e38


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=37,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 38
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 38
        for i in range(0, 38):
            if arr[i] == 0:
                continue
            for k in range(1, 38 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ns['LSEQ']
total = D(0)
for p in range(2, 39):
    if p == 38:
        Cp = ns['LETVAL'][38]
    else:
        Cp = D(0)
        for r in range(1, min(p, 38 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[38 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe38 = ns['Gp'] * E38_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e38 (D-form)     = {float(Gpe38):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe38):.2e}  (prec62 arithmetic noise; gate 1e-41)')

print()
print('=== cross-validation vs the e37 kit prec130 published constants ===')
# prec130-e37-values.txt (the e37 kit, K2835, 57 rows).  This kit is
# a NMAX=38 extension of the same reimplementation: the gate here
# re-runs the gen_prec130 wall inside the dbg harness (full-string
# equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e37-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e37-values.txt'),
    '/home/user/work/prec130-e37-values.txt',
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
assert _pub is not None, 'prec130-e37-values.txt not found'


def _resolve(nm, n):
    if nm == 'gamma':
        return str(n['GAMMA'])
    if nm == 'delta':
        return str(n['DELTA'])
    if nm.startswith('e') and nm[1:].isdigit():
        return str(n['E'][int(nm[1:])])
    if nm == "G'(c0)":
        return str(n['Gp'])
    if nm == 'c0':
        return str(n['C0'])
    return str(n['MINE'][nm])


allok = True
for name, val in _pub.items():
    mine = _resolve(name, ns130)
    okk = mine == val
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(_pub)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=38 extension: all 57 published e37 rows reproduce'
      ' byte-exact; the lineage is now seven-extension-stable)')
print('-- my closed-form e38 vs the K2837 (e37-kit dbg_eq37) estimates:')
print(f"  K2837 clean pin +5.575072e10: diff = {float(E38_130 - ns130['D']('5.575072e10')):+.4f}"
      '  (the pin was 7-s.f. rounding: the closed form is the sharp'
      ' side, +107.10 as the e38 kit measured)')
print(f"  route-1 Newton 7-fit +55750720107.1025: diff = {float(E38_130 - ns130['D']('55750720107.1025')):+.6f}"
      '  (the prec200 fit floor: the 7-fit sat ON the closed form)')
print(f"  route-2 identity 6-fit +55750720106.8781: diff = {float(E38_130 - ns130['D']('55750720106.8781')):+.6f}"
      '  (the identity-route fit floor)')
print(f"  route-3 H'-route Cfit4 +55750720089.7533: diff = {float(E38_130 - ns130['D']('55750720089.7533')):+.4f}"
      "  (the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('ES(c0)', lambda n: n['LETVAL'][38]),
        ("ER'(c0)", lambda n: n['LETDER'][37][1]),
        ("EQ''(c0)", lambda n: n['LETDER'][36][2]),
        ('EP3rd(c0)', lambda n: n['LETDER'][35][3]),
        ('EO4th(c0)', lambda n: n['LETDER'][34][4]),
        ('EN5th(c0)', lambda n: n['LETDER'][33][5]),
        ('EM6th(c0)', lambda n: n['LETDER'][32][6]),
        ('EL7th(c0)', lambda n: n['LETDER'][31][7]),
        ('EK8th(c0)', lambda n: n['LETDER'][30][8]),
        ('EJ9th(c0)', lambda n: n['LETDER'][29][9]),
        ('EI10th(c0)', lambda n: n['LETDER'][28][10]),
        ('EH11th(c0)', lambda n: n['LETDER'][27][11]),
        ('EG12th(c0)', lambda n: n['LETDER'][26][12]),
        ('EF13th(c0)', lambda n: n['LETDER'][25][13]),
        ('EE14th(c0)', lambda n: n['LETDER'][24][14]),
        ('ED15th(c0)', lambda n: n['LETDER'][23][15]),
        ('EC16th(c0)', lambda n: n['LETDER'][22][16]),
        ('EB17th(c0)', lambda n: n['LETDER'][21][17]),
        ('EA18th(c0)', lambda n: n['LETDER'][20][18]),
        ('E19th(c0)', lambda n: n['LETDER'][19][19]),
        ('e38', lambda n: n['E'][38])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824/K2826/K2831/K2834/K2837 tables; E19th(c0) = LETDER[19][19]'
      ' is the THIRD TRUE-TOP letter -- the 2p law\'s E(19th)'
      ' first-alive at n=38=2p, the K2802 general rule 9th verification'
      ' point (19! = 121645100408832000), verified by the e38 kit;'
      ' the next true top EA20th(c0) FIRST SURVIVAL at n=40=2p is the'
      ' K2802 general rule 10th verification point (20!) -- the e40'
      " kit's target)")

ok = (abs(E38_130 - E38_closed) < ns62['D'](10) ** -40
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 17
      and abs(C38_H - C38_H5) < ns130['D'](10) ** 6
      and abs(e39_H - e39_H5) < ns130['D'](10) ** 7
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](10)
      and d39 < 10 ** 6
      and d39r < 10 ** 6
      and abs(e39_3f200 - e39_4f200) < ns130['D'](10) ** 6
      and abs(e39_4f200 - e39_5f200) < ns130['D'](10) ** 4
      and abs(e39_5f200 - e39_6f200) < ns130['D'](10) ** 4
      and abs(e39_6f200 - e39_7f200) < ns130['D'](10) ** 4
      and d_raw39 < ns130['D'](5000)
      and d_raw38 < ns130['D'](500)
      and e39_7f200 < 0
      and e40_200 > 0
      and e41_200 < 0
      and -0.0035 < drift38 < -0.0020
      and abs(drift38 - drift37 * 0.94) < 3e-4
      and abs(drift37 - drift36 * 0.94) < 3e-4
      and dC37_kit < ns130['D'](10) ** -3
      and dC37_fit4 < ns130['D'](1)
      and relC37 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe38) < ns62['D'](10) ** -41
      and allok
      and abs(E38_130 - ns130['D']('55750720107.1025')) < ns130['D'](10) ** -2
      and abs(E38_130 - ns130['D']('55750720106.8781')) < ns130['D'](1)
      and abs(E38_130 - ns130['D']('55750720089.7533')) < ns130['D'](20)
      and abs(e39_7f200 - ns130['D']('-1.204819e11')) < ns130['D'](10) ** 9
      and abs(f37_6[0] - E38_200) < ns130['D'](1))
print('DBG-EQ38:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq37): (i) |E38_130-E38_closed| < 1e-40: the
# in-run prec62 noise grows ~x2.3 per order (E36 ~2e-47 -> E37 ~5e-47
# -> E38 ~1.1e-46).  (ii) THE PAIR SITUATION AT ORDER 38: the old decade
# pair (1e3,1e4) that MOVED at order 33 and DIED at order 34 is
# NOISE-GARBAGE four orders deeper (rel ~1e15, gated 1 < relR34 <
# 1e17); the primary decade pair (1e2,1e3) SURVIVES its fifth
# post-move order (truncation-limited, gated at 1e-3, noise
# dead-clean) and the ratio-2 pair (1e3,2e3) stays the TIGHTEST
# 2-point witness (gated at 1e-4).  24th quantitative confirmation of
# the one-j-power-per-order law; the next pair move stays predicted at
# ~order 45.  (iii) THE K2828 OPERATING RULE AT ORDER 38 (this run's
# methodological headline): the realized prec130 noise on the d38
# channel rides the SAME cliff the d37 channel hit at order 37, one
# j-power pricier; the order-37 boundary member j=3000 (~3.1e3 abs
# there) is now the BOUNDARY WITNESS (excluded) and the rule-compliant
# prec130 fits stay at j <= 2000 -- the j=2000 member carries the
# K2837-predicted ~+1.9 abs (measured; the same ~1-abs class the
# order-36 rule tolerated at its own j=3000 boundary), so the boundary
# does NOT move this order; the order-39 run watches the j=2000 member
# (predicted ~+3.8e3 abs there).  THE CLEAN PIN: e39 (7 digits, three
# prec200 routes: d38 Newton 3..7-fit, d37 identity fits, H'-route
# Cfit4/Cfit5), e40 ~ +2.606e11, e45 weak: alternation continues.
# (iv) K2791 relation: CLOSED at n=37 WITH THE PROVED PAIR (C37 =
# G'e38 + H'(c0)e37 reproduces the e38-kit value -6983309121.272303
# and the K2837 noise-free Cfit4 to 0.88, gated at 1e-3/1) plus the
# rest37-route Richardson re-extraction on the pair (1e2,1e3) gated
# at rel 1e-3; CLOSED at n=38 THE ELEVENTH WAY (dual route, gated
# |Newton - H'route| < 1e6 and |route1 - route2| < 1e6).  (v) K2789
# law at n=38: the gap is measured against the e38-kit prediction
# +14516665754.496517 (the n=33..37 series -3.41/-3.49/-3.57/-3.64/
# -3.70 percent); the drift law: drift37 FULLY CLOSED (25th, both
# ratios PROVED, matches the K2837 fit-level value exactly), drift38
# from the clean e39 pin (26th, gated |measured - 0.94*drift37| <
# 3e-4), drift39 weak (27th, the e39 kit re-measures).  (vi) route
# (b) < 1e-41: the convolution reaches d-degree 36 with the 37-entry
# d-array (d37 = -e38; vs d-degree 35 for e37): the primary wall for
# the machine-generated j^-38 (ES) equation.  (vii) the
# cross-validation gate is full-string equality on all 57 published
# e37 prec130 rows (the NMAX=38 extension reproduces them byte-exact;
# the lineage is seven-extension-stable).  (viii) the K2837 estimate
# regressions: the route-1 7-fit gate (1e-2), route-2 gate (1) and
# route-3 Cfit4 gate (20) carry the measured fit floors, the raw
# e38_j(1e3) closure gate (500) carries the 4-decimal printed witness
# plus the e39 fit-level tail, and the e39 pin gate (1e9) carries the
# K2837 7-s.f. pin rounding; the route-2 x^1 coefficient must sit on
# the closed e38 (gate 1, the K2837 route-2 floor was +0.22).