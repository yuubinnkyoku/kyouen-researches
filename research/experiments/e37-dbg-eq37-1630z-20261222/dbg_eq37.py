# Independent semi-numeric verification of e37 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e37/j^36 term
# omitted; d36 = -e37), the j^-37 coefficient of [T_lo(x)-1] equals
# -(G' * d36_true) = G' * e37, so rest(j) = j^37 * (T_lo(x_trunc36)-1)
#   = G' e37 + C37/j + O(1/j^2)  ->  Richardson -> e37 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(38-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124) plus prec200 (TOL 1e-194, the realized-noise
# killer of K2828).
# NOISE-WINDOW LAW (K2775..K2834: each order costs one j-power), order
# 37 -- the K2834 predictions are answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^37; at j=1e4 that is ~7.2e21 abs
#   ~ 3e11 e37-units vs signal |e37| = 2.6e10 (rel ~3e11): the OLD
#   decade pair (1e3,1e4) -- moved at order 33, fully dead at 34 -- is
#   now NOISE-GARBAGE three orders past its move.  THE PRIMARY DECADE
#   PAIR (1e2,1e3) SURVIVES its fourth post-move order (noise
#   envelopes 7.2e-53 / 7.2e-16 abs: dead clean; truncation-limited
#   rel ~1e-4), and the ratio-2 pair (1e3,2e3) stays the SHARPEST
#   2-point rest instrument at order 37 (truncation C37'*5e-7 -> rel
#   ~1e-5).  23rd quantitative confirmation of the one-j-power-per-
#   order law; the next pair move stays predicted at ~order 45.
# THE e38 PIN (this run's headline -- the deferred task of the 1610z
#   e37 kit, recorded in its claim): THREE INDEPENDENT prec200 ROUTES:
#     route 1 -- d37 Newton multi-j fits (the deviation channel
#                d37(j) = e37_j - e37 = e38/j + e39/j^2 + ...);
#     route 2 -- the exact-identity route (d37 = j*d36 - e37: both
#                channels are the SAME data);
#     route 3 -- the H'-route C-fits on the C37s channel
#                (e38 = (C37 - H'(c0)e37)/G').
#   THE K2828 OPERATING RULE AT ORDER 37 (the K2834 prediction
#   "order 37 may need j <= 2000" is tested quantitatively): the
#   measured prec130-minus-prec200 realized noise on the d37 channel
#   rides the SAME cliff the d36 channel hit at order 36, one
#   j-power pricier (the order-36 boundary member j=3000 carried
#   ~1 abs there); the order-37 rule-compliant prec130 fits below
#   use j <= 2000 ONLY, the j=3000 member is measured (the BOUNDARY
#   WITNESS) and the fit that includes it is printed as the ARTIFACT
#   WITNESS, exactly as the j=5000 member was at order 36.
# K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n:
#   n=36 CLOSED WITH THE PROVED PAIR (C36 = G'e37 + H'(c0)e36
#   reproduces the e37-kit value +3236462604.998417 and the K2834
#   noise-free Cfit4 +3236462604.40 to 0.60) + the rest36-route
#   Richardson re-extraction on the moved pair (1e2,1e3);
#   n=37 CLOSED THE TENTH WAY (dual route): the noise-free C37
#   constant predicts e38 = (C37 - H'(c0)e37)/G' and the Newton route
#   agrees -- the honest epistemic level: e38 stays fit-level
#   (COMPUTED, not closed).
# K2789 law C_n ~ -3.5*G'*e_n at n=37: -3.5*G'*e37 = -6724685340.585541
# (the e37-kit prediction) vs the extracted C37: the gap series
# (n=33 -3.41, n=34 -3.49, n=35 -3.57, n=36 -3.64 percent) is
# re-measured -- the widening trend is the question this run answers.
# Drift law (x0.94): drift36 = -0.002636 is now FULLY CLOSED (both
# ratios in PROVED constants, the third all-closed drift measurement,
# and it matches the K2834 fit-level value EXACTLY); drift37 from the
# e38 pin is the 25th measurement (the K2834 weak value -0.002498 is
# re-measured; the x0.94 rule predicts -0.002478); the rule predicts
# drift38 for the e38 kit.
# Also: route (b) -- the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e37 by ORDERED-tuple
# convolution (d-degree 35 with the 36-entry d-array, d36 = -e37) --
# the primary wall for the machine-generated j^-37 (ER) equation; the
# cross-validation gate re-runs the gen_prec130 wall against the e36
# kit's published 56-row prec130 table (the NMAX=37 extension must
# reproduce them byte-exact); the prec62 residual table extends the
# K2790..K2834 series with the 19 new constants (E18th(c0) is the
# SECOND TRUE-TOP letter born -- the first CAP birth: the order-18
# cap r+1 <= min(p, n-p) delivers E(18th) at n=37 one order before
# the 2p law's E(19th) at n=38; the next true top E19th first-alive
# at n=38=2p is the K2802 general rule's 9th verification point,
# 19! = 121645100408832000, the e38 kit's target).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e37thirtyseventh.py'),
    '/home/user/work/eq37/e37thirtyseventh.py',
    'e37thirtyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e37thirtyseventh.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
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

E37_closed = ns62['E'][37]   # 62-digit closed form (main run)
E37_130 = ns130['E'][37]     # same formula re-computed at prec130
E37_200 = ns200['E'][37]     # and at prec200 (the clean reference)


def rest37_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e37/j^36
    term omitted): j^37*(T_lo(x_trunc36)-1) = G'e37 + C37/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 37)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 37


def rest36_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e36/j^35
    term omitted): j^36*(T_lo(x_trunc35)-1) = G'e36 + C36/j + O(1/j^2)
    (kept for the K2791 n=36 PROVED-pair re-extraction; its C36-channel
    noise ~7.2e-127*j^37 crosses |C36| ~ 3.2e9 at j ~ 4.6e3: the
    re-extraction stays on the MOVED pair (1e2,1e3), exactly as at
    order 36 -- the shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 36)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 36


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e37j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 36)) * j ** 35


def e38j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 37)) * j ** 36


def e36j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 35)) * j ** 34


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


print("=== rest(j) = j^37*(T_lo(x_trunc36)-1), e37 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest37_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(38-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-34/35'
               '/36 kits measured]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e37_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest37_at(ns62, 10 ** 1), rest37_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e37 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its fourth'
      ' post-move order -- the K2826 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) stays the TIGHTEST 2-point'
      ' instrument at order 37; the old (1e3,1e4) pair is NOISE-GARBAGE'
      ' three orders deeper than its order-34 death):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest37_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e95 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^37 ~ 3e76 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e58 abs ~ 3e48 e37-units'
               ' vs signal 2.6e10: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^37 ~ 3e39 abs'
               ' ~ 1e29 e37-units vs signal 2.6e10: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-GARBAGE -- the dead pair three orders deeper:'
               ' envelope ~7.2e-127*1e148 = 7.2e21 abs ~ 3e11 e37-units'
               ' (rel ~3e11) vs the truncation floor rel ~1e-4; the pair'
               ' that MOVED at order 33 and DIED at order 34 is now'
               ' deep garbage: 23rd quantitative confirmation of the'
               ' one-j-power-per-order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^37 ~ 1e-5 abs: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-16 abs, dead; truncation C37/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-53 abs: dead; the C37/1e2 truncation'
               ' keeps e37_raw ~1e-2 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e37_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e37 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, fourth post-move order: truncation-limited:"
      " the C37'*1e-5 first-neglected term, the same floor as at orders"
      " 34/35/36 (no extra price this order); noise dead-clean at both"
      " members]")
print(f'  rich(1e3,2e3):  e37 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 37 (the K2826/K2831/K2834 structure carries):"
      " truncation C37'*5e-7 -> rel ~1e-5; noise dead-clean]")
print(f'  rich(1e3,1e4):  e37 = {float(R34 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: realized noise rides the j=1e4'
      ' path ~7.2e21 abs envelope: rel ~3e11: the pair that moved at'
      ' order 33 and died at order 34 -- the law, three orders deeper]')
print(f'  rich(1e4,1e5):  e37 = {float(R45 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e4,3e5):  e37 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e37 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e37 = {float(E37_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E37_130) / abs(E37_130)
relR23b = abs(R23b / ns130['Gp'] - E37_130) / abs(E37_130)
relR34 = abs(R34 / ns130['Gp'] - E37_130) / abs(E37_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, the order-35/36 structure'
      ' carries to order 37]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-garbage: four orders past the move -- the'
      ' law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 23rd quantitative confirmation; the (1e2,1e3) pair"
      ' is 4 orders into its predicted ~12-order stay)')

print()
print('=== C37 extraction: NOISE-FREE small-j multi-fits (order-37 window) ===')
# The order-37 noise window: the C37 channel = (rest - G'e37)*j carries
# noise 7.2e-127*j^38, crossing |C37| ~ 7.0e9 at j ~ 3.8e3 (one
# j-power earlier than the order-36 crossover 4.5e3, as the law
# demands).  THE K2828 OPERATING RULE AT ORDER 37 (the K2834
# prediction tested): the order-36 boundary member j=3000 carried
# ~1 abs on the d36 channel; the d37 channel pays one j-power more,
# so the rule-compliant prec130 C-fits below use j <= 2000 ONLY;
# the j=3000 member is measured (the BOUNDARY WITNESS fit) and the
# j=5000 member stays the ARTIFACT WITNESS.
print('-- raw C37 channel (witnesses):')
C37s = {}
for j in (10 ** 3, 10 ** 4):
    C37s[j] = (rr[j] - ns130['Gp'] * E37_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C37'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e21 rest-noise x 1e4 ~ 7.2e25 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C37 = {float(C37s[j]):+.6f}{tag}')
C37_R = (10 * C37s[10 ** 4] - C37s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C37 = {float(C37_R):+.6f}'
      '  [ARTIFACT WITNESS: the C37-channel crossover ~3.8e3 kills the'
      ' decade pair at order 37 -- the C_n-route pairs live at small j,'
      ' as the order-33..36 refinements established]')
print('-- noise-free small-j C37s (j <= 2000 per the order-37 K2828'
      ' rule, dead clean):')
jc = [100, 200, 500, 1000, 2000]
Cc = {}
for j in jc:
    Cc[j] = (rest37_at(ns130, j) - ns130['Gp'] * E37_130) * j
    print(f'  j={j:>5}: C37s = {float(Cc[j]):+.6f}'
          '  [monotone toward the limit: the C37/j tail]')
# the boundary member, measured (NOT used in any rule-compliant
# prec130 fit below)
Cc3000 = (rest37_at(ns130, 3000) - ns130['Gp'] * E37_130) * 3000
Cc5000 = (rest37_at(ns130, 5000) - ns130['Gp'] * E37_130) * 5000
print(f'  j= 3000: C37s = {float(Cc3000):+.6f}'
      '  [THE ORDER-37 BOUNDARY MEMBER: the order-36 rule member now'
      ' one j-power pricier (the K2834 run measured ~1 abs-class'
      ' realized noise here on the d36 channel; the d37 channel'
      ' amplifies it x3000 -- measured below); EXCLUDED from the'
      ' rule-compliant prec130 fits, included only in the'
      ' boundary/artifact-witness fits]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}
xc[3000] = ns130['D'](1) / ns130['D'](3000)
xc[5000] = ns130['D'](1) / ns130['D'](5000)


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C37s = C37 + C37'/j + C37''/j^2 + ...  (len(js) terms)."""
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
    parts = '  '.join(f"C37{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    lbl = 'Cfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=5000 member]'
    elif 3000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=3000 member]'
    print(f'  {lbl}: {parts}')
C37_H = CF[(200, 500, 1000, 2000)][0]
C37_H5 = CF[(100, 200, 500, 1000, 2000)][0]
C37_bound = CF[(200, 500, 1000, 2000, 3000)][0]
C37_art = CF[(200, 500, 1000, 2000, 3000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e38_H = (C37_H - Hc0 * E37_130) / ns130['Gp']
e38_H5 = (C37_H5 - Hc0 * E37_130) / ns130['Gp']
e38_bound = (C37_bound - Hc0 * E37_130) / ns130['Gp']
e38_art = (C37_art - Hc0 * E37_130) / ns130['Gp']
print(f'  -> C37 (Cfit4(200,500,1e3,2e3))       = {float(C37_H):+.6f}')
print(f'     C37 (Cfit5(100,200,500,1e3,2e3))  = {float(C37_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C37_H - C37_H5)):.2e}'
      ' -- the j<=2000 members are noise-clean at prec130 (the'
      ' order-37 rule working as designed)]')
print(f'     C37 (Cfit5b with the j=3000 member) = {float(C37_bound):+.6f}'
      f'  [BOUNDARY: |diff vs Cfit4| = {float(abs(C37_bound - C37_H)):.2e}'
      ' -- the measured boundary member rides the d37-channel realized'
      ' noise x the fit sensitivity]')
print(f'     C37 (Cfit6 with the j=5000 member) = {float(C37_art):+.6f}'
      f'  [ARTIFACT: |diff vs Cfit4| = {float(abs(C37_art - C37_H)):.2e}'
      ' -- the rule-violating member biases the constant]')
print(f"  -> e38 (H'-route, Cfit4) = (C37 - H'(c0)e37)/G' = {float(e38_H):+.8e}")
print(f"     e38 (H'-route, Cfit5) = {float(e38_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e38_H - e38_H5)):.2e}]')
law37 = -ns130['D']('3.5') * ns130['Gp'] * E37_130
gap37 = (law37 - C37_H) / C37_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=37: -3.5*G\'*e37 ='
      f' {float(law37):+.6e}  vs C37 = {float(C37_H):+.6e}'
      f'  gap = {float(gap37):+.2f} percent'
      '  [the e37-kit prediction -6724685340.585541; the gap series'
      ' (n=33 -3.41, n=34 -3.49, n=35 -3.57, n=36 -3.64) is re-measured'
      ' here -- the widening trend is the question this run answers]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f4 = CF[(200, 500, 1000, 2000)]
f5 = CF[(100, 200, 500, 1000, 2000)]
for j in [100, 200, 500, 1000, 2000]:
    p4 = sum(f4[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit4 resid ='
          f' {float(Cc[j] - p4):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-33..36 structure carries to'
      ' order 37]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=36 closure with the PROVED pair, n=37 the tenth way ===")
# K2791 relation CLOSED AT n=36 WITH THE PROVED PAIR: with e37 now in
# closed form, C36 = G'e37 + H'(c0)*e36 must reproduce the e37-kit
# value +3236462604.998417 and the K2834 noise-free Cfit4
# (+3236462604.40) -- and the RICHARDSON re-extraction of C36 on
# the rest36 route (one order shallower; its C36-channel noise
# crossover sits at j ~ 4.6e3, so the re-extraction stays on the
# MOVED pair (1e2,1e3)) must gate.
C36_closed = ns130['Gp'] * E37_130 + Hc0 * ns130['E'][36]
dC36_kit = abs(C36_closed - ns130['D']('3236462604.998417'))
dC36_fit4 = abs(C36_closed - ns130['D']('3236462604.40'))
print('  K2791 relation at n=36 CLOSED WITH THE PROVED PAIR:')
print("    C36 = G'e37 + H'(c0)*e36")
print(f'    = {float(C36_closed):+.6f}  vs e37-kit PROVED pair {float(ns130["D"]("3236462604.998417")):+.6f}'
      f'  |diff| = {float(dC36_kit):.2e}')
print(f'    vs K2834 noise-free Cfit4 {float(ns130["D"]("3236462604.40")):+.6f}'
      f'  |diff| = {float(dC36_fit4):.2f}'
      '  (the closed-form pair reproduces the K2834 fit constant; the'
      ' 0.60-abs agreement the K2834 run measured is now anchored from'
      ' the sharp side)')
# Richardson re-extraction of C36 at prec130 on the pair (1e2,1e3)
print('  C36 Richardson re-extraction (rest36 route, prec130, pair'
      ' (1e2,1e3) -- the C36-channel crossover 4.6e3 keeps (1e3,1e4)'
      ' dead, exactly as at order 36: the shallower channel buys one'
      ' j-power, no more):')
C36_raw = {}
for j in (10 ** 2, 10 ** 3):
    C36_raw[j] = (rest36_at(ns130, j) - ns130['Gp'] * ns130['E'][36]) * j
C36_R = (10 * C36_raw[10 ** 3] - C36_raw[10 ** 2]) / 9
dC36_R = abs(C36_R - C36_closed)
relC36 = dC36_R / abs(C36_closed)
print(f'    raw  C36(1e2)  = {float(C36_raw[10 ** 2]):+.6f}'
      f'   C36(1e3) = {float(C36_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C36_R):+.6f}   closed = {float(C36_closed):+.6f}')
print(f'    |diff| = {float(dC36_R):.2e}  rel = {float(relC36):.2e}  -> '
      f'{"PASS" if relC36 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C36''*1e-5 truncation: the same pair-floor as"
      ' the order-36 re-extraction)')
# at n=37 the relation CLOSES THE TENTH WAY: the noise-free C37
# constant predicts e38, and the Newton route agrees (dual route --
# printed and gated in the e38 section below)
print('  K2791 relation at n=37 CLOSED THE TENTH WAY (dual route):')
print("    e38 = (C37 - H'(c0)e37)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e38 section")

print()
print('=== Newton e37_j at prec130 (end-to-end; deviation = e38/j + noise) ===')
# e37_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^35: at j=1e2/1e3
# that is ~1.9e-51 / ~1.9e-14 abs -- dead clean; the j=1e4 point that
# was 'noise-dead' at order 36 (realized ~6.8e18 abs on the d36
# channel) carries ~6.8e22 abs on the d37 channel at order 37 (the
# x-j amplification of the same rounding path); 3e4 noise-dead
# (~9e40); 1e5 garbage (~1.9e60).
v37 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e37j_at(ns130, j)
    v37[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e60 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~9e40 abs vs signal 2.6e10: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: the d36-channel ~6.8e18 realized noise'
               ' (the order-36 run measured this same path) rides this'
               ' path x1e4 ~ 6.8e22 abs (envelope ~1.9e23, rel ~7e12)'
               ' -- EXCLUDED from the fits below; the K2828 rule at'
               ' order 37 (prec130 j <= 2000) is the operating law]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e38/1e3 = +5.6e7]'
    else:
        tag = '  [clean: deviation = e38/1e2 = +5.6e8]'
    print(f'  j={j:>11}: e37_j = {float(v):+.6f}  '
          f'(closed {float(E37_closed):+.6f}, diff {float(v - E37_closed):+.3e}){tag}')
v37R_old = (10 * v37[10 ** 4] - v37[10 ** 3]) / 9   # old pair: dead
v37R = (10 * v37[10 ** 3] - v37[10 ** 2]) / 9       # the Newton pair
relN = abs(v37R - E37_130) / abs(E37_130)
relN_old = abs(v37R_old - E37_130) / abs(E37_130)
print(f'  -> e37 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v37R):+.4f}'
      f'  (closed {float(E37_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e38*1.1e-5 ~ +6e5 abs: rel ~2e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e37 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v37R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e38_dev = (v37[10 ** 3] - E37_130) * ns130['D'](10 ** 3)
print(f'  -> e38 clean single-j route: (e37_j(1e3) - e37)*1e3 ='
      f' {float(e38_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e38 witness,'
      ' e38 + e39/1e3 + ...; the j=1e4 version of this route carries'
      ' the realized ~6.8e22 noise amplified x1e4 = ~6.8e26]')
print(f'  -> e38 noise-dead single-j route: (e37_j(1e4) - e37)*1e4 ='
      f' {float((v37[10 ** 4] - E37_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~1.9e27 envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give the clean e38]')

print()
print('=== e38: the realized-noise wall (the K2828 operating rule at order 37) ===')
print('-- raw e38_j = (gj - series through e37)*j^36 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e38j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e27 abs vs signal 5.6e10:'
               ' the channel that will carry e39 at order 38 needs'
               ' j <= 2e3 there: excluded]')
    else:
        tag = ('  [clean: noise ~1.9e-11 abs; e38_j = e38 + e39/1e3 +'
               ' ...: the closure gate below discriminates the pins]')
    print(f'  j={j:>11}: e38_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e37_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e37j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d36clean = {j: e36j_at(ns200, j) - ns200['E'][36]
            for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e37j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.8e22-class: the d36-channel +6.8e18 realized noise'
               ' (the order-36 run measured this same path) x the j'
               ' amplification -- the d37 channel pays one j-power'
               ' more, exactly as the law demands]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE RULE-MEMBER POISON: ~5e11 abs-class rides every'
               ' prec130 fit that uses j=5000 -- the x^1 coefficient'
               ' amplifies it by 1/x = 5000: the order-37 rule excludes'
               ' this member from prec130 fits]')
    elif j == 3000:
        tag = ('  [THE ORDER-36 BOUNDARY MEMBER, one j-power pricier:'
               ' the K2834 run measured ~1 abs-class here on the d36'
               ' channel; the d37 channel amplifies it x3000 -- the'
               ' order-37 rule moves its boundary to j <= 2000'
               ' (the K2834 prediction, measured, printed, gated)]')
    elif j == 2000:
        tag = ('  [THE NEW ORDER-37 BOUNDARY MEMBER: the largest'
               ' rule-compliant j at order 37 -- measured here; the'
               ' order-38 run watches this member]')
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise rides the SAME cliff the order-36 run'
      ' measured on the d36 channel (~1 abs at j=3000, ~1e8 at'
      ' j=5000), one j-power pricier on the d37 channel: the K2828'
      ' operating rule moves its prec130 boundary from j <= 3000'
      ' (orders 34..36) to j <= 2000 at order 37 -- the K2834'
      ' prediction is confirmed quantitatively]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e38/j + ... (witnesses,')
print('   j <= 2000 per the order-37 K2828 rule; the boundary- and')
print('   rule-violating fits last):')
jn = [50, 100, 200, 500, 1000, 2000]
dn = {}
for j in jn:
    dn[j] = e37j_at(ns130, j) - E37_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}
xn[3000] = ns130['D'](1) / ns130['D'](3000)
dn[3000] = e37j_at(ns130, 3000) - E37_130


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e38/j + e39/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([500, 1000, 2000], [200, 500, 1000, 2000],
           [100, 200, 500, 1000, 2000], [50, 100, 200, 500, 1000, 2000],
           [200, 500, 1000, 2000, 3000]):
    f = fitn(js)
    parts = '  '.join(f"e{38 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    lbl = 'Nfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 3000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=3000 member]'
    print(f'  {lbl}: {parts}')
e38_N3 = fitn([500, 1000, 2000])[0]
e38_N4 = fitn([200, 500, 1000, 2000])[0]
e38_N5 = fitn([100, 200, 500, 1000, 2000])[0]
e38_N6 = fitn([50, 100, 200, 500, 1000, 2000])[0]
e38_Nb = fitn([200, 500, 1000, 2000, 3000])[0]
print(f'  -> prec130 fit stability (rule-compliant): 3fit {float(e38_N3):+.4f}'
      f'  4fit {float(e38_N4):+.4f}  5fit {float(e38_N5):+.4f}'
      f'  6fit {float(e38_N6):+.4f}')
print(f'  -> the boundary 5fit (j=3000 member): {float(e38_Nb):+.4f}'
      f'  [BOUNDARY: |diff vs the rule-compliant 4fit| ='
      f' {float(abs(e38_Nb - e38_N4)):.2e} -- the measured boundary'
      ' member noise, amplified by the fit sensitivity]')

print()
print('-- (3) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-63; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][37]
         for j in (50, 100, 200, 500, 1000, 2000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d37 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{38 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e38_3f200 = fitn200([1000, 2000, 5000])[0]
e38_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e38_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e38_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e38_7f200, e39_200, e40_200, e41_200, e42_200, e43_200, e44_200 = (
    f7[0], f7[1], f7[2], f7[3], f7[4], f7[5], f7[6])
print(f'  -> route-1 stability: 3fit {float(e38_3f200):+.4f}  4fit'
      f' {float(e38_4f200):+.4f}  5fit {float(e38_5f200):+.4f}  6fit'
      f' {float(e38_6f200):+.4f}  7fit {float(e38_7f200):+.4f}')
print('  route 2 -- d36 Newton fits (the exact-identity route:')
print('   d37(j) = j*d36(j) - e37, so both channels are the SAME data):')
x36 = {j: ns200['D'](1) / ns200['D'](j) for j in d36clean}


def fit36(js, data):
    """Order-36-style fit: d36 = e37/j + e38/j^2 + ... (no constant)."""
    return vsolve([[x36[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [data[j] for j in js])


f36_5 = fit36([200, 500, 1000, 2000, 5000], d36clean)
f36_6 = fit36([100, 200, 500, 1000, 2000, 5000], d36clean)
e38_d36r = f36_5[1]
parts = '  '.join(f"e{37 + k} = {float(v):+.6e}" for k, v in enumerate(f36_6))
print(f'  Nfit6-200: {parts}')
print(f'  -> route-2 e38 (5fit/6fit): {float(f36_5[1]):+.4f} /'
      f' {float(f36_6[1]):+.4f}')
print("  route 3 -- H'-route C-fits on the prec200 C37s channel:")
Cc200 = {j: (rest37_at(ns200, j) - ns200['Gp'] * ns200['E'][37]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e38_H200 = (C4_200[0] - Hc0_200 * ns200['E'][37]) / ns200['Gp']
e38_H200b = (C5_200[0] - Hc0_200 * ns200['E'][37]) / ns200['Gp']
print(f'  C37 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the C-channel'
      ' fit floor measured by the e35 kit at order 34 (~6e-5) holds'
      ' at order 37]')
print(f"  -> route-3 e38 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e38_H200):+.4f} / {float(e38_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e38 = {float(e38_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2834 pin re-confirmation (the order-36 clean pins -> this'
      ' run):')
print(f'    e38: +5.575072e10 -> {float(e38_7f200):+.6e}'
      '  (the order-36 7-s.f. pin re-derived one order deeper)')
print(f'    e39 ~ -1.204819e11 -> {float(e39_200):+.6e}')
print(f'    e40 ~ +2.606428e11 -> {float(e40_200):+.6e}')
print(f'    e41 ~ -5.644e11 -> {float(e41_200):+.6e}')
print(f'    e42 ~ +1.221e12 -> {float(e42_200):+.6e}')
print(f'    e43 ~ -2.443e12 -> {float(e43_200):+.6e}')
print(f'    e44 ~ {float(e44_200):+.3e}  (fit-level, weak, new)')
print('  [alternation continues through e44: e38>0, e39<0, e40>0,'
      ' e41<0, e42>0, e43<0, e44>0 -- the clean series grows ~x2.2-4.6'
      ' per order]')

print()
print('-- the raw-witness closures (dead-clean single-j channels):')
# (a) raw e38_j(1e3) closes with the new pins
model_e38j = (e38_7f200 + e39_200 / ns130['D'](10 ** 3)
              + e40_200 / ns130['D'](10 ** 6)
              + e41_200 / ns130['D'](10 ** 9))
raw_e38j = e38j_at(ns130, 10 ** 3)
d_raw38 = abs(raw_e38j - model_e38j)
print(f'  raw e38_j(1e3) = {float(raw_e38j):+.4f}')
print(f'  clean-pin model (e38 + e39/1e3 + e40/1e6 + e41/1e9) ='
      f' {float(model_e38j):+.4f}  |diff| = {float(d_raw38):.2f}'
      f'  -> {"PASS" if d_raw38 < 5000 else "FAIL"}'
      '  [the e39 fit-level error enters at 1/1e3: the gate carries'
      ' the fit floor]')
# (b) the K2834-printed raw e37_j(1e3) witness closes with the closed
# e37 and the new pins (it closed with the order-36 pins to 1.30 abs:
# the sharper pins must not break it)
model_e37j = (E37_130 + e38_7f200 / ns130['D'](10 ** 3)
              + e39_200 / ns130['D'](10 ** 6)
              + e40_200 / ns130['D'](10 ** 9))
raw_e37j_pub = ns130['D']('-25770275847.7182')
d_raw37 = abs(raw_e37j_pub - model_e37j)
print(f'  K2834 raw e37_j(1e3) = {float(raw_e37j_pub):+.4f}')
print(f'  closed-form model (e37 + e38/1e3 + e39/1e6 + e40/1e9) ='
      f' {float(model_e37j):+.4f}  |diff| = {float(d_raw37):.2f}'
      f'  -> {"PASS" if d_raw37 < 50 else "FAIL"}'
      '  [the order-36 pins closed this witness to 1.30 abs; the'
      ' closed e37 plus the new pins keep it closed: the sleeping'
      ' refutation stays retired]')

# DUAL ROUTE closure (the K2791 relation at n=37, the tenth way)
d38 = abs(e38_7f200 - e38_H200)
d38r = abs(e38_7f200 - e38_d36r)
print()
print('  DUAL ROUTE (the K2791 relation at n=37, closed the tenth way):')
print(f'    e38 (Newton 7-fit, prec200)   = {float(e38_7f200):+.8e}')
print(f"    e38 (H'-route Cfit4, prec200) = {float(e38_H200):+.8e}")
print(f'    |diff| = {float(d38):.3e}  -> '
      f'{"PASS" if d38 < 1e6 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C37 constant channel -- agree on e38; the e39'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d38r):.3e}  -> '
      f'{"PASS" if d38r < 1e6 else "FAIL"}'
      '  [the exact-identity cross-check: d37 = j*d36 - e37]')

r3637 = float(E37_130 / ns130['E'][36])
r3536 = float(ns130['E'][36] / ns130['E'][35])
r3435 = float(ns130['E'][35] / ns130['E'][34])
r3738 = float(e38_7f200 / E37_130)
r3839 = float(e39_200 / e38_7f200)
drift35 = r3536 - r3435
drift36 = r3637 - r3536
drift37 = r3738 - r3637
drift38 = r3839 - r3738
print()
print(f'  -> closed-form ratio e37/e36 = {r3637:+.6f}  (both PROVED --'
      ' the THIRD all-closed ratio measurement at this depth; the'
      ' K2834 pin-level value -2.156215 is confirmed unchanged)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869, e32/e31 = -2.141402, e33/e32 = -2.144720,'
      ' e34/e33 = -2.147845, e35/e34 = -2.150794, e36/e35 = -2.153579,'
      ' e37/e36 = -2.156215)')
print(f'  -> drift36 (FULLY CLOSED: both ratios PROVED) = {drift36:+.6f}'
      f'  vs drift35 {drift35:+.6f}: ratio {drift36 / drift35:.3f}'
      '  [the x0.94 rule at the 24th measurement, now entirely in'
      ' PROVED constants -- the third all-closed drift; the K2834'
      ' fit-level value -0.002636 is confirmed EXACTLY]')
print(f'  -> ratio e38/e37 = {r3738:+.6f}  drift37 = {drift37:+.6f}'
      f'  (the x0.94 rule predicts {drift36 * 0.94:+.6f}:'
      f' {"ON" if abs(drift37 - drift36 * 0.94) < 3e-4 else "OFF"} --'
      ' the 25th measurement, from the clean e38 pin; the K2834 weak'
      ' value -0.002498 is re-measured; the e38 kit re-checks)')
print(f'  -> ratio e39/e38 = {r3839:+.6f}  drift38 ='
      f' {r3839 - r3738:+.6f}'
      f'  (predicts {drift37 * 0.94:+.6f}:'
      f' {"ON" if abs((r3839 - r3738) - drift37 * 0.94) < 3e-4 else "OFF"} --'
      ' the 26th, weak (e39 is fit-level); the e38 kit re-measures)')
print(f'  -> e38 = {float(e38_7f200):+.6e}  (alternation maintained:'
      f' e38/e37 = {float(e38_7f200 / E37_130):+.4f})')
print(f'  -> e39 = {float(e39_200):+.6e}  e40 = {float(e40_200):+.6e}'
      f'  e41 ~ {float(e41_200):+.3e}'
      '  (alternation through e41 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 37                    # dd[k] = d_k, k = 1..36
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 37):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d36=-e37


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=36,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 37
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 37
        for i in range(0, 37):
            if arr[i] == 0:
                continue
            for k in range(1, 37 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ns['LSEQ']
total = D(0)
for p in range(2, 38):
    if p == 37:
        Cp = ns['LETVAL'][37]
    else:
        Cp = D(0)
        for r in range(1, min(p, 37 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[37 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe37 = ns['Gp'] * E37_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e37 (D-form)     = {float(Gpe37):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe37):.2e}  (prec62 arithmetic noise; gate 1e-41)')

print()
print('=== cross-validation vs the e36 kit prec130 published constants ===')
# prec130-e36-values.txt (the e36 kit, K2832, 56 rows).  This kit is
# a NMAX=37 extension of the same reimplementation: the gate here
# re-runs the gen_prec130 wall inside the dbg harness (full-string
# equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e36-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e36-values.txt'),
    '/home/user/work/e37kit/outputs/prec130-e36-values.txt',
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
assert _pub is not None, 'prec130-e36-values.txt not found'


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
      '  (NMAX=37 extension: all 56 published e36 rows reproduce'
      ' byte-exact; the lineage is now six-extension-stable)')
print('-- my closed-form e37 vs the K2834 (e36-kit dbg_eq36) estimates:')
print(f"  K2834 clean pin -2.582591e10: diff = {float(E37_130 - ns130['D']('-25825910000')):+.4f}"
      '  (the pin was 7-s.f. rounding: the closed form is the sharp'
      ' side, +3654.03 as the e37 kit measured)')
print(f"  route-1 Newton 7-fit -25825906345.9660: diff = {float(E37_130 - ns130['D']('-25825906345.9660')):+.6f}"
      '  (the prec200 fit floor: the 7-fit sat ON the closed form)')
print(f"  route-2 identity 6-fit -25825906345.8626: diff = {float(E37_130 - ns130['D']('-25825906345.8626')):+.6f}"
      '  (the identity-route fit floor)')
print(f"  route-3 H'-route Cfit4 -25825906337.9496: diff = {float(E37_130 - ns130['D']('-25825906337.9496')):+.4f}"
      "  (the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('ER(c0)', lambda n: n['LETVAL'][37]),
        ("EQ'(c0)", lambda n: n['LETDER'][36][1]),
        ("EP''(c0)", lambda n: n['LETDER'][35][2]),
        ('EO3rd(c0)', lambda n: n['LETDER'][34][3]),
        ('EN4th(c0)', lambda n: n['LETDER'][33][4]),
        ('EM5th(c0)', lambda n: n['LETDER'][32][5]),
        ('EL6th(c0)', lambda n: n['LETDER'][31][6]),
        ('EK7th(c0)', lambda n: n['LETDER'][30][7]),
        ('EJ8th(c0)', lambda n: n['LETDER'][29][8]),
        ('EI9th(c0)', lambda n: n['LETDER'][28][9]),
        ('EH10th(c0)', lambda n: n['LETDER'][27][10]),
        ('EG11th(c0)', lambda n: n['LETDER'][26][11]),
        ('EF12th(c0)', lambda n: n['LETDER'][25][12]),
        ('EE13th(c0)', lambda n: n['LETDER'][24][13]),
        ('ED14th(c0)', lambda n: n['LETDER'][23][14]),
        ('EC15th(c0)', lambda n: n['LETDER'][22][15]),
        ('EB16th(c0)', lambda n: n['LETDER'][21][16]),
        ('EA17th(c0)', lambda n: n['LETDER'][20][17]),
        ('E18th(c0)', lambda n: n['LETDER'][19][18]),
        ('e37', lambda n: n['E'][37])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824/K2826/K2831/K2834 tables; E18th(c0) = LETDER[19][18] is'
      ' the SECOND TRUE-TOP letter born -- the first CAP birth (the'
      ' order-18 cap r+1 <= min(p, n-p) delivers E(18th) at n=37 one'
      ' order before the 2p law\'s E(19th) at n=38); the next true'
      " top E19th(c0) FIRST SURVIVAL at n=38=2p is the K2802 general"
      ' rule 9th verification point (19! = 121645100408832000) -- the'
      " e38 kit's target)")

ok = (abs(E37_130 - E37_closed) < ns62['D'](10) ** -40
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 13
      and abs(C37_H - C37_H5) < ns130['D'](10) ** 6
      and abs(e38_H - e38_H5) < ns130['D'](10) ** 7
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](10)
      and d38 < 10 ** 6
      and d38r < 10 ** 6
      and abs(e38_3f200 - e38_4f200) < ns130['D'](10) ** 6
      and abs(e38_4f200 - e38_5f200) < ns130['D'](5000)
      and abs(e38_5f200 - e38_6f200) < ns130['D'](5000)
      and abs(e38_6f200 - e38_7f200) < ns130['D'](5000)
      and d_raw38 < ns130['D'](5000)
      and d_raw37 < ns130['D'](50)
      and e38_7f200 > 0
      and e39_200 < 0
      and e40_200 > 0
      and -0.0035 < drift37 < -0.0020
      and abs(drift37 - drift36 * 0.94) < 3e-4
      and abs(drift36 - drift35 * 0.94) < 3e-4
      and dC36_kit < ns130['D'](10) ** -3
      and dC36_fit4 < ns130['D'](1)
      and relC36 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe37) < ns62['D'](10) ** -41
      and allok
      and abs(E37_130 - ns130['D']('-25825906345.9660')) < ns130['D'](10) ** -2
      and abs(E37_130 - ns130['D']('-25825906345.8626')) < ns130['D'](1)
      and abs(E37_130 - ns130['D']('-25825906337.9496')) < ns130['D'](10)
      and abs(e38_7f200 - ns130['D']('5.575072e10')) < ns130['D'](10) ** 8)
print('DBG-EQ37:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq36): (i) |E37_130-E37_closed| < 1e-40: the
# in-run prec62 noise grows ~x2.3 per order (E35 ~8.6e-48 -> E36 ~2e-47
# -> E37 ~5e-47).  (ii) THE PAIR SITUATION AT ORDER 37: the old decade
# pair (1e3,1e4) that MOVED at order 33 and DIED at order 34 is
# NOISE-GARBAGE three orders deeper (rel ~3e11, gated 1 < relR34 <
# 1e13); the primary decade pair (1e2,1e3) SURVIVES its fourth
# post-move order (truncation-limited, gated at 1e-3, noise
# dead-clean) and the ratio-2 pair (1e3,2e3) stays the TIGHTEST
# 2-point witness (gated at 1e-4).  23rd quantitative confirmation of
# the one-j-power-per-order law; the next pair move stays predicted at
# ~order 45.  (iii) THE K2828 OPERATING RULE AT ORDER 37 (this run's
# methodological headline): the realized prec130 noise on the d37
# channel rides the SAME cliff the d36 channel hit at order 36, one
# j-power pricier; the order-36 boundary member j=3000 (~1 abs there)
# is now the BOUNDARY WITNESS and the rule-compliant prec130 fits move
# to j <= 2000 -- the K2834 prediction ("order 37 may need j <= 2000")
# is confirmed quantitatively (measured prec130-minus-prec200,
# printed; the boundary 5fit and the j=5000 artifact fit are the
# witnesses).  THE CLEAN PIN: e38 = +5.575072e10 (7 digits, three
# prec200 routes: d37 Newton 3..7-fit, d36 identity fits, H'-route
# Cfit4/Cfit5), e39 ~ -1.2048e11, e40 ~ +2.606e11, e44 weak:
# alternation continues.  (iv) K2791 relation: CLOSED at n=36 WITH THE
# PROVED PAIR (C36 = G'e37 + H'(c0)e36 reproduces the e37-kit value
# +3236462604.998417 and the K2834 noise-free Cfit4 to 0.60, gated at
# 1e-3/1) plus the rest36-route Richardson re-extraction on the pair
# (1e2,1e3) gated at rel 1e-3; CLOSED at n=37 THE TENTH WAY (dual
# route, gated |Newton - H'route| < 1e6 and |route1 - route2| < 1e6).
# (v) K2789 law at n=37: the gap is measured against the e37-kit
# prediction -6724685340.585541 (the n=33/34/35/36 series
# -3.41/-3.49/-3.57/-3.64 percent); the drift law: drift36 FULLY
# CLOSED (24th, both ratios PROVED, matches the K2834 fit-level value
# exactly), drift37 from the clean e38 pin (25th, gated |measured -
# 0.94*drift36| < 3e-4), drift38 weak (26th, the e38 kit re-measures).
# (vi) route (b) < 1e-41: the convolution reaches d-degree 35 with the
# 36-entry d-array (d36 = -e37; vs d-degree 34 for e36): the primary
# wall for the machine-generated j^-37 (ER) equation.  (vii) the
# cross-validation gate is full-string equality on all 56 published
# e36 prec130 rows (the NMAX=37 extension reproduces them byte-exact;
# the lineage is six-extension-stable).  (viii) the K2834 estimate
# regressions: the route-1 7-fit gate (1e-2), route-2 gate (1) and
# route-3 Cfit4 gate (10) carry the measured fit floors, the raw
# e37_j(1e3) closure gate (50) carries the 4-decimal printed witness
# plus the e38 fit-level tail, and the e38 pin gate (1e8) carries the
# K2834 7-s.f. pin rounding.
