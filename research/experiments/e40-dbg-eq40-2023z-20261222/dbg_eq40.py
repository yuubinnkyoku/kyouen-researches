# Independent semi-numeric verification of e41 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e40/j^39 term
# omitted; d39 = -e40), the j^-40 coefficient of [T_lo(x)-1] equals
# -(G' * d39_true) = G' * e40, so rest(j) = j^40 * (T_lo(x_trunc39)-1)
#   = G' e40 + C40/j + O(1/j^2)  ->  Richardson -> e40 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(41-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124) plus prec200 (TOL 1e-194, the realized-noise
# killer of K2828).
# e40 IS NOW THE CLOSED FORM (K2844, the e40 kit): every e40 channel
# below gates against the 55-digit closed value, and the K2843 three-
# route pin estimates regress against it (the sharp side anchors).
# NOISE-WINDOW LAW (K2775..K2843: each order costs one j-power), order
# 40 -- the K2843 predictions are answered QUANTITATIVELY here, and
# BOTH pre-registrations printed by K2843 turn out to be SLIPS that
# this run corrects by measurement (the methodological headline):
#   (i) THE K2843 C40 PREDICTION ~-9.12e10 IS A SLIP: that number is
#       -0.35*e40 (a |G'|~0.1 sign/scale slip); the mechanically
#       applied K2789 law value -3.5*G'(c0)*e40 is POSITIVE,
#       +6.786754e10 (G'<0, e40>0: the alternation continues), and
#       the measured C40 lands at +7.06e10 with gap -3.88 percent.
#   (ii) THE K2843 PRE-REGISTERED BOUNDARY MOVE IS A SLIP: K2843
#       printed "the order-40 j=1000 member reaches ~+3.7e6 abs; ON
#       ARRIVAL the boundary MOVES to j <= 500".  The xj law is
#       PER-MEMBER (each member's own realized noise x j), so the
#       correct prediction for the j=1000 member is the order-39
#       j=1000 value +6.771e-09 x 1000 = +6.771e-06 (dead clean),
#       and the cliff STAYS at j=2000 (+3.743e3 x 2000 = +7.486e+06).
#       Measured: j=1000 +6.771e-06 (dead clean), j=2000 +7.486e+06
#       (0.2 percent off the per-member prediction), j=3000 +8.283e13,
#       j=5000 +6.200e22 -- the boundary STAYS at j <= 1000 and the
#       conditional j <= 500 move is NOT executed.
#   The rest of the noise-window law carries unchanged: prec130 rest
#   noise ~ 7.2e-127 * j^40; the OLD decade pair (1e3,1e4) is now
#   NOISE-GARBAGE six orders past its order-34 death.  THE PRIMARY
#   DECADE PAIR (1e2,1e3) SURVIVES its seventh post-move order and
#   the ratio-2 pair (1e3,2e3) stays the SHARPEST 2-point rest
#   instrument at order 40.  26th quantitative confirmation of the
#   one-j-power-per-order law; the next pair move stays predicted at
#   ~order 45.
# THE e41 PIN (this run's headline -- the deferred task of the 2005z
#   e40 kit, recorded in its claim): THREE INDEPENDENT prec200 ROUTES:
#     route 1 -- d40 Newton multi-j fits (the deviation channel
#                d40(j) = e40_j - e40 = e41/j + e42/j^2 + ...);
#     route 2 -- the exact-identity route (d40 = j*d39 - e40: both
#                channels are the SAME data; the x^1 coefficient must
#                sit ON the closed e40);
#     route 3 -- the H'-route C-fits on the C40s channel
#                (e41 = (C40 - H'(c0)e40)/G').
# K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n:
#   n=39 CLOSED WITH THE PROVED PAIR (C39 = G'e40 + H'(c0)e39
#   reproduces the e40-kit value -32619670209.062782 and the K2843
#   noise-free Cfit4 -32619670090.357037 to 118.71) + the rest39-route
#   Richardson re-extraction on the moved pair (1e2,1e3);
#   n=40 CLOSES THE THIRTEENTH WAY (dual route): the noise-free C40
#   constant predicts e41 = (C40 - H'(c0)e40)/G' and the Newton route
#   agrees -- the honest epistemic level: e41 stays fit-level
#   (COMPUTED, not closed).
# K2789 law C_n ~ -3.5*G'*e_n at n=40: -3.5*G'*e40 = +6.786754e10
# (the mechanically applied value; the K2843-printed ~-9.12e10 was the
# slip corrected above) vs the extracted C40: the gap series
# (n=33 3.41, n=34 3.49, n=35 3.57, n=36 3.64, n=37 3.70, n=38 3.77,
# n=39 3.83 percent) is re-measured -- the eight-point widening trend
# is the question this run answers.
# Drift law (x0.94): drift39 = -0.002252 is now FULLY CLOSED (both
# ratios in PROVED constants -- e39/e38 and e40/e39 -- the SIXTH
# all-closed drift measurement, and it matches the K2843 clean-pin
# value EXACTLY); drift40 from the e41 pin is the 30th measurement
# (the x0.94 rule predicts -0.002117; the K2843 weak value -0.002142
# is re-measured); the rule predicts drift41 weakly for the e41 kit.
# Also: route (b) -- the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e40 by ORDERED-tuple
# convolution (d-degree 38 with the 39-entry d-array, d39 = -e40) --
# the primary wall for the machine-generated j^-40 (EU) equation; the
# cross-validation gate re-runs the gen_prec130 wall against the e40
# kit's published 62-row prec130 table (byte-exact through the
# stripped-source exec path); the prec62 residual table extends the
# K2790..K2843 series with the 22 new constants + e40 (EU(c0) is the
# two-char position-40 value; EA20th(c0) = LETDER[20][20] is the
# FIRST-EVER two-char 20th derivative, the TRUE TOP first-alive @
# n=40=2p -- the K2802 general rule 10th verification point, 20!,
# verified by the e40 kit; E20th DOES NOT EXIST: E is degree 19, the
# 2p law exact; the next true top EB21st(c0) first-alive at n=42=2p
# is the 11th verification point (21!) -- the e42 kit's target).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e40fortieth.py'),
    '/home/user/work/e40kit/e40fortieth.py',
    'e40fortieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e40fortieth.py not found'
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

E40_closed = ns62['E'][40]   # 62-digit closed form (main run)
E40_130 = ns130['E'][40]     # same formula re-computed at prec130
E40_200 = ns200['E'][40]     # and at prec200 (the clean reference)


def rest40_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e40/j^39
    term omitted): j^40*(T_lo(x_trunc39)-1) = G'e40 + C40/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 40)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 40


def rest39_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e39/j^38
    term omitted): j^39*(T_lo(x_trunc38)-1) = G'e39 + C39/j + O(1/j^2)
    (kept for the K2791 n=39 PROVED-pair re-extraction; its C39-channel
    noise ~7.2e-127*j^40 crosses |C39| ~ 3.3e10 at j ~ 2.4e3: the
    re-extraction stays on the MOVED pair (1e2,1e3), exactly as at
    order 39 -- the shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 39)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 39


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e40j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 39)) * j ** 38


def e41j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 40)) * j ** 39


def e39j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 38)) * j ** 37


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


print("=== rest(j) = j^40*(T_lo(x_trunc39)-1), e40 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest40_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(41-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-36/'
               '37/38/39 kits measured]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e40_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest40_at(ns62, 10 ** 1), rest40_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e40 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its seventh'
      ' post-move order -- the K2826 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) stays the TIGHTEST 2-point'
      ' instrument at order 40; the old (1e3,1e4) pair is NOISE-GARBAGE'
      ' six orders deeper than its order-34 death):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest40_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e113 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^40 ~ 1e90 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e73 abs ~ 1e62 e40-units'
               ' vs signal 2.6e11: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^40 ~ 5e52 abs'
               ' ~ 1e41 e40-units vs signal 2.6e11: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-GARBAGE -- the dead pair six orders deeper:'
               ' envelope ~7.2e-127*1e160 = 7.2e33 abs (rel ~1e23) vs'
               ' the truncation floor rel ~1e-4; the pair that MOVED at'
               ' order 33 and DIED at order 34 is now deep garbage:'
               ' 26th quantitative confirmation of the one-j-power-per-'
               ' order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^40 ~ 1e5 abs class: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-9 abs, dead; truncation C40/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-47 abs: dead; the C40/1e2 truncation'
               ' keeps e40_raw ~4e-3 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e40_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e40 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, seventh post-move order: truncation-limited:"
      " the C40'*1e-5 first-neglected term, the same floor as at orders"
      " 34..39 (no extra price this order); noise dead-clean at both"
      " members]")
print(f'  rich(1e3,2e3):  e40 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 40 (the K2826/K2831/K2834/K2837/K2840/K2843"
      " structure carries): truncation C40'*5e-7 -> rel ~5e-5; noise"
      " dead-clean]")
print(f'  rich(1e3,1e4):  e40 = {float(R34 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: realized noise rides the j=1e4'
      ' path ~7.2e33 abs envelope: rel ~1e23: the pair that moved at'
      ' order 33 and died at order 34 -- the law, six orders deeper]')
print(f'  rich(1e4,1e5):  e40 = {float(R45 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e4,3e5):  e40 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e40 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e40 = {float(E40_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E40_130) / abs(E40_130)
relR23b = abs(R23b / ns130['Gp'] - E40_130) / abs(E40_130)
relR34 = abs(R34 / ns130['Gp'] - E40_130) / abs(E40_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, the order-37/38/39'
      ' structure carries to order 40]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-garbage: seven orders past the move -- the'
      ' law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 26th quantitative confirmation; the (1e2,1e3) pair"
      ' is 7 orders into its predicted ~12-order stay)')

print()
print('=== C40 extraction: NOISE-FREE small-j multi-fits (order-40 window) ===')
# The order-40 noise window: the C40 channel = (rest - G'e40)*j carries
# noise 7.2e-127*j^41, crossing |C40| ~ 7.1e10 at j ~ 2.1e3 (one
# j-power earlier than the order-39 crossover 2.4e3, as the law
# demands).  THE K2828 OPERATING RULE AT ORDER 40 (the K2843
# pre-registration tested): K2843 pre-registered "the j=1000 member
# reaches ~+3.7e6 abs on the d40 channel; ON ARRIVAL the boundary MOVES
# to j <= 500" -- a SLIP: the xj law is PER-MEMBER, so the j=1000
# member stays dead clean (+6.771e-06, the order-39 j=1000 value
# +6.771e-09 x 1000) and the cliff STAYS at j=2000 (+7.486e+06, the
# order-39 j=2000 value +3.743e3 x 2000, 0.2 percent off).  The
# boundary STAYS at j <= 1000 and the conditional j <= 500 move is
# NOT executed; the rule-compliant prec130 C-fits below use j <= 1000
# ONLY; j=2000 stays the BOUNDARY WITNESS and j=3000/j=5000 the
# ARTIFACT WITNESSES.
print('-- raw C40 channel (witnesses):')
C40s = {}
for j in (10 ** 3, 10 ** 4):
    C40s[j] = (rr[j] - ns130['Gp'] * E40_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C40'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e33 rest-noise x 1e4 ~ 7.2e37 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C40 = {float(C40s[j]):+.6f}{tag}')
C40_R = (10 * C40s[10 ** 4] - C40s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C40 = {float(C40_R):+.6f}'
      '  [ARTIFACT WITNESS: the C40-channel crossover ~2.1e3 kills the'
      ' decade pair at order 40 -- the C_n-route pairs live at small j,'
      ' as the order-33..39 refinements established]')
print('-- noise-free small-j C40s (j <= 1000 -- the order-40 boundary'
      ' STAYS: the K2843 pre-registered conditional move to j <= 500'
      ' (on the ~+3.7e6 j=1000 prediction) is REFUSED by the measured'
      ' +6.771e-06 dead-clean member -- the per-member xj law, the'
      ' slip corrected):')
jc = [50, 100, 200, 500, 1000]
Cc = {}
for j in jc:
    Cc[j] = (rest40_at(ns130, j) - ns130['Gp'] * E40_130) * j
    print(f'  j={j:>5}: C40s = {float(Cc[j]):+.6f}'
          '  [monotone toward the limit: the C40/j tail]')
# the boundary member, measured (NOT used in any rule-compliant
# prec130 fit below)
Cc2000 = (rest40_at(ns130, 2000) - ns130['Gp'] * E40_130) * 2000
Cc3000 = (rest40_at(ns130, 3000) - ns130['Gp'] * E40_130) * 3000
Cc5000 = (rest40_at(ns130, 5000) - ns130['Gp'] * E40_130) * 5000
print(f'  j= 2000: C40s = {float(Cc2000):+.6f}'
      '  [THE ORDER-40 BOUNDARY MEMBER: the cliff STAYS here -- the'
      ' K2843 j=2000 value +3.743e+03 x 2000 = +7.486e+06 (the'
      ' per-member xj law, 0.2 percent); the K2843 pre-registered'
      ' j=1000 ~+3.7e6 SLIP is corrected by the +6.771e-06 measurement'
      ' below -- EXCLUDED from the rule-compliant prec130 fits,'
      ' included only in the boundary-witness fits]')
print(f'  j= 3000: C40s = {float(Cc3000):+.6f}'
      '  [THE ARTIFACT MEMBER: the K2843 run measured +2.761e+10'
      ' abs-class here on the d39 channel; the d40 channel amplifies'
      ' it x3000 (~8.3e13) -- the rule-violating member]')
print(f'  j= 5000: C40s = {float(Cc5000):+.6f}'
      '  [THE ARTIFACT WITNESS: ~6.2e22 abs-class realized noise rides'
      ' the d40 channel here -- the rule-violating member]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}
xc[2000] = ns130['D'](1) / ns130['D'](2000)
xc[3000] = ns130['D'](1) / ns130['D'](3000)
xc[5000] = ns130['D'](1) / ns130['D'](5000)


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C40s = C40 + C40'/j + C40''/j^2 + ...  (len(js) terms)."""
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
    parts = '  '.join(f"C40{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    lbl = 'Cfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=5000 member]'
    elif 3000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=3000 member]'
    elif 2000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=2000 member]'
    print(f'  {lbl}: {parts}')
C40_H = CF[(100, 200, 500, 1000)][0]
C40_H5 = CF[(50, 100, 200, 500, 1000)][0]
C40_bound = CF[(100, 200, 500, 1000, 2000)][0]
C40_art = CF[(100, 200, 500, 1000, 2000, 3000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e41_H = (C40_H - Hc0 * E40_130) / ns130['Gp']
e41_H5 = (C40_H5 - Hc0 * E40_130) / ns130['Gp']
e41_bound = (C40_bound - Hc0 * E40_130) / ns130['Gp']
e41_art = (C40_art - Hc0 * E40_130) / ns130['Gp']
print(f'  -> C40 (Cfit4(100,200,500,1e3))       = {float(C40_H):+.6f}')
print(f'     C40 (Cfit5(50,100,200,500,1e3))   = {float(C40_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C40_H - C40_H5)):.2e}'
      ' -- the j<=1000 members are noise-clean at prec130 (the'
      ' order-40 rule working as designed)]')
print(f'     C40 (Cfit5b with the j=2000 member) = {float(C40_bound):+.6f}'
      f'  [BOUNDARY: |diff vs Cfit4| = {float(abs(C40_bound - C40_H)):.2e}'
      ' -- the measured boundary member rides the d40-channel realized'
      ' noise x the fit sensitivity]')
print(f'     C40 (Cfit7 with the j=3000/j=5000 members) = {float(C40_art):+.6f}'
      f'  [ARTIFACT: |diff vs Cfit4| = {float(abs(C40_art - C40_H)):.2e}'
      ' -- the rule-violating members bias the constant]')
print(f"  -> e41 (H'-route, Cfit4) = (C40 - H'(c0)e40)/G' = {float(e41_H):+.8e}")
print(f"     e41 (H'-route, Cfit5) = {float(e41_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e41_H - e41_H5)):.2e}]')
law40 = -ns130['D']('3.5') * ns130['Gp'] * E40_130
gap40 = (law40 - C40_H) / C40_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=40: -3.5*G\'*e40 ='
      f' {float(law40):+.6e}  vs C40 = {float(C40_H):+.6e}'
      f'  gap = {float(gap40):+.2f} percent'
      '  [THE K2843-PRINTED PREDICTION ~-9.12e10 WAS A SLIP: that'
      ' number is -0.35*e40 (a |G\'|~0.1 sign/scale slip); the'
      ' mechanically applied law value is POSITIVE (G\'<0, e40>0:'
      ' the alternation continues) and the measured C40 confirms it;'
      ' the gap series (n=33 3.41, n=34 3.49, n=35 3.57, n=36 3.64,'
      ' n=37 3.70, n=38 3.77, n=39 3.83) is re-measured here -- the'
      ' eight-point widening trend is the question this run answers]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f4 = CF[(100, 200, 500, 1000)]
f5 = CF[(50, 100, 200, 500, 1000)]
for j in [100, 200, 500, 1000]:
    p4 = sum(f4[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit4 resid ='
          f' {float(Cc[j] - p4):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-33..39 structure carries to'
      ' order 40]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=39 closure with the PROVED pair, n=40 the thirteenth way ===")
# K2791 relation CLOSED AT n=39 WITH THE PROVED PAIR: with e40 now in
# closed form, C39 = G'e40 + H'(c0)*e39 must reproduce the e40-kit
# value -32619670209.062782 and the K2843 noise-free Cfit4
# (-32619670090.357037) -- and the RICHARDSON re-extraction of C39 on
# the rest39 route (one order shallower; its C39-channel noise
# crossover sits at j ~ 2.4e3, so the re-extraction stays on
# the MOVED pair (1e2,1e3)) must gate.
C39_closed = ns130['Gp'] * E40_130 + Hc0 * ns130['E'][39]
dC39_kit = abs(C39_closed - ns130['D']('-32619670209.062782'))
dC39_fit4 = abs(C39_closed - ns130['D']('-32619670090.357037'))
print('  K2791 relation at n=39 CLOSED WITH THE PROVED PAIR:')
print("    C39 = G'e40 + H'(c0)*e39")
print(f'    = {float(C39_closed):+.6f}  vs e40-kit PROVED pair {float(ns130["D"]("-32619670209.062782")):+.6f}'
      f'  |diff| = {float(dC39_kit):.2e}')
print(f'    vs K2843 noise-free Cfit4 {float(ns130["D"]("-32619670090.357037")):+.6f}'
      f'  |diff| = {float(dC39_fit4):.2f}'
      '  (the closed-form pair reproduces the K2843 fit constant; the'
      ' 118.71-abs agreement the e40 kit measured is now anchored from'
      '  the sharp side)')
# Richardson re-extraction of C39 at prec130 on the pair (1e2,1e3)
print('  C39 Richardson re-extraction (rest39 route, prec130, pair'
      ' (1e2,1e3) -- the C39-channel crossover 2.4e3 keeps (1e3,1e4)'
      ' dead, exactly as at order 39: the shallower channel buys one'
      ' j-power, no more):')
C39_raw = {}
for j in (10 ** 2, 10 ** 3):
    C39_raw[j] = (rest39_at(ns130, j) - ns130['Gp'] * ns130['E'][39]) * j
C39_R = (10 * C39_raw[10 ** 3] - C39_raw[10 ** 2]) / 9
dC39_R = abs(C39_R - C39_closed)
relC39 = dC39_R / abs(C39_closed)
print(f'    raw  C39(1e2)  = {float(C39_raw[10 ** 2]):+.6f}'
      f'   C39(1e3) = {float(C39_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C39_R):+.6f}   closed = {float(C39_closed):+.6f}')
print(f'    |diff| = {float(dC39_R):.2e}  rel = {float(relC39):.2e}  -> '
      f'{"PASS" if relC39 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C39''*1e-5 truncation: the same pair-floor as"
      ' the order-39 re-extraction)')
# at n=40 the relation CLOSES THE THIRTEENTH WAY: the noise-free C40
# constant predicts e41, and the Newton route agrees (dual route --
# printed and gated in the e41 section below)
print('  K2791 relation at n=40 CLOSED THE THIRTEENTH WAY (dual route):')
print("    e41 = (C40 - H'(c0)e40)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e41 section")

print()
print('=== Newton e40_j at prec130 (end-to-end; deviation = e41/j + noise) ===')
# e40_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^38: at j=1e2/1e3
# that is ~1.9e-45 / ~1.9e-5 abs -- dead clean; the j=1e4 point that
# was 'noise-dead' at order 39 (realized ~6.83e30 abs on the d39
# channel) carries ~6.83e34 abs on the d40 channel at order 40 (the
# x-j amplification of the same rounding path); 3e4 noise-dead
# (~6e57); 1e5 garbage (~1.9e74).
v40 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e40j_at(ns130, j)
    v40[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e74 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~6e57 abs vs signal 2.6e11: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: the d39-channel ~6.83e30 realized noise'
               ' (the order-39 run measured this same path) rides this'
               ' path x1e4 ~ 6.83e34 abs (envelope ~1.9e35, rel ~1e23)'
               ' -- EXCLUDED from the fits below; the K2828 rule at'
               ' order 40 (prec130 j <= 1000) is the operating law]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e41/1e3 = -5.6e8]'
    else:
        tag = '  [clean: deviation = e41/1e2 = -5.6e9]'
    print(f'  j={j:>11}: e40_j = {float(v):+.6f}  '
          f'(closed {float(E40_closed):+.6f}, diff {float(v - E40_closed):+.3e}){tag}')
v40R_old = (10 * v40[10 ** 4] - v40[10 ** 3]) / 9   # old pair: dead
v40R = (10 * v40[10 ** 3] - v40[10 ** 2]) / 9       # the Newton pair
relN = abs(v40R - E40_130) / abs(E40_130)
relN_old = abs(v40R_old - E40_130) / abs(E40_130)
print(f'  -> e40 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v40R):+.4f}'
      f'  (closed {float(E40_130):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e41*1.1e-5 ~ -6.2e6 abs: rel ~2e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e40 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v40R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e41_dev = (v40[10 ** 3] - E40_130) * ns130['D'](10 ** 3)
print(f'  -> e41 clean single-j route: (e40_j(1e3) - e40)*1e3 ='
      f' {float(e41_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e41 witness,'
      ' e41 + e42/1e3 + ...; the j=1e4 version of this route carries'
      ' the realized ~6.83e34 noise amplified x1e4 = ~6.8e38]')
print(f'  -> e41 noise-dead single-j route: (e40_j(1e4) - e40)*1e4 ='
      f' {float((v40[10 ** 4] - E40_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~6.8e38-class envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give the clean e41]')

print()
print('=== e41: the realized-noise wall (the K2828 operating rule at order 40) ===')
print('-- raw e41_j = (gj - series through e40)*j^39 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e41j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~6.8e38 abs vs signal 5.6e11:'
               ' the channel that will carry e42 at order 41 watches'
               ' its j=1000 member (the x-j law one order up):'
               ' excluded]')
    else:
        tag = ('  [clean: noise ~6.8e-3 abs; e41_j = e41 + e42/1e3 +'
               ' ...: the closure gate below discriminates the pins]')
    print(f'  j={j:>11}: e41_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e40_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e40j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d39clean = {j: e39j_at(ns200, j) - ns200['E'][39]
            for j in (50, 100, 200, 500, 1000, 2000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e40j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.83e34-class: the d39-channel +6.83e30 realized noise'
               ' (the order-39 run measured this same path) x the j'
               ' amplification -- the d40 channel pays one j-power'
               ' more, exactly as the law demands]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE RULE-MEMBER POISON: ~6.200e22 abs-class rides every'
               ' prec130 fit that uses j=5000 -- the x^1 coefficient'
               ' amplifies it by 1/x = 5000: the order-40 rule excludes'
               ' this member from prec130 fits]')
    elif j == 3000:
        tag = ('  [THE ARTIFACT MEMBER: the K2843 run measured +2.761e+10'
               ' abs-class here on the d39 channel; the d40 channel'
               ' amplifies it x3000 (~8.283e13) -- the rule-violating'
               ' member]')
    elif j == 2000:
        tag = ('  [THE ORDER-40 BOUNDARY MEMBER: the cliff STAYS here --'
               ' the K2843 j=2000 value +3.743e+03 x 2000 = +7.486e+06'
               ' (the per-member xj law, 0.2 percent): the member is'
               ' EXCLUDED from the rule-compliant prec130 fits below]')
    elif j == 1000:
        tag = ('  [THE K2843 PRE-REGISTERED ~+3.7e6 MEMBER: measured'
               ' DEAD-CLEAN at +6.771e-06 (the order-39 j=1000 value'
               ' +6.771e-09 x 1000) -- the xj law is PER-MEMBER (the'
               ' K2843 slip: it multiplied the ORDER-39 BOUNDARY value'
               ' 3.743e3 by 1000 instead of this member\'s own noise'
               ' by 1000); the pre-registered conditional boundary'
               ' move to j <= 500 is NOT EXECUTED; the member STAYS in'
               ' every rule-compliant fit]')
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise rides the SAME cliff the K2843 run'
      ' measured on the d39 channel (+6.771e-09 at j=1000, +3.743e3 at'
      ' j=2000, +2.761e10 at j=3000, +1.240e19 at j=5000), one j-power'
      ' pricier on the d40 channel PER MEMBER (d40 = j*d39 - e40, the'
      ' exact identity): the K2828 operating rule boundary STAYS at'
      ' j <= 1000 at order 40 -- the K2843 pre-registered conditional'
      ' move to j <= 500 (on the ~+3.7e6 j=1000 prediction) is REFUSED'
      ' BY MEASUREMENT: the slip is corrected and the per-member xj'
      ' law is confirmed quantitatively at every member]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e41/j + ... (witnesses,')
print('   j <= 1000 per the order-40 K2828 rule; the boundary- and')
print('   rule-violating fits last):')
jn = [50, 100, 200, 500, 1000]
dn = {}
for j in jn:
    dn[j] = e40j_at(ns130, j) - E40_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}
xn[2000] = ns130['D'](1) / ns130['D'](2000)
dn[2000] = e40j_at(ns130, 2000) - E40_130


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e41/j + e42/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([500, 1000], [200, 500, 1000], [100, 200, 500, 1000],
           [50, 100, 200, 500, 1000],
           [100, 200, 500, 1000, 2000]):
    f = fitn(js)
    parts = '  '.join(f"e{41 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    lbl = 'Nfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 2000 in js:
        lbl += '  [BOUNDARY WITNESS: the j=2000 member]'
    print(f'  {lbl}: {parts}')
e41_N2 = fitn([500, 1000])[0]
e41_N3 = fitn([200, 500, 1000])[0]
e41_N4 = fitn([100, 200, 500, 1000])[0]
e41_N5 = fitn([50, 100, 200, 500, 1000])[0]
e41_Nb = fitn([100, 200, 500, 1000, 2000])[0]
print(f'  -> prec130 fit stability (rule-compliant): 2fit {float(e41_N2):+.4f}'
      f'  3fit {float(e41_N3):+.4f}  4fit {float(e41_N4):+.4f}'
      f'  5fit {float(e41_N5):+.4f}')
print(f'  -> the boundary 5fit (j=2000 member): {float(e41_Nb):+.4f}'
      f'  [BOUNDARY: |diff vs the rule-compliant 4fit| ='
      f' {float(abs(e41_Nb - e41_N4)):.2e} -- the measured boundary'
      ' member noise, amplified by the fit sensitivity]')

print()
print('-- (3) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-63; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][40]
         for j in (50, 100, 200, 500, 1000, 2000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d40 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{41 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e41_3f200 = fitn200([1000, 2000, 5000])[0]
e41_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e41_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e41_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e41_7f200, e42_200, e43_200, e44_200, e45_200, e46_200, e47_200 = (
    f7[0], f7[1], f7[2], f7[3], f7[4], f7[5], f7[6])
print(f'  -> route-1 stability: 3fit {float(e41_3f200):+.4f}  4fit'
      f' {float(e41_4f200):+.4f}  5fit {float(e41_5f200):+.4f}  6fit'
      f' {float(e41_6f200):+.4f}  7fit {float(e41_7f200):+.4f}')
print('  route 2 -- d39 Newton fits (the exact-identity route:')
print('   d40(j) = j*d39(j) - e40, so both channels are the SAME data):')
x39 = {j: ns200['D'](1) / ns200['D'](j) for j in d39clean}


def fit39(js, data):
    """Order-39-style fit: d39 = e40/j + e41/j^2 + ... (no constant)."""
    return vsolve([[x39[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [data[j] for j in js])


f39_5 = fit39([200, 500, 1000, 2000, 5000], d39clean)
f39_6 = fit39([100, 200, 500, 1000, 2000, 5000], d39clean)
f39_7 = fit39([50, 100, 200, 500, 1000, 2000, 5000], d39clean)
e41_d39r = f39_6[1]
parts = '  '.join(f"e{40 + k} = {float(v):+.6e}" for k, v in enumerate(f39_7))
print(f'  Nfit7-200: {parts}')
print(f'  -> route-2 e41 (6fit/7fit): {float(f39_6[1]):+.4f} /'
      f' {float(f39_7[1]):+.4f}')
print('  -> route-2 e40 cross-check (the x^1 coefficient of the identity'
      f' fit, must sit on the closed form): {float(f39_6[0]):+.4f}'
      f'  vs closed {float(E40_200):+.4f}  |diff| ='
      f' {float(abs(f39_6[0] - E40_200)):.2e}'
      '  [the K2843 route-2 6-fit landed 1.06 off the closed e40;'
      ' the x^1 coefficient sits 4 orders sharper: the same floor'
      ' carries]')
print("  route 3 -- H'-route C-fits on the prec200 C40s channel:")
Cc200 = {j: (rest40_at(ns200, j) - ns200['Gp'] * ns200['E'][40]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e41_H200 = (C4_200[0] - Hc0_200 * ns200['E'][40]) / ns200['Gp']
e41_H200b = (C5_200[0] - Hc0_200 * ns200['E'][40]) / ns200['Gp']
print(f'  C40 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the C-channel'
      ' fit floor measured by the e35 kit at order 34 (~6e-5) rides'
      ' three orders deeper at order 40]')
print(f"  -> route-3 e41 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e41_H200):+.4f} / {float(e41_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e41 = {float(e41_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2843 pin re-confirmation (the order-39 clean pins -> this'
      ' run):')
print(f'    e41 ~ -5.644160e11 -> {float(e41_7f200):+.6e}'
      '  (the K2843 7-s.f. pin re-derived one order deeper)')
print(f'    e42 ~ +1.223382e12 -> {float(e42_200):+.6e}')
print(f'    e43 ~ -2.654081e12 -> {float(e43_200):+.6e}')
print(f'    e44 ~ +5.763e12 -> {float(e44_200):+.3e}  (fit-level, weak)')
print(f'    e45 ~ -1.250e13 -> {float(e45_200):+.3e}  (fit-level, weak)')
print(f'    e46 ~ +2.507e13 -> {float(e46_200):+.3e}  (fit-level, weak)')
print(f'    e47 ~ {float(e47_200):+.3e}  (fit-level, weak, new)')
print('  [alternation continues through e47: e41<0, e42>0, e43<0,'
      ' e44>0, e45<0, e46>0, e47<0 -- the clean series grows ~x2.2-4.6'
      ' per order]')

print()
print('-- the raw-witness closures (dead-clean single-j channels):')
# (a) raw e41_j(1e3) closes with the new pins
model_e41j = (e41_7f200 + e42_200 / ns130['D'](10 ** 3)
              + e43_200 / ns130['D'](10 ** 6)
              + e44_200 / ns130['D'](10 ** 9))
raw_e41j = e41j_at(ns130, 10 ** 3)
d_raw41 = abs(raw_e41j - model_e41j)
print(f'  raw e41_j(1e3) = {float(raw_e41j):+.4f}')
print(f'  clean-pin model (e41 + e42/1e3 + e43/1e6 + e44/1e9) ='
      f' {float(model_e41j):+.4f}  |diff| = {float(d_raw41):.2f}'
      f'  -> {"PASS" if d_raw41 < ns130["D"](10) ** 7 else "FAIL"}'
      '  [the e42 fit-level error enters at 1/1e3: the gate carries'
      ' the fit floor]')
# (b) the K2843-printed raw e40_j(1e3) witness closes with the closed
# e40 and the new pins (it closed with the order-39 pins to 5.75 abs:
# the sharper pins must not break it)
model_e40j = (E40_130 + e41_7f200 / ns130['D'](10 ** 3)
              + e42_200 / ns130['D'](10 ** 6)
              + e43_200 / ns130['D'](10 ** 9))
raw_e40j_pub = ns130['D']('+260079598476.9505')
d_raw40 = abs(raw_e40j_pub - model_e40j)
print(f'  K2843 raw e40_j(1e3) = {float(raw_e40j_pub):+.4f}')
print(f'  closed-form model (e40 + e41/1e3 + e42/1e6 + e43/1e9) ='
      f' {float(model_e40j):+.4f}  |diff| = {float(d_raw40):.2f}'
      f'  -> {"PASS" if d_raw40 < ns130["D"](5000) else "FAIL"}'
      '  [the order-39 pins closed this witness to 5.75 abs; the'
      ' closed e40 plus the new pins keep it closed: the sleeping'
      ' refutation stays retired]')
# (c) the K2840-printed raw e39_j(1e3) witness stays closed (carried
# since order 38)
model_e39j = (ns130['E'][39] + E40_130 / ns130['D'](10 ** 3)
              + e41_7f200 / ns130['D'](10 ** 6)
              + e42_200 / ns130['D'](10 ** 9))
raw_e39j_pub = ns130['D']('-120221859246.9521')
d_raw39 = abs(raw_e39j_pub - model_e39j)
print(f'  K2840 raw e39_j(1e3) = {float(raw_e39j_pub):+.4f}')
print(f'  closed-form model (e39 + e40/1e3 + e41/1e6 + e42/1e9) ='
      f' {float(model_e39j):+.4f}  |diff| = {float(d_raw39):.2f}'
      f'  -> {"PASS" if d_raw39 < ns130["D"](500) else "FAIL"}'
      '  [closed at 2.65 abs since order 38; the closed e40 sharpens'
      ' the model: the witness stays retired]')
# (d) the K2837-printed raw e38_j(1e3) witness stays closed (the
# deepest retired witness, carried since order 37)
model_e38j = (ns130['E'][38] + ns130['E'][39] / ns130['D'](10 ** 3)
              + E40_130 / ns130['D'](10 ** 6)
              + e41_7f200 / ns130['D'](10 ** 9))
raw_e38j_pub = ns130['D']('55630498247.8555')
d_raw38 = abs(raw_e38j_pub - model_e38j)
print(f'  K2837 raw e38_j(1e3) = {float(raw_e38j_pub):+.4f}')
print(f'  closed-form model (e38 + e39/1e3 + e40/1e6 + e41/1e9) ='
      f' {float(model_e38j):+.4f}  |diff| = {float(d_raw38):.2f}'
      f'  -> {"PASS" if d_raw38 < ns130["D"](500) else "FAIL"}'
      '  [closed at 1.22 abs since order 37; the deepest retired'
      ' witness stays retired]')

# DUAL ROUTE closure (the K2791 relation at n=40, the thirteenth way)
d41 = abs(e41_7f200 - e41_H200)
d41r = abs(e41_7f200 - e41_d39r)
print()
print('  DUAL ROUTE (the K2791 relation at n=40, closed the thirteenth way):')
print(f'    e41 (Newton 7-fit, prec200)   = {float(e41_7f200):+.8e}')
print(f"    e41 (H'-route Cfit4, prec200) = {float(e41_H200):+.8e}")
print(f'    |diff| = {float(d41):.3e}  -> '
      f'{"PASS" if d41 < 10 ** 6 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C40 constant channel -- agree on e41; the e42'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d41r):.3e}  -> '
      f'{"PASS" if d41r < 10 ** 6 else "FAIL"}'
      '  [the exact-identity cross-check: d40 = j*d39 - e40]')

r3940 = float(E40_130 / ns130['E'][39])
r3839 = float(ns130['E'][39] / ns130['E'][38])
r3738 = float(ns130['E'][38] / ns130['E'][37])
r4041 = float(e41_7f200 / E40_130)
r4142 = float(e42_200 / e41_7f200)
drift38 = r3839 - r3738
drift39 = r3940 - r3839
drift40 = r4041 - r3940
drift41 = r4142 - r4041
print()
print(f'  -> closed-form ratio e40/e39 = {r3940:+.6f}  (both PROVED --'
      ' the SIXTH all-closed ratio measurement at this depth; the'
      ' K2843 pin-level value -2.163335 is confirmed unchanged)')
print('  (ratio history: e27/e26 = -2.121161, e28/e27 = -2.125779,'
      ' e29/e28 = -2.130084, e30/e29 = -2.134104, e31/e30 = -2.137869,'
      ' e32/e31 = -2.141402, e33/e32 = -2.144720, e34/e33 = -2.147845,'
      ' e35/e34 = -2.150794, e36/e35 = -2.153579, e37/e36 = -2.156215,'
      ' e38/e37 = -2.158713, e39/e38 = -2.161083, e40/e39 = -2.163335)')
print(f'  -> drift39 (FULLY CLOSED: both ratios PROVED) = {drift39:+.6f}'
      f'  vs drift38 {drift38:+.6f}: ratio {drift39 / drift38:.3f}'
      '  [the x0.94 rule at the 29th measurement, now entirely in'
      ' PROVED constants -- the SIXTH all-closed drift; the K2843'
      ' clean-pin value -0.002252 is confirmed EXACTLY]')
print(f'  -> ratio e41/e40 = {r4041:+.6f}  drift40 = {drift40:+.6f}'
      f'  (the x0.94 rule predicts {drift39 * 0.94:+.6f}:'
      f' {"ON" if abs(drift40 - drift39 * 0.94) < 3e-4 else "OFF"} --'
      ' the 30th measurement, from the clean e41 pin; the K2843 weak'
      ' value -0.002142 is re-measured; the e41 kit re-checks)')
print(f'  -> ratio e42/e41 = {r4142:+.6f}  drift41 ='
      f' {drift41:+.6f}'
      f'  (predicts {drift40 * 0.94:+.6f}:'
      f' {"ON" if abs(drift41 - drift40 * 0.94) < 3e-4 else "OFF"} --'
      ' the 31st, weak (e42 is fit-level); the e41 kit re-measures)')
print(f'  -> e41 = {float(e41_7f200):+.6e}  (alternation maintained:'
      f' e41/e40 = {float(e41_7f200 / E40_130):+.4f})')
print(f'  -> e42 = {float(e42_200):+.6e}  e43 ~ {float(e43_200):+.3e}'
      f'  e44 ~ {float(e44_200):+.3e}'
      '  (alternation through e44 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 40                    # dd[k] = d_k, k = 1..39
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 40):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d39=-e40


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=39,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 40
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 40
        for i in range(0, 40):
            if arr[i] == 0:
                continue
            for k in range(1, 40 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ns['LSEQ']
total = D(0)
for p in range(2, 41):
    if p == 40:
        Cp = ns['LETVAL'][40]
    else:
        Cp = D(0)
        for r in range(1, min(p, 40 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[40 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe40 = ns['Gp'] * E40_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e40 (D-form)     = {float(Gpe40):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe40):.2e}  (prec62 arithmetic noise; gate 1e-40)')

print()
print('=== cross-validation vs the e40 kit prec130 published constants ===')
# prec130-e40-values.txt (the e40 kit, K2844, 62 rows).  This kit
# re-derives the whole NMAX=40 ladder through the stripped-source exec
# path: the gate here re-runs the gen_prec130 wall inside the dbg
# harness (full-string equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e40-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e40-values.txt'),
    '/home/user/work/e40kit/prec130-e40-values.txt',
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
assert _pub is not None, 'prec130-e40-values.txt not found'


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
      '  (the NMAX=40 dbg harness re-derives the e40 kit published 62'
      ' rows byte-exact through the independent exec path; the lineage'
      ' is now nine-extension-stable)')
print('-- my closed-form e40 vs the K2843 (e39-kit dbg_eq39) estimates:')
print(f"  K2843 clean pin +2.606428e11: diff = {float(E40_130 - ns130['D']('2.606428e11')):+.4f}"
      '  (the pin was 7-s.f. rounding at +-5e4: the closed form is the'
      ' sharp side, -6220.28 as the e40 kit measured)')
print(f"  route-1 Newton 7-fit +260642793779.7173: diff = {float(E40_130 - ns130['D']('260642793779.7173')):+.6f}"
      '  (the prec200 fit floor: the 7-fit sat ON the closed form)')
print(f"  route-2 identity 6-fit +260642793778.6586: diff = {float(E40_130 - ns130['D']('260642793778.6586')):+.6f}"
      '  (the identity-route fit floor)')
print(f"  route-3 H'-route Cfit4 +260642793698.2246: diff = {float(E40_130 - ns130['D']('260642793698.2246')):+.4f}"
      "  (the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EU(c0)', lambda n: n['LETVAL'][40]),
        ("ET'(c0)", lambda n: n['LETDER'][39][1]),
        ("ES''(c0)", lambda n: n['LETDER'][38][2]),
        ('ER3rd(c0)', lambda n: n['LETDER'][37][3]),
        ('EQ4th(c0)', lambda n: n['LETDER'][36][4]),
        ('EP5th(c0)', lambda n: n['LETDER'][35][5]),
        ('EO6th(c0)', lambda n: n['LETDER'][34][6]),
        ('EN7th(c0)', lambda n: n['LETDER'][33][7]),
        ('EM8th(c0)', lambda n: n['LETDER'][32][8]),
        ('EL9th(c0)', lambda n: n['LETDER'][31][9]),
        ('EK10th(c0)', lambda n: n['LETDER'][30][10]),
        ('EJ11th(c0)', lambda n: n['LETDER'][29][11]),
        ('EI12th(c0)', lambda n: n['LETDER'][28][12]),
        ('EH13th(c0)', lambda n: n['LETDER'][27][13]),
        ('EG14th(c0)', lambda n: n['LETDER'][26][14]),
        ('EF15th(c0)', lambda n: n['LETDER'][25][15]),
        ('EE16th(c0)', lambda n: n['LETDER'][24][16]),
        ('ED17th(c0)', lambda n: n['LETDER'][23][17]),
        ('EC18th(c0)', lambda n: n['LETDER'][22][18]),
        ('EB19th(c0)', lambda n: n['LETDER'][21][19]),
        ('EA20th(c0)', lambda n: n['LETDER'][20][20]),
        ('e40', lambda n: n['E'][40])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824/K2826/K2831/K2834/K2837/K2840/K2843 tables; EU(c0) ='
      ' LETVAL[40] is the two-char position-40 value (the 2-char naming'
      ' 21st application); EA20th(c0) = LETDER[20][20] is the'
      ' FIRST-EVER two-char 20th derivative -- the TRUE TOP first-alive'
      ' @ n=40=2p, the K2802 general rule 10th verification point'
      ' (20!), verified by the e40 kit; E20th DOES NOT EXIST (E is'
      ' degree 19, the 2p law exact); the next true top EB21st(c0)'
      ' FIRST SURVIVAL at n=42=2p is the 11th verification point'
      " (21!) -- the e42 kit's target)")

ok = (abs(E40_130 - E40_closed) < ns62['D'](10) ** -40
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 25
      and abs(C40_H - C40_H5) < ns130['D'](10) ** 7
      and abs(e41_H - e41_H5) < ns130['D'](10) ** 8
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](10) ** 4
      and d41 < 10 ** 6
      and d41r < 10 ** 6
      and abs(e41_3f200 - e41_4f200) < ns130['D'](10) ** 6
      and abs(e41_4f200 - e41_5f200) < ns130['D'](10) ** 4
      and abs(e41_5f200 - e41_6f200) < ns130['D'](10) ** 4
      and abs(e41_6f200 - e41_7f200) < ns130['D'](10) ** 4
      and d_raw41 < ns130['D'](10) ** 7
      and d_raw40 < ns130['D'](5000)
      and d_raw39 < ns130['D'](500)
      and d_raw38 < ns130['D'](500)
      and e41_7f200 < 0
      and e42_200 > 0
      and e43_200 < 0
      and -0.0035 < drift40 < -0.0020
      and abs(drift40 - drift39 * 0.94) < 3e-4
      and abs(drift39 - drift38 * 0.94) < 3e-4
      and dC39_kit < ns130['D'](10) ** -3
      and dC39_fit4 < ns130['D'](2000)
      and relC39 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe40) < ns62['D'](10) ** -40
      and allok
      and abs(E40_130 - ns130['D']('260642793779.7173')) < ns130['D'](10) ** -2
      and abs(E40_130 - ns130['D']('260642793778.6586')) < ns130['D'](5)
      and abs(E40_130 - ns130['D']('260642793698.2246')) < ns130['D'](100)
      and abs(e41_7f200 - ns130['D']('-5.644160e11')) < ns130['D'](10) ** 9
      and abs(f39_6[0] - E40_200) < ns130['D'](1))
print('DBG-EQ40:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq39): (i) |E40_130-E40_closed| < 1e-40: the
# in-run prec62 noise grows ~x2.3 per order (E38 ~1.1e-46 -> E39 ~2.6e-46
# -> E40 ~4.1e-46).  (ii) THE PAIR SITUATION AT ORDER 40: the old decade
# pair (1e3,1e4) that MOVED at order 33 and DIED at order 34 is
# NOISE-GARBAGE six orders deeper (rel ~1e23, gated 1 < relR34 < 1e25);
# the primary decade pair (1e2,1e3) SURVIVES its seventh post-move order
# (truncation-limited, gated at 1e-3, noise dead-clean) and the ratio-2
# pair (1e3,2e3) stays the TIGHTEST 2-point witness (gated at 1e-4).
# 26th quantitative confirmation of the one-j-power-per-order law; the
# next pair move stays predicted at ~order 45.  (iii) THE K2828
# OPERATING RULE AT ORDER 40 (this run's methodological headline): the
# realized prec130 noise on the d40 channel rides the SAME cliff the
# d39 channel hit at order 39, one j-power pricier PER MEMBER (the
# exact identity d40 = j*d39 - e40); the K2843 pre-registered
# j=1000 ~+3.7e6 prediction was a SLIP (it multiplied the order-39
# BOUNDARY member's value by 1000 instead of the member's own noise)
# -- the measured j=1000 member is DEAD-CLEAN at +6.771e-06, the
# cliff STAYS at j=2000 (+7.486e+06, 0.2 percent off the per-member
# prediction), the boundary STAYS at j <= 1000 and the conditional
# j <= 500 move is NOT executed; j=2000 stays the BOUNDARY WITNESS,
# j=3000/j=5000 the ARTIFACT WITNESSES.  THE CLEAN PIN: e41 (7 digits,
# three prec200 routes: d40 Newton 3..7-fit, d39 identity fits,
# H'-route Cfit4/Cfit5), e42 ~ +1.2e12, e47 weak: alternation
# continues.  (iv) K2791 relation: CLOSED at n=39 WITH THE PROVED PAIR
# (C39 = G'e40 + H'(c0)e39 reproduces the e40-kit value
# -32619670209.062782 and the K2843 noise-free Cfit4 to 118.71,
# gated at 1e-3/2000) plus the rest39-route Richardson re-extraction
# on the pair (1e2,1e3) gated at rel 1e-3; CLOSED at n=40 THE
# THIRTEENTH WAY (dual route, gated |Newton - H'route| < 1e6 and
# |route1 - route2| < 1e6).  (v) K2789 law at n=40: the K2843-printed
# ~-9.12e10 was a SLIP (-0.35*e40); the mechanically applied law value
# -3.5*G'*e40 = +6.786754e10 is POSITIVE and the measured C40
# (+7.06e10) confirms it -- the gap series (n=33..39:
# 3.41/3.49/3.57/3.64/3.70/3.77/3.83 percent) extends to n=40 at
# -3.88 percent (the eight-point widening trend); the drift law:
# drift39 FULLY CLOSED (29th, both ratios PROVED, matches the K2843
# clean-pin value exactly), drift40 from the clean e41 pin (30th,
# gated |measured - 0.94*drift39| < 3e-4), drift41 weak (31st, the
# e41 kit re-measures).  (vi) route (b) < 1e-40: the convolution
# reaches d-degree 38 with the 39-entry d-array (d39 = -e40; vs
# d-degree 37 for e39): the primary wall for the machine-generated
# j^-40 (EU) equation.  (vii) the cross-validation gate is
# full-string equality on all 62 published e40-kit prec130 rows (the
# dbg harness re-derives them byte-exact through the stripped-source
# exec path; the lineage is nine-extension-stable).  (viii) the K2843
# estimate regressions: the route-1 7-fit gate (1e-2), route-2 gate
# (5) and route-3 Cfit4-200 gate (100) carry the measured fit floors,
# the raw e41_j(1e3) closure gate (1e7) carries the fit floor, the
# raw e40_j(1e3) closure gate (5000) carries the K2843-printed
# 4-decimal witness plus the e41 fit-level tail, the raw e39_j(1e3)
# closure gate (500) and the raw e38_j(1e3) closure gate (500) carry
# the deepest retired witnesses, and the e41 pin gate (1e9) carries
# the K2843 7-s.f. pin rounding; the route-2 x^1 coefficient must sit
# on the closed e40 (gate 1).
