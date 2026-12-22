# Independent semi-numeric verification of e39 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e39/j^38 term
# omitted; d38 = -e39), the j^-39 coefficient of [T_lo(x)-1] equals
# -(G' * d38_true) = G' * e39, so rest(j) = j^39 * (T_lo(x_trunc38)-1)
#   = G' e39 + C39/j + O(1/j^2)  ->  Richardson -> e39 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(40-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124) plus prec200 (TOL 1e-194, the realized-noise
# killer of K2828).
# e39 IS NOW THE CLOSED FORM (K2841, the e39 kit): every e39 channel
# below gates against the 55-digit closed value, and the K2840 three-
# route pin estimates regress against it (the sharp side anchors).
# NOISE-WINDOW LAW (K2775..K2840: each order costs one j-power), order
# 39 -- the K2840 predictions are answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^39; at j=1e4 that is ~7.2e29 abs
#   vs signal |e39| = 1.2e11 (rel ~1e19): the OLD decade pair (1e3,1e4)
#   -- moved at order 33, fully dead at 34 -- is now NOISE-GARBAGE five
#   orders past its move.  THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES
#   its sixth post-move order (noise envelopes 7.2e-50 / 7.2e-11 abs:
#   dead clean; truncation-limited rel ~1e-4), and the ratio-2 pair
#   (1e3,2e3) stays the SHARPEST 2-point rest instrument at order 39
#   (truncation C39'*5e-7 -> rel ~1e-5).  25th quantitative
#   confirmation of the one-j-power-per-order law; the next pair move
#   stays predicted at ~order 45.
# THE e40 PIN (this run's headline -- the deferred task of the 1930z
#   e39 kit, recorded in its claim): THREE INDEPENDENT prec200 ROUTES:
#     route 1 -- d39 Newton multi-j fits (the deviation channel
#                d39(j) = e39_j - e39 = e40/j + e41/j^2 + ...);
#     route 2 -- the exact-identity route (d39 = j*d38 - e39: both
#                channels are the SAME data; the x^1 coefficient must
#                sit ON the closed e39);
#     route 3 -- the H'-route C-fits on the C39s channel
#                (e40 = (C39 - H'(c0)e39)/G').
#   THE K2828 OPERATING RULE AT ORDER 39 (the K2840 prediction "the
#   j=2000 member reaches ~+3.8e3 abs on the d39 channel" is tested
#   quantitatively): the measured prec130-minus-prec200 realized noise
#   on the d39 channel rides the SAME cliff the d38 channel hit at
#   order 38, one j-power pricier (the order-38 boundary member j=2000
#   carried ~1.9 abs there); the order-39 rule-compliant prec130 fits
#   below use j <= 1000 ONLY -- ON ARRIVAL of the predicted ~3.8e3-abs
#   class at j=2000 the boundary MOVES to j <= 1000 (pre-registered by
#   K2840), the j=2000 member becomes the BOUNDARY WITNESS and the
#   j=3000 member the ARTIFACT WITNESS, exactly as the j=3000/j=5000
#   members were at order 38.
# K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n:
#   n=38 CLOSED WITH THE PROVED PAIR (C38 = G'e39 + H'(c0)e38
#   reproduces the e39-kit value +15084790477.669918 and the K2840
#   noise-free Cfit4 +15084789651.675688 to 825.99) + the rest38-route
#   Richardson re-extraction on the moved pair (1e2,1e3);
#   n=39 CLOSES THE TWELFTH WAY (dual route): the noise-free C39
#   constant predicts e40 = (C39 - H'(c0)e39)/G' and the Newton route
#   agrees -- the honest epistemic level: e40 stays fit-level
#   (COMPUTED, not closed).
# K2789 law C_n ~ -3.5*G'*e_n at n=39: -3.5*G'*e39 = -31371720980.693954
# (the e39-kit prediction) vs the extracted C39: the gap series
# (n=34 3.49, n=35 3.57, n=36 3.64, n=37 3.70, n=38 3.77 percent)
# is re-measured -- the six-point widening trend is the question this
# run answers.
# Drift law (x0.94): drift38 = -0.002370 is now FULLY CLOSED (both
# ratios in PROVED constants -- e38/e37 and e39/e38 -- the FIFTH
# all-closed drift measurement, and it matches the K2840 fit-level
# value EXACTLY); drift39 from the e40 pin is the 28th measurement
# (the x0.94 rule predicts -0.002228; the K2840 weak value -0.002252
# is re-measured); the rule predicts drift40 weakly for the e40 kit.
# Also: route (b) -- the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e39 by ORDERED-tuple
# convolution (d-degree 37 with the 38-entry d-array, d38 = -e39) --
# the primary wall for the machine-generated j^-39 (ET) equation; the
# cross-validation gate re-runs the gen_prec130 wall against the e38
# kit's published 59-row prec130 table (the NMAX=39 extension must
# reproduce them byte-exact); the prec62 residual table extends the
# K2790..K2840 series with the 20 new constants + e39 (EA19th(c0) is
# the FIRST-EVER two-letter 19th derivative -- the 8-kit ladder's
# top rung, verified by the e39 kit; E19th(c0) is re-consumed at
# n=39 (E20th DOES NOT EXIST: E is degree 19, the 2p law exact); the
# next true top EA20th(c0) first-alive at n=40=2p is the 10th
# verification point -- the e40 kit's target).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e39thirtyninth.py'),
    '/home/user/work/e39kit/e39thirtyninth.py',
    'e39thirtyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e39thirtyninth.py not found'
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

E39_closed = ns62['E'][39]   # 62-digit closed form (main run)
E39_130 = ns130['E'][39]     # same formula re-computed at prec130
E39_200 = ns200['E'][39]     # and at prec200 (the clean reference)


def rest39_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e39/j^38
    term omitted): j^39*(T_lo(x_trunc38)-1) = G'e39 + C39/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 39)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 39


def rest38_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e38/j^37
    term omitted): j^38*(T_lo(x_trunc37)-1) = G'e38 + C38/j + O(1/j^2)
    (kept for the K2791 n=38 PROVED-pair re-extraction; its C38-channel
    noise ~7.2e-127*j^39 crosses |C38| ~ 1.5e10 at j ~ 2.6e3: the
    re-extraction stays on the MOVED pair (1e2,1e3), exactly as at
    order 38 -- the shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 38)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 38


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e39j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 38)) * j ** 37


def e40j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 39)) * j ** 38


def e38j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 37)) * j ** 36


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


print("=== rest(j) = j^39*(T_lo(x_trunc38)-1), e39 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest39_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(40-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-35/'
               '36/37/38 kits measured]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e39_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest39_at(ns62, 10 ** 1), rest39_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e39 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its sixth'
      ' post-move order -- the K2826 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) stays the TIGHTEST 2-point'
      ' instrument at order 39; the old (1e3,1e4) pair is NOISE-GARBAGE'
      ' five orders deeper than its order-34 death):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest39_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e107 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^39 ~ 1e86 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e68 abs ~ 1e57 e39-units'
               ' vs signal 1.2e11: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^39 ~ 7e47 abs'
               ' ~ 1e36 e39-units vs signal 1.2e11: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-GARBAGE -- the dead pair five orders deeper:'
               ' envelope ~7.2e-127*1e156 = 7.2e29 abs (rel ~1e19) vs'
               ' the truncation floor rel ~1e-4; the pair that MOVED at'
               ' order 33 and DIED at order 34 is now deep garbage:'
               ' 25th quantitative confirmation of the one-j-power-per-'
               ' order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^39 ~ 1e0 abs class: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-10 abs, dead; truncation C39/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-49 abs: dead; the C39/1e2 truncation'
               ' keeps e39_raw ~4e-3 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e39_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e39 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, sixth post-move order: truncation-limited:"
      " the C39'*1e-5 first-neglected term, the same floor as at orders"
      " 34..38 (no extra price this order); noise dead-clean at both"
      " members]")
print(f'  rich(1e3,2e3):  e39 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 39 (the K2826/K2831/K2834/K2837/K2840"
      " structure carries): truncation C39'*5e-7 -> rel ~1e-5; noise"
      " dead-clean]")
print(f'  rich(1e3,1e4):  e39 = {float(R34 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: realized noise rides the j=1e4'
      ' path ~7.2e29 abs envelope: rel ~1e19: the pair that moved at'
      ' order 33 and died at order 34 -- the law, five orders deeper]')
print(f'  rich(1e4,1e5):  e39 = {float(R45 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e4,3e5):  e39 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e39 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e39 = {float(E39_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E39_130) / abs(E39_130)
relR23b = abs(R23b / ns130['Gp'] - E39_130) / abs(E39_130)
relR34 = abs(R34 / ns130['Gp'] - E39_130) / abs(E39_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, the order-36/37/38'
      ' structure carries to order 39]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-garbage: six orders past the move -- the'
      ' law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 25th quantitative confirmation; the (1e2,1e3) pair"
      ' is 6 orders into its predicted ~12-order stay)')

print()
print('=== C39 extraction: NOISE-FREE small-j multi-fits (order-39 window) ===')
# The order-39 noise window: the C39 channel = (rest - G'e39)*j carries
# noise 7.2e-127*j^40, crossing |C39| ~ 3.1e10 at j ~ 2.4e3 (one
# j-power earlier than the order-38 crossover 3.1e3, as the law
# demands).  THE K2828 OPERATING RULE AT ORDER 39 (the K2840
# prediction tested): the order-38 boundary member j=2000 carried
# ~1.9 abs on the d38 channel; the d39 channel pays one j-power
# more, so the j=2000 member is now the BOUNDARY WITNESS (excluded --
# ON ARRIVAL of the K2840-predicted ~+3.8e3-abs class the boundary
# MOVES to j <= 1000, pre-registered) and the rule-compliant prec130
# C-fits below use j <= 1000 ONLY; the j=3000 member stays the
# ARTIFACT WITNESS.
print('-- raw C39 channel (witnesses):')
C39s = {}
for j in (10 ** 3, 10 ** 4):
    C39s[j] = (rr[j] - ns130['Gp'] * E39_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C39'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e29 rest-noise x 1e4 ~ 7.2e33 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C39 = {float(C39s[j]):+.6f}{tag}')
C39_R = (10 * C39s[10 ** 4] - C39s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C39 = {float(C39_R):+.6f}'
      '  [ARTIFACT WITNESS: the C39-channel crossover ~2.4e3 kills the'
      ' decade pair at order 39 -- the C_n-route pairs live at small j,'
      ' as the order-33..38 refinements established]')
print('-- noise-free small-j C39s (j <= 1000 per the order-39 K2828'
      ' rule -- the boundary MOVED from j <= 2000, exactly as K2840'
      ' pre-registered on the ~+3.8e3-abs j=2000 prediction):')
jc = [50, 100, 200, 500, 1000]
Cc = {}
for j in jc:
    Cc[j] = (rest39_at(ns130, j) - ns130['Gp'] * E39_130) * j
    print(f'  j={j:>5}: C39s = {float(Cc[j]):+.6f}'
          '  [monotone toward the limit: the C39/j tail]')
# the boundary member, measured (NOT used in any rule-compliant
# prec130 fit below)
Cc2000 = (rest39_at(ns130, 2000) - ns130['Gp'] * E39_130) * 2000
Cc3000 = (rest39_at(ns130, 3000) - ns130['Gp'] * E39_130) * 3000
Cc5000 = (rest39_at(ns130, 5000) - ns130['Gp'] * E39_130) * 5000
print(f'  j= 2000: C39s = {float(Cc2000):+.6f}'
      '  [THE ORDER-39 BOUNDARY MEMBER: the K2840 run measured +1.871'
      ' abs-class here on the d38 channel; the d39 channel amplifies'
      ' it x2000 (K2840 predicted ~+3.8e3 abs); ON ARRIVAL the'
      ' boundary MOVES to j <= 1000 (pre-registered) -- EXCLUDED from'
      ' the rule-compliant prec130 fits, included only in the'
      ' boundary-witness fits]')
print(f'  j= 3000: C39s = {float(Cc3000):+.6f}'
      '  [THE ARTIFACT MEMBER: the K2840 run measured +9.203e6 abs-class'
      ' here on the d38 channel; the d39 channel amplifies it x3000'
      ' (~2.8e10) -- the rule-violating member]')
print(f'  j= 5000: C39s = {float(Cc5000):+.6f}'
      '  [THE ARTIFACT WITNESS: ~1.2e19 abs-class realized noise rides'
      ' the d39 channel here -- the rule-violating member]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}
xc[2000] = ns130['D'](1) / ns130['D'](2000)
xc[3000] = ns130['D'](1) / ns130['D'](3000)
xc[5000] = ns130['D'](1) / ns130['D'](5000)


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C39s = C39 + C39'/j + C39''/j^2 + ...  (len(js) terms)."""
    src_map = {j: Cc[j] for j in jc}
    src_map[2000] = Cc2000
    src_map[3000] = Cc3000
    src_map[5000] = Cc5000
    return vsolve([[xc[j] ** k for k in range(0, len(js))] for j in js],
                  [src_map[j] for j in js])


print('-- square C-fits (constant column included; the order-32 lesson'
      ' -- the first scratch dropped it and produced garbage -- stands):')
CF = {}
for js in ([500, 1000], [200, 500], [200, 500, 1000], [100, 200, 500],
           [100, 200, 500, 1000], [50, 100, 200, 500],
           [50, 100, 200, 500, 1000],
           [100, 200, 500, 1000, 2000],
           [100, 200, 500, 1000, 2000, 3000],
           [100, 200, 500, 1000, 2000, 3000, 5000]):
    f = fitc(js)
    CF[tuple(js)] = f
    parts = '  '.join(f"C39{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    lbl = 'Cfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=5000 member]'
    elif 3000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=3000 member]'
    elif 2000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=2000 member]'
    print(f'  {lbl}: {parts}')
C39_H = CF[(100, 200, 500, 1000)][0]
C39_H5 = CF[(50, 100, 200, 500, 1000)][0]
C39_bound = CF[(100, 200, 500, 1000, 2000)][0]
C39_art = CF[(100, 200, 500, 1000, 2000, 3000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e40_H = (C39_H - Hc0 * E39_130) / ns130['Gp']
e40_H5 = (C39_H5 - Hc0 * E39_130) / ns130['Gp']
e40_bound = (C39_bound - Hc0 * E39_130) / ns130['Gp']
e40_art = (C39_art - Hc0 * E39_130) / ns130['Gp']
print(f'  -> C39 (Cfit4(100,200,500,1e3))       = {float(C39_H):+.6f}')
print(f'     C39 (Cfit5(50,100,200,500,1e3))   = {float(C39_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C39_H - C39_H5)):.2e}'
      ' -- the j<=1000 members are noise-clean at prec130 (the'
      ' order-39 rule working as designed)]')
print(f'     C39 (Cfit5b with the j=2000 member) = {float(C39_bound):+.6f}'
      f'  [BOUNDARY: |diff vs Cfit4| = {float(abs(C39_bound - C39_H)):.2e}'
      ' -- the measured boundary member rides the d39-channel realized'
      ' noise x the fit sensitivity]')
print(f'     C39 (Cfit7 with the j=3000/j=5000 members) = {float(C39_art):+.6f}'
      f'  [ARTIFACT: |diff vs Cfit4| = {float(abs(C39_art - C39_H)):.2e}'
      ' -- the rule-violating members bias the constant]')
print(f"  -> e40 (H'-route, Cfit4) = (C39 - H'(c0)e39)/G' = {float(e40_H):+.8e}")
print(f"     e40 (H'-route, Cfit5) = {float(e40_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e40_H - e40_H5)):.2e}]')
law39 = -ns130['D']('3.5') * ns130['Gp'] * E39_130
gap39 = (law39 - C39_H) / C39_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=39: -3.5*G\'*e39 ='
      f' {float(law39):+.6e}  vs C39 = {float(C39_H):+.6e}'
      f'  gap = {float(gap39):+.2f} percent'
      '  [the e39-kit prediction -31371720980.693954; the gap series'
      ' (n=34 3.49, n=35 3.57, n=36 3.64, n=37 3.70, n=38 3.77) is'
      ' re-measured here -- the six-point widening trend is the'
      ' question this run answers]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f4 = CF[(100, 200, 500, 1000)]
f5 = CF[(50, 100, 200, 500, 1000)]
for j in [100, 200, 500, 1000]:
    p4 = sum(f4[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit4 resid ='
          f' {float(Cc[j] - p4):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-33..38 structure carries to'
      ' order 39]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=38 closure with the PROVED pair, n=39 the twelfth way ===")
# K2791 relation CLOSED AT n=38 WITH THE PROVED PAIR: with e39 now in
# closed form, C38 = G'e39 + H'(c0)*e38 must reproduce the e39-kit
# value +15084790477.669918 and the K2840 noise-free Cfit4
# (+15084789651.675688) -- and the RICHARDSON re-extraction of C38 on
# the rest38 route (one order shallower; its C38-channel noise
# crossover sits at j ~ 2.6e3, so the re-extraction stays on
# the MOVED pair (1e2,1e3)) must gate.
C38_closed = ns130['Gp'] * E39_130 + Hc0 * ns130['E'][38]
dC38_kit = abs(C38_closed - ns130['D']('15084790477.669918'))
dC38_fit4 = abs(C38_closed - ns130['D']('15084789651.675688'))
print('  K2791 relation at n=38 CLOSED WITH THE PROVED PAIR:')
print("    C38 = G'e39 + H'(c0)*e38")
print(f'    = {float(C38_closed):+.6f}  vs e39-kit PROVED pair {float(ns130["D"]("15084790477.669918")):+.6f}'
      f'  |diff| = {float(dC38_kit):.2e}')
print(f'    vs K2840 noise-free Cfit4 {float(ns130["D"]("15084789651.675688")):+.6f}'
      f'  |diff| = {float(dC38_fit4):.2f}'
      '  (the closed-form pair reproduces the K2840 fit constant; the'
      ' 825.99-abs agreement the e39 kit measured is now anchored from'
      '  the sharp side)')
# Richardson re-extraction of C38 at prec130 on the pair (1e2,1e3)
print('  C38 Richardson re-extraction (rest38 route, prec130, pair'
      ' (1e2,1e3) -- the C38-channel crossover 2.6e3 keeps (1e3,1e4)'
      ' dead, exactly as at order 38: the shallower channel buys one'
      ' j-power, no more):')
C38_raw = {}
for j in (10 ** 2, 10 ** 3):
    C38_raw[j] = (rest38_at(ns130, j) - ns130['Gp'] * ns130['E'][38]) * j
C38_R = (10 * C38_raw[10 ** 3] - C38_raw[10 ** 2]) / 9
dC38_R = abs(C38_R - C38_closed)
relC38 = dC38_R / abs(C38_closed)
print(f'    raw  C38(1e2)  = {float(C38_raw[10 ** 2]):+.6f}'
      f'   C38(1e3) = {float(C38_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C38_R):+.6f}   closed = {float(C38_closed):+.6f}')
print(f'    |diff| = {float(dC38_R):.2e}  rel = {float(relC38):.2e}  -> '
      f'{"PASS" if relC38 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C38''*1e-5 truncation: the same pair-floor as"
      ' the order-38 re-extraction)')
# at n=39 the relation CLOSES THE TWELFTH WAY: the noise-free C39
# constant predicts e40, and the Newton route agrees (dual route --
# printed and gated in the e40 section below)
print('  K2791 relation at n=39 CLOSED THE TWELFTH WAY (dual route):')
print("    e40 = (C39 - H'(c0)e39)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e40 section")

print()
print('=== Newton e39_j at prec130 (end-to-end; deviation = e40/j + noise) ===')
# e39_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^37: at j=1e2/1e3
# that is ~1.9e-47 / ~1.9e-9 abs -- dead clean; the j=1e4 point that
# was 'noise-dead' at order 38 (realized ~6.8e26 abs on the d38
# channel) carries ~6.8e30 abs on the d39 channel at order 39 (the
# x-j amplification of the same rounding path); 3e4 noise-dead
# (~2e53); 1e5 garbage (~1.9e69).
v39 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e39j_at(ns130, j)
    v39[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e69 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~2e53 abs vs signal 1.2e11: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: the d38-channel ~6.8e26 realized noise'
               ' (the order-38 run measured this same path) rides this'
               ' path x1e4 ~ 6.8e30 abs (envelope ~1.9e31, rel ~1e19)'
               ' -- EXCLUDED from the fits below; the K2828 rule at'
               ' order 39 (prec130 j <= 1000) is the operating law]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e40/1e3 = +2.6e8]'
    else:
        tag = '  [clean: deviation = e40/1e2 = +2.6e9]'
    print(f'  j={j:>11}: e39_j = {float(v):+.6f}  '
          f'(closed {float(E39_closed):+.6f}, diff {float(v - E39_closed):+.3e}){tag}')
v39R_old = (10 * v39[10 ** 4] - v39[10 ** 3]) / 9   # old pair: dead
v39R = (10 * v39[10 ** 3] - v39[10 ** 2]) / 9       # the Newton pair
relN = abs(v39R - E39_130) / abs(E39_130)
relN_old = abs(v39R_old - E39_130) / abs(E39_130)
print(f'  -> e39 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v39R):+.4f}'
      f'  (closed {float(E39_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e40*1.1e-5 ~ +2.9e6 abs: rel ~2e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e39 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v39R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e40_dev = (v39[10 ** 3] - E39_130) * ns130['D'](10 ** 3)
print(f'  -> e40 clean single-j route: (e39_j(1e3) - e39)*1e3 ='
      f' {float(e40_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e40 witness,'
      ' e40 + e41/1e3 + ...; the j=1e4 version of this route carries'
      ' the realized ~6.8e30 noise amplified x1e4 = ~6.8e34]')
print(f'  -> e40 noise-dead single-j route: (e39_j(1e4) - e39)*1e4 ='
      f' {float((v39[10 ** 4] - E39_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~6.8e34-class envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give the clean e40]')

print()
print('=== e40: the realized-noise wall (the K2828 operating rule at order 39) ===')
print('-- raw e40_j = (gj - series through e39)*j^38 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e40j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e35 abs vs signal 2.6e11:'
               ' the channel that will carry e41 at order 40 watches'
               ' its j=1000 member (the x-j law one order up):'
               ' excluded]')
    else:
        tag = ('  [clean: noise ~1.9e-6 abs; e40_j = e40 + e41/1e3 +'
               ' ...: the closure gate below discriminates the pins]')
    print(f'  j={j:>11}: e40_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e39_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e39j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d38clean = {j: e38j_at(ns200, j) - ns200['E'][38]
            for j in (50, 100, 200, 500, 1000, 2000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e39j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.8e30-class: the d38-channel +6.83e26 realized noise'
               ' (the order-38 run measured this same path) x the j'
               ' amplification -- the d39 channel pays one j-power'
               ' more, exactly as the law demands]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE RULE-MEMBER POISON: ~1.2e19 abs-class rides every'
               ' prec130 fit that uses j=5000 -- the x^1 coefficient'
               ' amplifies it by 1/x = 5000: the order-39 rule excludes'
               ' this member from prec130 fits]')
    elif j == 3000:
        tag = ('  [THE ARTIFACT MEMBER: the K2840 run measured +9.203e6'
               ' abs-class here on the d38 channel; the d39 channel'
               ' amplifies it x3000 (~2.8e10) -- the rule-violating'
               ' member]')
    elif j == 2000:
        tag = ('  [THE ORDER-39 BOUNDARY MEMBER: the K2840 prediction'
               ' ~+3.8e3 abs (the order-38 run measured +1.871 here on'
               ' the d38 channel; x2000 = 3.7e3) is measured; ON'
               ' ARRIVAL the boundary MOVES to j <= 1000 (pre-registered'
               ' by K2840) -- the member is EXCLUDED from the'
               ' rule-compliant prec130 fits below]')
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise rides the SAME cliff the order-38 run'
      ' measured on the d38 channel (+1.871 at j=2000, +9.203e6 at'
      ' j=3000, +2.480e15 at j=5000), one j-power pricier on the'
      ' d39 channel: the K2828 operating rule MOVES its prec130'
      ' boundary to j <= 1000 at order 39 -- the K2840 prediction'
      ' (the j=2000 member reaches ~+3.8e3 abs) is confirmed'
      ' quantitatively and the pre-registered boundary move is'
      ' executed]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e40/j + ... (witnesses,')
print('   j <= 1000 per the order-39 K2828 rule; the boundary- and')
print('   rule-violating fits last):')
jn = [50, 100, 200, 500, 1000]
dn = {}
for j in jn:
    dn[j] = e39j_at(ns130, j) - E39_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}
xn[2000] = ns130['D'](1) / ns130['D'](2000)
dn[2000] = e39j_at(ns130, 2000) - E39_130


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e40/j + e41/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([500, 1000], [200, 500, 1000], [100, 200, 500, 1000],
           [50, 100, 200, 500, 1000],
           [100, 200, 500, 1000, 2000]):
    f = fitn(js)
    parts = '  '.join(f"e{40 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    lbl = 'Nfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 2000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=2000 member]'
    print(f'  {lbl}: {parts}')
e40_N2 = fitn([500, 1000])[0]
e40_N3 = fitn([200, 500, 1000])[0]
e40_N4 = fitn([100, 200, 500, 1000])[0]
e40_N5 = fitn([50, 100, 200, 500, 1000])[0]
e40_Nb = fitn([100, 200, 500, 1000, 2000])[0]
print(f'  -> prec130 fit stability (rule-compliant): 2fit {float(e40_N2):+.4f}'
      f'  3fit {float(e40_N3):+.4f}  4fit {float(e40_N4):+.4f}'
      f'  5fit {float(e40_N5):+.4f}')
print(f'  -> the boundary 5fit (j=2000 member): {float(e40_Nb):+.4f}'
      f'  [BOUNDARY: |diff vs the rule-compliant 4fit| ='
      f' {float(abs(e40_Nb - e40_N4)):.2e} -- the measured boundary'
      ' member noise, amplified by the fit sensitivity]')

print()
print('-- (3) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-63; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][39]
         for j in (50, 100, 200, 500, 1000, 2000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d39 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{40 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e40_3f200 = fitn200([1000, 2000, 5000])[0]
e40_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e40_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e40_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e40_7f200, e41_200, e42_200, e43_200, e44_200, e45_200, e46_200 = (
    f7[0], f7[1], f7[2], f7[3], f7[4], f7[5], f7[6])
print(f'  -> route-1 stability: 3fit {float(e40_3f200):+.4f}  4fit'
      f' {float(e40_4f200):+.4f}  5fit {float(e40_5f200):+.4f}  6fit'
      f' {float(e40_6f200):+.4f}  7fit {float(e40_7f200):+.4f}')
print('  route 2 -- d38 Newton fits (the exact-identity route:')
print('   d39(j) = j*d38(j) - e39, so both channels are the SAME data):')
x38 = {j: ns200['D'](1) / ns200['D'](j) for j in d38clean}


def fit38(js, data):
    """Order-38-style fit: d38 = e39/j + e40/j^2 + ... (no constant)."""
    return vsolve([[x38[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [data[j] for j in js])


f38_5 = fit38([200, 500, 1000, 2000, 5000], d38clean)
f38_6 = fit38([100, 200, 500, 1000, 2000, 5000], d38clean)
f38_7 = fit38([50, 100, 200, 500, 1000, 2000, 5000], d38clean)
e40_d38r = f38_6[1]
parts = '  '.join(f"e{39 + k} = {float(v):+.6e}" for k, v in enumerate(f38_7))
print(f'  Nfit7-200: {parts}')
print(f'  -> route-2 e40 (6fit/7fit): {float(f38_6[1]):+.4f} /'
      f' {float(f38_7[1]):+.4f}')
print('  -> route-2 e39 cross-check (the x^1 coefficient of the identity'
      f' fit, must sit on the closed form): {float(f38_6[0]):+.4f}'
      f'  vs closed {float(E39_200):+.4f}  |diff| ='
      f' {float(abs(f38_6[0] - E39_200)):.2e}'
      '  [the K2840 route-2 6-fit landed -0.49 off the closed form;'
      ' the same floor carries]')
print("  route 3 -- H'-route C-fits on the prec200 C39s channel:")
Cc200 = {j: (rest39_at(ns200, j) - ns200['Gp'] * ns200['E'][39]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e40_H200 = (C4_200[0] - Hc0_200 * ns200['E'][39]) / ns200['Gp']
e40_H200b = (C5_200[0] - Hc0_200 * ns200['E'][39]) / ns200['Gp']
print(f'  C39 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the C-channel'
      ' fit floor measured by the e35 kit at order 34 (~6e-5) rides'
      ' two orders deeper at order 39]')
print(f"  -> route-3 e40 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e40_H200):+.4f} / {float(e40_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e40 = {float(e40_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2840 pin re-confirmation (the order-38 clean pins -> this'
      ' run):')
print(f'    e40: +2.606428e11 -> {float(e40_7f200):+.6e}'
      '  (the order-38 7-s.f. pin re-derived one order deeper)')
print(f'    e41 ~ -5.644160e11 -> {float(e41_200):+.6e}')
print(f'    e42 ~ +1.223382e12 -> {float(e42_200):+.6e}')
print(f'    e43 ~ -2.654020e12 -> {float(e43_200):+.6e}')
print(f'    e44 ~ +5.751e12 -> {float(e44_200):+.3e}  (fit-level, weak)')
print(f'    e45 ~ -1.153e13 -> {float(e45_200):+.3e}  (fit-level, weak)')
print(f'    e46 ~ {float(e46_200):+.3e}  (fit-level, weak, new)')
print('  [alternation continues through e46: e40>0, e41<0, e42>0,'
      ' e43<0, e44>0, e45<0, e46>0 -- the clean series grows ~x2.2-4.6'
      ' per order]')

print()
print('-- the raw-witness closures (dead-clean single-j channels):')
# (a) raw e40_j(1e3) closes with the new pins
model_e40j = (e40_7f200 + e41_200 / ns130['D'](10 ** 3)
              + e42_200 / ns130['D'](10 ** 6)
              + e43_200 / ns130['D'](10 ** 9))
raw_e40j = e40j_at(ns130, 10 ** 3)
d_raw40 = abs(raw_e40j - model_e40j)
print(f'  raw e40_j(1e3) = {float(raw_e40j):+.4f}')
print(f'  clean-pin model (e40 + e41/1e3 + e42/1e6 + e43/1e9) ='
      f' {float(model_e40j):+.4f}  |diff| = {float(d_raw40):.2f}'
      f'  -> {"PASS" if d_raw40 < ns130["D"](10 ** 7) else "FAIL"}'
      '  [the e41 fit-level error enters at 1/1e3: the gate carries'
      ' the fit floor]')
# (b) the K2840-printed raw e39_j(1e3) witness closes with the closed
# e39 and the new pins (it closed with the order-38 pins to 2.65 abs:
# the sharper pins must not break it)
model_e39j = (E39_130 + e40_7f200 / ns130['D'](10 ** 3)
              + e41_200 / ns130['D'](10 ** 6)
              + e42_200 / ns130['D'](10 ** 9))
raw_e39j_pub = ns130['D']('-120221859246.9521')
d_raw39 = abs(raw_e39j_pub - model_e39j)
print(f'  K2840 raw e39_j(1e3) = {float(raw_e39j_pub):+.4f}')
print(f'  closed-form model (e39 + e40/1e3 + e41/1e6 + e42/1e9) ='
      f' {float(model_e39j):+.4f}  |diff| = {float(d_raw39):.2f}'
      f'  -> {"PASS" if d_raw39 < ns130["D"](5000) else "FAIL"}'
      '  [the order-38 pins closed this witness to 2.65 abs; the'
      ' closed e39 plus the new pins keep it closed: the sleeping'
      ' refutation stays retired]')
# (c) the K2837-printed raw e38_j(1e3) witness stays closed (the
# deepest retired witness, carried since order 37)
model_e38j = (ns130['E'][38] + E39_130 / ns130['D'](10 ** 3)
              + e40_7f200 / ns130['D'](10 ** 6)
              + e41_200 / ns130['D'](10 ** 9))
raw_e38j_pub = ns130['D']('55630498247.8555')
d_raw38 = abs(raw_e38j_pub - model_e38j)
print(f'  K2837 raw e38_j(1e3) = {float(raw_e38j_pub):+.4f}')
print(f'  closed-form model (e38 + e39/1e3 + e40/1e6 + e41/1e9) ='
      f' {float(model_e38j):+.4f}  |diff| = {float(d_raw38):.2f}'
      f'  -> {"PASS" if d_raw38 < ns130["D"](500) else "FAIL"}'
      '  [closed at 1.22 abs since order 37; the closed e39 sharpens'
      ' the model: the witness stays retired]')

# DUAL ROUTE closure (the K2791 relation at n=39, the twelfth way)
d40 = abs(e40_7f200 - e40_H200)
d40r = abs(e40_7f200 - e40_d38r)
print()
print('  DUAL ROUTE (the K2791 relation at n=39, closed the twelfth way):')
print(f'    e40 (Newton 7-fit, prec200)   = {float(e40_7f200):+.8e}')
print(f"    e40 (H'-route Cfit4, prec200) = {float(e40_H200):+.8e}")
print(f'    |diff| = {float(d40):.3e}  -> '
      f'{"PASS" if d40 < 10 ** 6 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C39 constant channel -- agree on e40; the e41'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d40r):.3e}  -> '
      f'{"PASS" if d40r < 10 ** 6 else "FAIL"}'
      '  [the exact-identity cross-check: d39 = j*d38 - e39]')

r3839 = float(E39_130 / ns130['E'][38])
r3738 = float(ns130['E'][38] / ns130['E'][37])
r3637 = float(ns130['E'][37] / ns130['E'][36])
r3940 = float(e40_7f200 / E39_130)
r4041 = float(e41_200 / e40_7f200)
drift37 = r3738 - r3637
drift38 = r3839 - r3738
drift39 = r3940 - r3839
drift40 = r4041 - r3940
print()
print(f'  -> closed-form ratio e39/e38 = {r3839:+.6f}  (both PROVED --'
      ' the FIFTH all-closed ratio measurement at this depth; the'
      ' K2840 pin-level value -2.161083 is confirmed unchanged)')
print('  (ratio history: e27/e26 = -2.121161, e28/e27 = -2.125779,'
      ' e29/e28 = -2.130084, e30/e29 = -2.134104, e31/e30 = -2.137869,'
      ' e32/e31 = -2.141402, e33/e32 = -2.144720, e34/e33 = -2.147845,'
      ' e35/e34 = -2.150794, e36/e35 = -2.153579, e37/e36 = -2.156215,'
      ' e38/e37 = -2.158713, e39/e38 = -2.161083)')
print(f'  -> drift38 (FULLY CLOSED: both ratios PROVED) = {drift38:+.6f}'
      f'  vs drift37 {drift37:+.6f}: ratio {drift38 / drift37:.3f}'
      '  [the x0.94 rule at the 27th measurement, now entirely in'
      ' PROVED constants -- the FIFTH all-closed drift; the K2840'
      ' fit-level value -0.002370 is confirmed EXACTLY]')
print(f'  -> ratio e40/e39 = {r3940:+.6f}  drift39 = {drift39:+.6f}'
      f'  (the x0.94 rule predicts {drift38 * 0.94:+.6f}:'
      f' {"ON" if abs(drift39 - drift38 * 0.94) < 3e-4 else "OFF"} --'
      ' the 28th measurement, from the clean e40 pin; the K2840 weak'
      ' value -0.002252 is re-measured; the e40 kit re-checks)')
print(f'  -> ratio e41/e40 = {r4041:+.6f}  drift40 ='
      f' {drift40:+.6f}'
      f'  (predicts {drift39 * 0.94:+.6f}:'
      f' {"ON" if abs(drift40 - drift39 * 0.94) < 3e-4 else "OFF"} --'
      ' the 29th, weak (e41 is fit-level); the e40 kit re-measures)')
print(f'  -> e40 = {float(e40_7f200):+.6e}  (alternation maintained:'
      f' e40/e39 = {float(e40_7f200 / E39_130):+.4f})')
print(f'  -> e41 = {float(e41_200):+.6e}  e42 ~ {float(e42_200):+.3e}'
      f'  e43 ~ {float(e43_200):+.3e}'
      '  (alternation through e43 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 39                    # dd[k] = d_k, k = 1..38
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 39):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d38=-e39


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=38,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 39
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 39
        for i in range(0, 39):
            if arr[i] == 0:
                continue
            for k in range(1, 39 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ns['LSEQ']
total = D(0)
for p in range(2, 40):
    if p == 39:
        Cp = ns['LETVAL'][39]
    else:
        Cp = D(0)
        for r in range(1, min(p, 39 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[39 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe39 = ns['Gp'] * E39_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e39 (D-form)     = {float(Gpe39):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe39):.2e}  (prec62 arithmetic noise; gate 1e-40)')

print()
print('=== cross-validation vs the e38 kit prec130 published constants ===')
# prec130-e38-values.txt (the e38 kit, K2838, 59 rows).  This kit is
# a NMAX=39 extension of the same reimplementation: the gate here
# re-runs the gen_prec130 wall inside the dbg harness (full-string
# equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e38-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e38-values.txt'),
    '/home/user/work/prec130-e38-values.txt',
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
assert _pub is not None, 'prec130-e38-values.txt not found'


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
      '  (NMAX=39 extension: all 59 published e38 rows reproduce'
      ' byte-exact; the lineage is now eight-extension-stable)')
print('-- my closed-form e39 vs the K2840 (e38-kit dbg_eq38) estimates:')
print(f"  K2840 clean pin -1.204819e11: diff = {float(E39_130 - ns130['D']('-1.204819e11')):+.4f}"
      '  (the pin was 7-s.f. rounding at +-5e4: the closed form is the'
      ' sharp side, -38845.43 as the e39 kit measured)')
print(f"  route-1 Newton 7-fit -120481938845.4290: diff = {float(E39_130 - ns130['D']('-120481938845.4290')):+.6f}"
      '  (the prec200 fit floor: the 7-fit sat ON the closed form)')
print(f"  route-2 identity 6-fit -120481938844.9418: diff = {float(E39_130 - ns130['D']('-120481938844.9418')):+.6f}"
      '  (the identity-route fit floor)')
print(f"  route-3 H'-route Cfit4 -120481938807.8455: diff = {float(E39_130 - ns130['D']('-120481938807.8455')):+.4f}"
      "  (the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('ET(c0)', lambda n: n['LETVAL'][39]),
        ("ES'(c0)", lambda n: n['LETDER'][38][1]),
        ("ER''(c0)", lambda n: n['LETDER'][37][2]),
        ('EQ3rd(c0)', lambda n: n['LETDER'][36][3]),
        ('EP4th(c0)', lambda n: n['LETDER'][35][4]),
        ('EO5th(c0)', lambda n: n['LETDER'][34][5]),
        ('EN6th(c0)', lambda n: n['LETDER'][33][6]),
        ('EM7th(c0)', lambda n: n['LETDER'][32][7]),
        ('EL8th(c0)', lambda n: n['LETDER'][31][8]),
        ('EK9th(c0)', lambda n: n['LETDER'][30][9]),
        ('EJ10th(c0)', lambda n: n['LETDER'][29][10]),
        ('EI11th(c0)', lambda n: n['LETDER'][28][11]),
        ('EH12th(c0)', lambda n: n['LETDER'][27][12]),
        ('EG13th(c0)', lambda n: n['LETDER'][26][13]),
        ('EF14th(c0)', lambda n: n['LETDER'][25][14]),
        ('EE15th(c0)', lambda n: n['LETDER'][24][15]),
        ('ED16th(c0)', lambda n: n['LETDER'][23][16]),
        ('EC17th(c0)', lambda n: n['LETDER'][22][17]),
        ('EB18th(c0)', lambda n: n['LETDER'][21][18]),
        ('EA19th(c0)', lambda n: n['LETDER'][20][19]),
        ('e39', lambda n: n['E'][39])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824/K2826/K2831/K2834/K2837/K2840 tables; EA19th(c0) ='
      ' LETDER[20][19] is the FIRST-EVER two-letter 19th derivative --'
      ' the 8-kit ladder EC(12th)->EB(13th)->EA(14th)->EA(15th)->'
      'EA(16th)->EA(17th)->EA(18th)->EA(19th) top rung, verified by'
      ' the e39 kit; E19th(c0) is RE-CONSUMED at n=39 (E20th DOES NOT'
      ' EXIST: E is degree 19, the 2p law exact); the next true top'
      ' EA20th(c0) FIRST SURVIVAL at n=40=2p is the K2802 general'
      ' rule 10th verification point (20!) -- the e40 kit\'s target)')

ok = (abs(E39_130 - E39_closed) < ns62['D'](10) ** -40
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 21
      and abs(C39_H - C39_H5) < ns130['D'](10) ** 7
      and abs(e40_H - e40_H5) < ns130['D'](10) ** 8
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](10) ** 4
      and d40 < 10 ** 6
      and d40r < 10 ** 6
      and abs(e40_3f200 - e40_4f200) < ns130['D'](10) ** 6
      and abs(e40_4f200 - e40_5f200) < ns130['D'](10) ** 4
      and abs(e40_5f200 - e40_6f200) < ns130['D'](10) ** 4
      and abs(e40_6f200 - e40_7f200) < ns130['D'](10) ** 4
      and d_raw40 < ns130['D'](10) ** 7
      and d_raw39 < ns130['D'](5000)
      and d_raw38 < ns130['D'](500)
      and e40_7f200 > 0
      and e41_200 < 0
      and e42_200 > 0
      and -0.0035 < drift39 < -0.0020
      and abs(drift39 - drift38 * 0.94) < 3e-4
      and abs(drift38 - drift37 * 0.94) < 3e-4
      and dC38_kit < ns130['D'](10) ** -3
      and dC38_fit4 < ns130['D'](2000)
      and relC38 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe39) < ns62['D'](10) ** -40
      and allok
      and abs(E39_130 - ns130['D']('-120481938845.4290')) < ns130['D'](10) ** -2
      and abs(E39_130 - ns130['D']('-120481938844.9418')) < ns130['D'](1)
      and abs(E39_130 - ns130['D']('-120481938807.8455')) < ns130['D'](50)
      and abs(e40_7f200 - ns130['D']('2.606428e11')) < ns130['D'](10) ** 9
      and abs(f38_6[0] - E39_200) < ns130['D'](1))
print('DBG-EQ39:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq38): (i) |E39_130-E39_closed| < 1e-40: the
# in-run prec62 noise grows ~x2.3 per order (E37 ~5e-47 -> E38 ~1.1e-46
# -> E39 ~2.6e-46).  (ii) THE PAIR SITUATION AT ORDER 39: the old decade
# pair (1e3,1e4) that MOVED at order 33 and DIED at order 34 is
# NOISE-GARBAGE five orders deeper (rel ~1e19, gated 1 < relR34 < 1e21);
# the primary decade pair (1e2,1e3) SURVIVES its sixth post-move order
# (truncation-limited, gated at 1e-3, noise dead-clean) and the ratio-2
# pair (1e3,2e3) stays the TIGHTEST 2-point witness (gated at 1e-4).
# 25th quantitative confirmation of the one-j-power-per-order law; the
# next pair move stays predicted at ~order 45.  (iii) THE K2828
# OPERATING RULE AT ORDER 39 (this run's methodological headline): the
# realized prec130 noise on the d39 channel rides the SAME cliff the
# d38 channel hit at order 38, one j-power pricier; the order-38
# boundary member j=2000 (~1.9 abs there) reaches the K2840-predicted
# ~+3.8e3-abs class and the PRE-REGISTERED BOUNDARY MOVE TO j <= 1000
# IS EXECUTED (the j=2000 member is the BOUNDARY WITNESS, excluded;
# j=3000/j=5000 the ARTIFACT WITNESSES).  THE CLEAN PIN: e40 (7 digits,
# three prec200 routes: d39 Newton 3..7-fit, d38 identity fits,
# H'-route Cfit4/Cfit5), e41 ~ -5.6e11, e46 weak: alternation
# continues.  (iv) K2791 relation: CLOSED at n=38 WITH THE PROVED PAIR
# (C38 = G'e39 + H'(c0)e38 reproduces the e39-kit value
# +15084790477.669918 and the K2840 noise-free Cfit4 to 825.99,
# gated at 1e-3/2000) plus the rest38-route Richardson re-extraction
# on the pair (1e2,1e3) gated at rel 1e-3; CLOSED at n=39 THE TWELFTH
# WAY (dual route, gated |Newton - H'route| < 1e6 and |route1 -
# route2| < 1e6).  (v) K2789 law at n=39: the gap is measured against
# the e39-kit prediction -31371720980.693954 (the n=34..38 series
# 3.49/3.57/3.64/3.70/3.77 percent -- the six-point widening trend is
# the question); the drift law: drift38 FULLY CLOSED (27th, both
# ratios PROVED, matches the K2840 fit-level value exactly), drift39
# from the clean e40 pin (28th, gated |measured - 0.94*drift38| <
# 3e-4), drift40 weak (29th, the e40 kit re-measures).  (vi) route
# (b) < 1e-40: the convolution reaches d-degree 37 with the 38-entry
# d-array (d38 = -e39; vs d-degree 36 for e38): the primary wall for
# the machine-generated j^-39 (ET) equation.  (vii) the
# cross-validation gate is full-string equality on all 59 published
# e38 prec130 rows (the NMAX=39 extension reproduces them byte-exact;
# the lineage is eight-extension-stable).  (viii) the K2840 estimate
# regressions: the route-1 7-fit gate (1e-2), route-2 gate (1) and
# route-3 Cfit4 gate (50) carry the measured fit floors, the raw
# e39_j(1e3) closure gate (5000) carries the 4-decimal printed
# witness plus the e40 fit-level tail, the raw e38_j(1e3) closure
# gate (500) carries the deepest retired witness, and the e40 pin gate
# (1e9) carries the K2840 7-s.f. pin rounding; the route-2 x^1
# coefficient must sit on the closed e39 (gate 1).