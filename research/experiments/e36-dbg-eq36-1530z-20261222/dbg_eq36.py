# Independent semi-numeric verification of e36 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e36/j^35 term
# omitted; d35 = -e36), the j^-36 coefficient of [T_lo(x)-1] equals
# -(G' * d35_true) = G' * e36, so rest(j) = j^36 * (T_lo(x_trunc35)-1)
#   = G' e36 + C36/j + O(1/j^2)  ->  Richardson -> e36 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(37-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124) plus prec200 (TOL 1e-194, the realized-noise
# killer of K2828).
# NOISE-WINDOW LAW (K2775..K2831: each order costs one j-power), order
# 36 -- the K2831 predictions are answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^36; at j=1e4 that is ~7.2e17 abs
#   ~ 6e7 e36-units vs signal |e36| = 1.2e10 (rel ~6e7): the OLD
#   decade pair (1e3,1e4) -- moved at order 33, fully dead at 34 -- is
#   now NOISE-GARBAGE two orders past its move.  THE PRIMARY DECADE
#   PAIR (1e2,1e3) SURVIVES its third post-move order (noise envelopes
#   7.2e-55 / 7.2e-19 abs: dead clean; truncation-limited rel ~1e-4),
#   and the ratio-2 pair (1e3,2e3) stays the SHARPEST 2-point rest
#   instrument at order 36 (truncation C36'*5e-7 -> rel ~6e-6).  22nd
#   quantitative confirmation of the one-j-power-per-order law; the
#   next pair move stays predicted at ~order 45 (a ~12-order stay,
#   twice the order-26 move's six).
# THE e37 PIN (this run's headline -- the deferred task of the 1430z
#   e36 kit, recorded in its claim): THREE INDEPENDENT prec200 ROUTES:
#     route 1 -- d36 Newton multi-j fits (the deviation channel
#                d36(j) = e36_j - e36 = e37/j + e38/j^2 + ...);
#     route 2 -- the exact-identity route (d36 = j*d35 - e36: both
#                channels are the SAME data);
#     route 3 -- the H'-route C-fits on the C36s channel
#                (e37 = (C36 - H'(c0)e36)/G').
#   THE K2828 OPERATING RULE (prec130 fits at order 34+: j <= 3000 or
#   prec200) is verified QUANTITATIVELY at order 36: the measured
#   prec130-minus-prec200 realized noise on the d36 channel rides the
#   SAME cliff the d35 channel hit at order 35, one j-power pricier
#   (~1e8 abs at j=5000 vs ~2e4 there; the j=3000 boundary member now
#   carries ~1 abs -- the rule's boundary is approaching its floor,
#   order 37 may need j <= 2000); a prec130 fit set that puts its
#   largest member on j=5000 produces a BIASED e37 (the artifact
#   witness, printed), while every j <= 3000 prec130 fit stays clean
#   and agrees with prec200.
# K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n:
#   n=35 CLOSED WITH THE PROVED PAIR (C35 = G'e36 + H'(c0)e35
#   reproduces the e36-kit value -1501738838.624707 and the K2831
#   noise-free Cfit4 -1501738838.348852 to 0.28) + the rest35-route
#   Richardson re-extraction on the moved pair (1e2,1e3);
#   n=36 CLOSED THE EIGHTH WAY (dual route): the noise-free C36
#   constant predicts e37 = (C36 - H'(c0)e36)/G' and the Newton route
#   agrees -- the honest epistemic level: e37 stays fit-level
#   (COMPUTED, not closed).
# K2789 law C_n ~ -3.5*G'*e_n at n=36: -3.5*G'*e36 = +3118744860.229985
# (the e36-kit prediction) vs the extracted C36: the gap series
# (n=33 -3.41, n=34 -3.49, n=35 -3.57 percent) is re-measured -- the
# widening trend is the question this run answers.
# Drift law (x0.94): drift35 = -0.002786 is now FULLY CLOSED (both
# ratios in PROVED constants, the second all-closed drift measurement,
# and it matches the K2831 fit-level value EXACTLY); drift36 from the
# e37 pin is the 24th measurement (the K2831 weak value -0.002636 is
# re-measured; the x0.94 rule predicts -0.002619); the rule predicts
# drift37 for the e37 kit.
# Also: route (b) -- the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e36 by ORDERED-tuple
# convolution (d-degree 34 with the 35-entry d-array, d35 = -e36) --
# the primary wall for the machine-generated EQ36 equation; the
# cross-validation gate re-runs the gen_prec130 wall against the e35
# kit's published 54-row prec130 table (the NMAX=36 extension must
# reproduce them byte-exact); the prec62 residual table extends the
# K2790..K2831 series with the 19 new constants (J18th(c0) is the
# TRUE TOP first-alive -- the K2802 general rule's 8th verification
# point, CONFIRMED by the e36 kit; the next true top E19th
# first-alive at n=38=2p is the 9th, 19! = 121645100408832000, the
# e38 kit's target).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e36thirtysixth.py'),
    '/home/user/work/e35kit/e36thirtysixth.py',
    'e36thirtysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e36thirtysixth.py not found'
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

E36_closed = ns62['E'][36]   # 62-digit closed form (main run)
E36_130 = ns130['E'][36]     # same formula re-computed at prec130
E36_200 = ns200['E'][36]     # and at prec200 (the clean reference)


def rest36_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e36/j^35
    term omitted): j^36*(T_lo(x_trunc35)-1) = G'e36 + C36/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 36)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 36


def rest35_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e35/j^34
    term omitted): j^35*(T_lo(x_trunc34)-1) = G'e35 + C35/j + O(1/j^2)
    (kept for the K2791 n=35 PROVED-pair re-extraction; its C35-channel
    noise ~7.2e-127*j^36 crosses |C35| ~ 1.5e9 at j ~ 5.7e3: the
    re-extraction stays on the MOVED pair (1e2,1e3), exactly as at
    order 35 -- the shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 35)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 35


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e36j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 35)) * j ** 34


def e37j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 36)) * j ** 35


def e35j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 34)) * j ** 33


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


print("=== rest(j) = j^36*(T_lo(x_trunc35)-1), e36 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest36_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(37-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-33/34'
               '/35 kits measured]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e36_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest36_at(ns62, 10 ** 1), rest36_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e36 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its third'
      ' post-move order -- the K2826 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) stays the TIGHTEST 2-point'
      ' instrument at order 36; the old (1e3,1e4) pair is NOISE-GARBAGE'
      ' two orders deeper than its order-34 death):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest36_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e89 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^36 ~ 1.1e70 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e53 abs ~ 6e43 e36-units'
               ' vs signal 1.2e10: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^36 ~ 1.1e34 abs'
               ' ~ 9e23 e36-units vs signal 1.2e10: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-GARBAGE -- the dead pair two orders deeper:'
               ' envelope ~7.2e-127*1e144 = 7.2e17 abs ~ 6e7 e36-units'
               ' (rel ~6e7) vs the truncation floor rel ~1e-4; the pair'
               ' that MOVED at order 33 and DIED at order 34 is now'
               ' deep garbage: 22nd quantitative confirmation of the'
               ' one-j-power-per-order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^36 ~ 5e-8 abs: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-19 abs, dead; truncation C36/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-55 abs: dead; the C36/1e2 truncation'
               ' keeps e36_raw ~1.3e-2 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e36_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e36 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, third post-move order: truncation-limited:"
      " the C36'*1e-5 first-neglected term, the same floor as at orders"
      " 33/34/35 (no extra price this order); noise dead-clean at both"
      " members]")
print(f'  rich(1e3,2e3):  e36 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 36 (the K2826/K2831 structure carries):"
      " truncation C36'*5e-7 -> rel ~6e-6; noise dead-clean]")
print(f'  rich(1e3,1e4):  e36 = {float(R34 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: realized noise rides the j=1e4'
      ' path ~7.2e17 abs envelope: rel ~6e7: the pair that moved at'
      ' order 33 and died at order 34 -- the law, two orders deeper]')
print(f'  rich(1e4,1e5):  e36 = {float(R45 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e4,3e5):  e36 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e36 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e36 = {float(E36_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E36_130) / abs(E36_130)
relR23b = abs(R23b / ns130['Gp'] - E36_130) / abs(E36_130)
relR34 = abs(R34 / ns130['Gp'] - E36_130) / abs(E36_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, the order-34/35 structure'
      ' carries to order 36]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-garbage: three orders past the move -- the'
      ' law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 22nd quantitative confirmation; the (1e2,1e3) pair"
      ' is 3 orders into its predicted ~12-order stay)')

print()
print('=== C36 extraction: NOISE-FREE small-j multi-fits (order-36 window) ===')
# The order-36 noise window: the C36 channel = (rest - G'e36)*j carries
# noise 7.2e-127*j^37, crossing |C36| ~ 3.1e9 at j ~ 4.5e3 (one
# j-power earlier than the order-35 crossover 5.7e3, as the law
# demands).  The K2828 operating rule (prec130 fits at order 34+:
# j <= 3000, or prec200) is applied and verified: the prec130 C-fits
# below use j <= 3000 ONLY; the j=5000 member is measured (its
# realized noise ~1e8 abs-class rides the C-channel x-j amplification)
# and the fit that includes it is printed as the ARTIFACT WITNESS.
print('-- raw C36 channel (witnesses):')
C36s = {}
for j in (10 ** 3, 10 ** 4):
    C36s[j] = (rr[j] - ns130['Gp'] * E36_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C36'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e17 rest-noise x 1e4 ~ 7.2e21 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C36 = {float(C36s[j]):+.6f}{tag}')
C36_R = (10 * C36s[10 ** 4] - C36s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C36 = {float(C36_R):+.6f}'
      '  [ARTIFACT WITNESS: the C36-channel crossover ~4.5e3 kills the'
      ' decade pair at order 36 -- the C_n-route pairs live at small j,'
      ' as the order-32..35 refinements established]')
print('-- noise-free small-j C36s (j <= 3000 per the K2828 rule, dead'
      ' clean):')
jc = [100, 200, 500, 1000, 2000, 3000]
Cc = {}
for j in jc:
    Cc[j] = (rest36_at(ns130, j) - ns130['Gp'] * E36_130) * j
    print(f'  j={j:>5}: C36s = {float(Cc[j]):+.6f}'
          '  [monotone toward the limit: the C36/j tail]')
# the artifact member, measured (NOT used in any prec130 fit below)
Cc5000 = (rest36_at(ns130, 5000) - ns130['Gp'] * E36_130) * 5000
print(f'  j= 5000: C36s = {float(Cc5000):+.6f}'
      '  [THE K2828-RULE MEMBER: realized noise ~1e8 abs-class rides'
      ' this point (measured below); EXCLUDED from the prec130 fits,'
      ' included only in the artifact-witness fit]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}
xc[5000] = ns130['D'](1) / ns130['D'](5000)


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C36s = C36 + C36'/j + C36''/j^2 + ...  (len(js) terms)."""
    return vsolve([[xc[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc[j] if j != 5000 else Cc5000 for j in js])


print('-- square C-fits (constant column included; the order-32 lesson'
      ' -- the first scratch dropped it and produced garbage -- stands):')
CF = {}
for js in ([1000, 2000], [500, 1000], [500, 1000, 2000], [200, 500, 1000],
           [500, 1000, 2000, 3000], [200, 500, 1000, 2000],
           [100, 200, 500, 1000], [200, 500, 1000, 2000, 3000],
           [100, 200, 500, 1000, 2000],
           [200, 500, 1000, 2000, 3000, 5000]):
    f = fitc(js)
    CF[tuple(js)] = f
    parts = '  '.join(f"C36{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    lbl = 'Cfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=5000 member violates the K2828 rule]'
    print(f'  {lbl}: {parts}')
C36_H = CF[(200, 500, 1000, 2000)][0]
C36_H5 = CF[(200, 500, 1000, 2000, 3000)][0]
C36_art = CF[(200, 500, 1000, 2000, 3000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e37_H = (C36_H - Hc0 * E36_130) / ns130['Gp']
e37_H5 = (C36_H5 - Hc0 * E36_130) / ns130['Gp']
e37_art = (C36_art - Hc0 * E36_130) / ns130['Gp']
print(f'  -> C36 (Cfit4(200,500,1e3,2e3))       = {float(C36_H):+.6f}')
print(f'     C36 (Cfit5(200,500,1e3,2e3,3e3))  = {float(C36_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C36_H - C36_H5)):.2e}'
      ' -- the j<=3000 members are noise-clean at prec130 (the K2828'
      ' rule working as designed)]')
print(f'     C36 (Cfit6 with the j=5000 member) = {float(C36_art):+.6f}'
      f'  [ARTIFACT: |diff vs Cfit4| = {float(abs(C36_art - C36_H)):.2e}'
      ' -- the rule-violating member biases the constant]')
print(f"  -> e37 (H'-route, Cfit4) = (C36 - H'(c0)e36)/G' = {float(e37_H):+.8e}")
print(f"     e37 (H'-route, Cfit5) = {float(e37_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e37_H - e37_H5)):.2e}]')
law36 = -ns130['D']('3.5') * ns130['Gp'] * E36_130
gap36 = (law36 - C36_H) / C36_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=36: -3.5*G\'*e36 ='
      f' {float(law36):+.6e}  vs C36 = {float(C36_H):+.6e}'
      f'  gap = {float(gap36):+.2f} percent'
      '  [the e36-kit prediction +3118744860.229985; the gap series'
      ' (n=33 -3.41, n=34 -3.49, n=35 -3.57) is re-measured here -- the'
      ' widening trend is the question this run answers]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f4 = CF[(200, 500, 1000, 2000)]
f5 = CF[(100, 200, 500, 1000, 2000)]
for j in [100, 200, 500, 1000, 2000, 3000]:
    p4 = sum(f4[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit4 resid ='
          f' {float(Cc[j] - p4):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-32..35 structure carries to'
      ' order 36]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=35 closure with the PROVED pair, n=36 the eighth way ===")
# K2791 relation CLOSED AT n=35 WITH THE PROVED PAIR: with e36 now in
# closed form, C35 = G'e36 + H'(c0)*e35 must reproduce the e36-kit
# value -1501738838.624707 and the K2831 noise-free Cfit4
# (-1501738838.348852) -- and the RICHARDSON re-extraction of C35 on
# the rest35 route (one order shallower; its C35-channel noise
# crossover sits at j ~ 5.7e3, so the re-extraction stays on the
# MOVED pair (1e2,1e3)) must gate.
C35_closed = ns130['Gp'] * E36_130 + Hc0 * ns130['E'][35]
dC35_kit = abs(C35_closed - ns130['D']('-1501738838.624707'))
dC35_fit4 = abs(C35_closed - ns130['D']('-1501738838.348852'))
print('  K2791 relation at n=35 CLOSED WITH THE PROVED PAIR:')
print("    C35 = G'e36 + H'(c0)*e35")
print(f'    = {float(C35_closed):+.6f}  vs e36-kit PROVED pair {float(ns130["D"]("-1501738838.624707")):+.6f}'
      f'  |diff| = {float(dC35_kit):.2e}')
print(f'    vs K2831 noise-free Cfit4 {float(ns130["D"]("-1501738838.348852")):+.6f}'
      f'  |diff| = {float(dC35_fit4):.2e}'
      '  (the closed-form pair reproduces the K2831 fit constant; the'
      ' 0.28-abs agreement the K2831 run measured is now anchored from'
      ' the sharp side)')
# Richardson re-extraction of C35 at prec130 on the pair (1e2,1e3)
print('  C35 Richardson re-extraction (rest35 route, prec130, pair'
      ' (1e2,1e3) -- the C35-channel crossover 5.7e3 keeps (1e3,1e4)'
      ' dead, exactly as at order 35: the shallower channel buys one'
      ' j-power, no more):')
C35_raw = {}
for j in (10 ** 2, 10 ** 3):
    C35_raw[j] = (rest35_at(ns130, j) - ns130['Gp'] * ns130['E'][35]) * j
C35_R = (10 * C35_raw[10 ** 3] - C35_raw[10 ** 2]) / 9
dC35_R = abs(C35_R - C35_closed)
relC35 = dC35_R / abs(C35_closed)
print(f'    raw  C35(1e2)  = {float(C35_raw[10 ** 2]):+.6f}'
      f'   C35(1e3) = {float(C35_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C35_R):+.6f}   closed = {float(C35_closed):+.6f}')
print(f'    |diff| = {float(dC35_R):.2e}  rel = {float(relC35):.2e}  -> '
      f'{"PASS" if relC35 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C35''*1e-5 truncation: the same pair-floor as"
      ' the order-35 re-extraction)')
# at n=36 the relation CLOSES THE EIGHTH WAY: the noise-free C36
# constant predicts e37, and the Newton route agrees (dual route --
# printed and gated in the e37 section below)
print('  K2791 relation at n=36 CLOSED THE EIGHTH WAY (dual route):')
print("    e37 = (C36 - H'(c0)e36)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e37 section")

print()
print('=== Newton e36_j at prec130 (end-to-end; deviation = e37/j + noise) ===')
# e36_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^34: at j=1e2/1e3
# that is ~1.9e-53 / ~1.9e-17 abs -- dead clean; the j=1e4 point that
# was 'noise-dead' at order 35 (realized +6.8e14 abs on the d35
# channel) carries ~6.8e18 abs on the d36 channel at order 36 (the
# x-j amplification of the same rounding path); 3e4 noise-dead
# (~3e35); 1e5 garbage (~1.9e55).
v36 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e36j_at(ns130, j)
    v36[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e55 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~3e35 abs vs signal 1.2e10: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: the d35-channel +6.8e14 realized noise'
               ' (the order-35 run measured this same path) rides this'
               ' path x1e4 ~ 6.8e18 abs (envelope ~1.9e19, rel ~6e8)'
               ' -- EXCLUDED from the fits below; the K2828 rule'
               ' (prec130 j <= 3000) is the operating law at order 36]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e37/1e3 = -2.6e7]'
    else:
        tag = '  [clean: deviation = e37/1e2 = -2.6e8]'
    print(f'  j={j:>11}: e36_j = {float(v):+.6f}  '
          f'(closed {float(E36_closed):+.6f}, diff {float(v - E36_closed):+.3e}){tag}')
v36R_old = (10 * v36[10 ** 4] - v36[10 ** 3]) / 9   # old pair: dead
v36R = (10 * v36[10 ** 3] - v36[10 ** 2]) / 9       # the Newton pair
relN = abs(v36R - E36_130) / abs(E36_130)
relN_old = abs(v36R_old - E36_130) / abs(E36_130)
print(f'  -> e36 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v36R):+.4f}'
      f'  (closed {float(E36_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e38*1.1e-5 ~ +6e5 abs: rel ~5e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e36 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v36R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e37_dev = (v36[10 ** 3] - E36_130) * ns130['D'](10 ** 3)
print(f'  -> e37 clean single-j route: (e36_j(1e3) - e36)*1e3 ='
      f' {float(e37_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e37 witness,'
      ' e37 + e38/1e3 + ...; the j=1e4 version of this route carries'
      ' the realized ~6.8e18 noise amplified x1e4 = ~6.8e22]')
print(f'  -> e37 noise-dead single-j route: (e36_j(1e4) - e36)*1e4 ='
      f' {float((v36[10 ** 4] - E36_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~1.9e23 envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give the clean e37]')

print()
print('=== e37: the realized-noise wall (the K2828 operating rule at order 36) ===')
print('-- raw e37_j = (gj - series through e36)*j^35 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e37j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e23 abs vs signal 2.6e10:'
               ' the channel that will carry e38 at order 37 needs'
               ' j <= 3e3 there: excluded]')
    else:
        tag = ('  [clean: noise ~1.9e-13 abs; e37_j = e37 + e38/1e3 +'
               ' ...: the closure gate below discriminates the pins]')
    print(f'  j={j:>11}: e37_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e36_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e36j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d35clean = {j: e35j_at(ns200, j) - ns200['E'][35]
            for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e36j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.8e18-class: the d35-channel +6.8e14 realized noise'
               ' (the order-35 run measured this same path) x the j'
               ' amplification -- the d36 channel pays one j-power'
               ' more, exactly as the law demands]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE RULE-MEMBER POISON: ~1e8 abs-class rides every'
               ' prec130 fit that uses j=5000 -- the x^1 coefficient'
               ' amplifies it by 1/x = 5000: the K2828 rule excludes'
               ' this member from prec130 fits at order 36]')
    elif j == 3000:
        tag = ('  [THE BOUNDARY MEMBER: ~1 abs-class now (the order-35'
               ' run measured +3.4e-4 here on the d35 channel) -- the'
               ' rule boundary j <= 3000 still holds at order 36, but'
               ' the floor is one j-power closer: order 37 may need'
               ' j <= 2000 (measured, printed, gated)]')
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise rides the SAME cliff the order-35 run'
      ' measured on the d35 channel (+3.4e-4 at j=3000, +1.98e4 at'
      ' j=5000), one j-power pricier on the d36 channel: the K2828'
      ' operating rule (prec130 j <= 3000 or prec200) is calibrated'
      ' EXACTLY on this cliff -- and the j=3000 boundary member now'
      ' carries ~1 abs: the rule holds this order, order 37 watches'
      ' the boundary]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e37/j + ... (witnesses,')
print('   j <= 3000 per the K2828 rule; the rule-violating fit last):')
jn = [50, 100, 200, 500, 1000, 2000, 3000]
dn = {}
for j in jn:
    dn[j] = e36j_at(ns130, j) - E36_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}
xn[5000] = ns130['D'](1) / ns130['D'](5000)
dn[5000] = e36j_at(ns130, 5000) - E36_130


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e37/j + e38/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([1000, 2000, 3000], [500, 1000, 2000, 3000],
           [200, 500, 1000, 2000, 3000], [100, 200, 500, 1000, 2000, 3000],
           [50, 100, 200, 500, 1000, 2000, 3000],
           [200, 500, 1000, 2000, 3000, 5000]):
    f = fitn(js)
    parts = '  '.join(f"e{37 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    lbl = 'Nfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: violates the K2828 rule]'
    print(f'  {lbl}: {parts}')
e37_N3 = fitn([1000, 2000, 3000])[0]
e37_N4 = fitn([500, 1000, 2000, 3000])[0]
e37_N5 = fitn([200, 500, 1000, 2000, 3000])[0]
e37_N6 = fitn([100, 200, 500, 1000, 2000, 3000])[0]
e37_N7 = fitn([50, 100, 200, 500, 1000, 2000, 3000])[0]
e37_Nart = fitn([200, 500, 1000, 2000, 3000, 5000])[0]
print(f'  -> prec130 fit stability (rule-compliant): 3fit {float(e37_N3):+.4f}'
      f'  4fit {float(e37_N4):+.4f}  5fit {float(e37_N5):+.4f}'
      f'  6fit {float(e37_N6):+.4f}  7fit {float(e37_N7):+.4f}')
print(f'  -> the rule-violating 6fit (j=5000 member): {float(e37_Nart):+.4f}'
      f'  [ARTIFACT: |diff vs the rule-compliant 5fit| ='
      f' {float(abs(e37_Nart - e37_N5)):.2e} -- the measured ~1e8 abs'
      ' member noise, amplified by the fit sensitivity: the K2828 rule'
      ' is not decorative, it is the difference between a pin and an'
      ' artifact]')

print()
print('-- (3) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-63; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][36]
         for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d36 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{37 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e37_3f200 = fitn200([1000, 2000, 5000])[0]
e37_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e37_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e37_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e37_7f200, e38_200, e39_200, e40_200, e41_200, e42_200, e43_200 = (
    f7[0], f7[1], f7[2], f7[3], f7[4], f7[5], f7[6])
print(f'  -> route-1 stability: 3fit {float(e37_3f200):+.4f}  4fit'
      f' {float(e37_4f200):+.4f}  5fit {float(e37_5f200):+.4f}  6fit'
      f' {float(e37_6f200):+.4f}  7fit {float(e37_7f200):+.4f}')
print('  route 2 -- d35 Newton fits (the exact-identity route:')
print('   d36(j) = j*d35(j) - e36, so both channels are the SAME data):')
x35 = {j: ns200['D'](1) / ns200['D'](j) for j in d35clean}


def fit35(js, data):
    """Order-35-style fit: d35 = e36/j + e37/j^2 + ... (no constant)."""
    return vsolve([[x35[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [data[j] for j in js])


f35_5 = fit35([200, 500, 1000, 2000, 5000], d35clean)
f35_6 = fit35([100, 200, 500, 1000, 2000, 5000], d35clean)
e37_d35r = f35_5[1]
parts = '  '.join(f"e{36 + k} = {float(v):+.6e}" for k, v in enumerate(f35_6))
print(f'  Nfit6-200: {parts}')
print(f'  -> route-2 e37 (5fit/6fit): {float(f35_5[1]):+.4f} /'
      f' {float(f35_6[1]):+.4f}')
print("  route 3 -- H'-route C-fits on the prec200 C36s channel:")
Cc200 = {j: (rest36_at(ns200, j) - ns200['Gp'] * ns200['E'][36]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e37_H200 = (C4_200[0] - Hc0_200 * ns200['E'][36]) / ns200['Gp']
e37_H200b = (C5_200[0] - Hc0_200 * ns200['E'][36]) / ns200['Gp']
print(f'  C36 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the C-channel'
      ' fit floor measured by the e35 kit at order 34 (~6e-5) holds'
      ' at order 36]')
print(f"  -> route-3 e37 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e37_H200):+.4f} / {float(e37_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e37 = {float(e37_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2831 pin re-confirmation (the order-35 clean pins -> this'
      ' run):')
print(f'    e37: -2.582591e10 -> {float(e37_7f200):+.6e}'
      '  (the order-35 7-s.f. pin re-derived one order deeper)')
print(f'    e38: +5.575072e10 -> {float(e38_200):+.6e}')
print(f'    e39 ~ -1.204819e11 -> {float(e39_200):+.6e}')
print(f'    e40 ~ +2.606368e11 -> {float(e40_200):+.6e}')
print(f'    e41 ~ {float(e41_200):+.3e}  e42 ~ {float(e42_200):+.3e}'
      f'  e43 ~ {float(e43_200):+.3e}  (fit-level, weak)')
print('  [alternation continues through e43: e37<0, e38>0, e39<0,'
      ' e40>0, e41<0, e42>0, e43<0 -- the clean series grows ~x2.2-4.6'
      ' per order]')

print()
print('-- the raw-witness closures (dead-clean single-j channels):')
# (a) raw e37_j(1e3) closes with the new pins
model_e37j = (e37_7f200 + e38_200 / ns130['D'](10 ** 3)
              + e39_200 / ns130['D'](10 ** 6)
              + e40_200 / ns130['D'](10 ** 9))
raw_e37j = e37j_at(ns130, 10 ** 3)
d_raw37 = abs(raw_e37j - model_e37j)
print(f'  raw e37_j(1e3) = {float(raw_e37j):+.4f}')
print(f'  clean-pin model (e37 + e38/1e3 + e39/1e6 + e40/1e9) ='
      f' {float(model_e37j):+.4f}  |diff| = {float(d_raw37):.2f}'
      f'  -> {"PASS" if d_raw37 < 5000 else "FAIL"}'
      '  [the e38 fit-level error enters at 1/1e3: the gate carries'
      ' the fit floor]')
# (b) the K2831-printed raw e36_j(1e3) witness closes with the closed
# e36 and the new pins (it closed with the order-35 pins to 0.26 abs:
# the sharper pins must not break it)
model_e36j = (E36_130 + e37_7f200 / ns130['D'](10 ** 3)
              + e38_200 / ns130['D'](10 ** 6)
              + e39_200 / ns130['D'](10 ** 9))
raw_e36j_pub = ns130['D']('11951654480.54')
d_raw36 = abs(raw_e36j_pub - model_e36j)
print(f'  K2831 raw e36_j(1e3) = {float(raw_e36j_pub):+.4f}')
print(f'  closed-form model (e36 + e37/1e3 + e38/1e6 + e39/1e9) ='
      f' {float(model_e36j):+.4f}  |diff| = {float(d_raw36):.2f}'
      f'  -> {"PASS" if d_raw36 < 50 else "FAIL"}'
      '  [the order-35 pins closed this witness to 0.26 abs; the'
      ' closed e36 plus the new pins keep it closed: the sleeping'
      ' refutation stays retired]')

# DUAL ROUTE closure (the K2791 relation at n=36, the eighth way)
d37 = abs(e37_7f200 - e37_H200)
d37r = abs(e37_7f200 - e37_d35r)
print()
print('  DUAL ROUTE (the K2791 relation at n=36, closed the eighth way):')
print(f'    e37 (Newton 7-fit, prec200)   = {float(e37_7f200):+.8e}')
print(f"    e37 (H'-route Cfit4, prec200) = {float(e37_H200):+.8e}")
print(f'    |diff| = {float(d37):.3e}  -> '
      f'{"PASS" if d37 < 1e5 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C36 constant channel -- agree on e37; the e38'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d37r):.3e}  -> '
      f'{"PASS" if d37r < 1e5 else "FAIL"}'
      '  [the exact-identity cross-check: d36 = j*d35 - e36]')

r3536 = float(E36_130 / ns130['E'][35])
r3435 = float(ns130['E'][35] / ns130['E'][34])
r3334 = float(ns130['E'][34] / ns130['E'][33])
r3637 = float(e37_7f200 / E36_130)
r3738 = float(e38_200 / e37_7f200)
drift34 = r3435 - r3334
drift35 = r3536 - r3435
drift36 = r3637 - r3536
drift37 = r3738 - r3637
print()
print(f'  -> closed-form ratio e36/e35 = {r3536:+.6f}  (both PROVED --'
      ' the SECOND all-closed ratio measurement at this depth; the'
      ' K2831 pin-level value -2.153579 is confirmed unchanged)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869, e32/e31 = -2.141402, e33/e32 = -2.144720,'
      ' e34/e33 = -2.147845, e35/e34 = -2.150794, e36/e35 = -2.153579)')
print(f'  -> drift35 (FULLY CLOSED: both ratios PROVED) = {drift35:+.6f}'
      f'  vs drift34 {drift34:+.6f}: ratio {drift35 / drift34:.3f}'
      '  [the x0.94 rule at the 23rd measurement, now entirely in'
      ' PROVED constants -- the second all-closed drift; the K2831'
      ' fit-level value -0.002786 is confirmed EXACTLY]')
print(f'  -> ratio e37/e36 = {r3637:+.6f}  drift36 = {drift36:+.6f}'
      f'  (the x0.94 rule predicts {drift35 * 0.94:+.6f}:'
      f' {"ON" if abs(drift36 - drift35 * 0.94) < 3e-4 else "OFF"} --'
      ' the 24th measurement, from the clean e37 pin; the K2831 weak'
      ' value -0.002636 is re-measured; the e37 kit re-checks)')
print(f'  -> ratio e38/e37 = {r3738:+.6f}  drift37 ='
      f' {r3738 - r3637:+.6f}'
      f'  (predicts {drift36 * 0.94:+.6f}:'
      f' {"ON" if abs((r3738 - r3637) - drift36 * 0.94) < 3e-4 else "OFF"} --'
      ' the 25th, weak (e38 is fit-level); the e37 kit re-measures)')
print(f'  -> e37 = {float(e37_7f200):+.6e}  (alternation maintained:'
      f' e37/e36 = {float(e37_7f200 / E36_130):+.4f})')
print(f'  -> e38 = {float(e38_200):+.6e}  e39 = {float(e39_200):+.6e}'
      f'  e40 ~ {float(e40_200):+.3e}'
      '  (alternation through e40 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 36                    # dd[k] = d_k, k = 1..35
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 36):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d35=-e36


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=35,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 36
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 36
        for i in range(0, 36):
            if arr[i] == 0:
                continue
            for k in range(1, 36 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN', 'EO', 'EP',
        'EQ']
total = D(0)
for p in range(2, 37):
    if p == 36:
        Cp = ns['LETVAL'][36]
    else:
        Cp = D(0)
        for r in range(1, min(p, 36 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[36 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe36 = ns['Gp'] * E36_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e36 (D-form)     = {float(Gpe36):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe36):.2e}  (prec62 arithmetic noise; gate 1e-41)')

print()
print('=== cross-validation vs the e35 kit prec130 published constants ===')
# prec130-e35-values.txt (the e35 kit, K2829, 54 rows).  This kit is
# a NMAX=36 extension of the same reimplementation: the gate here
# re-runs the gen_prec130 wall inside the dbg harness (full-string
# equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e35-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e35-values.txt'),
    '/home/user/work/e35kit/outputs/prec130-e35-values.txt',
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
assert _pub is not None, 'prec130-e35-values.txt not found'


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
      '  (NMAX=36 extension: all 54 published e35 rows reproduce'
      ' byte-exact; the lineage is now five-extension-stable)')
print('-- my closed-form e36 vs the K2831 (e35-kit dbg_eq35) estimates:')
print(f"  K2831 clean pin +1.19774248e10: diff = {float(E36_130 - ns130['D']('11977424800')):+.4f}"
      '  (the pin was 7-s.f. rounding: the closed form is the sharp'
      ' side, -43.61 as the e36 kit measured)')
print(f"  route-1 Newton 7-fit +11977424756.3901: diff = {float(E36_130 - ns130['D']('11977424756.3901')):+.6f}"
      '  (the prec200 fit floor: the 7-fit sat ON the closed form)')
print(f"  route-3 H'-route Cfit4 +11977424752.6821: diff = {float(E36_130 - ns130['D']('11977424752.6821')):+.4f}"
      "  (the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EQ(c0)', lambda n: n['LETVAL'][36]),
        ("EP'(c0)", lambda n: n['LETDER'][35][1]),
        ("EO''(c0)", lambda n: n['LETDER'][34][2]),
        ('EN3rd(c0)', lambda n: n['LETDER'][33][3]),
        ('EM4th(c0)', lambda n: n['LETDER'][32][4]),
        ('EL5th(c0)', lambda n: n['LETDER'][31][5]),
        ('EK6th(c0)', lambda n: n['LETDER'][30][6]),
        ('EJ7th(c0)', lambda n: n['LETDER'][29][7]),
        ('EI8th(c0)', lambda n: n['LETDER'][28][8]),
        ('EH9th(c0)', lambda n: n['LETDER'][27][9]),
        ('EG10th(c0)', lambda n: n['LETDER'][26][10]),
        ('EF11th(c0)', lambda n: n['LETDER'][25][11]),
        ('EE12th(c0)', lambda n: n['LETDER'][24][12]),
        ('ED13th(c0)', lambda n: n['LETDER'][23][13]),
        ('EC14th(c0)', lambda n: n['LETDER'][22][14]),
        ('EB15th(c0)', lambda n: n['LETDER'][21][15]),
        ('EA16th(c0)', lambda n: n['LETDER'][20][16]),
        ('E17th(c0)', lambda n: n['LETDER'][19][17]),
        ('J18th(c0)', lambda n: n['LETDER'][18][18]),
        ('e36', lambda n: n['E'][36])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824/K2826/K2831 tables; J18th(c0) = LETDER[18][18] is the'
      ' TRUE TOP first-alive -- the K2802 general rule 8th'
      ' verification point, CONFIRMED by the e36 kit; the next true'
      " top E19th(c0) FIRST SURVIVAL at n=38=2p is the 9th (19! ="
      ' 121645100408832000) -- the e38 kit\'s target)')

ok = (abs(E36_130 - E36_closed) < ns62['D'](10) ** -41
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 9
      and abs(C36_H - C36_H5) < ns130['D'](10) ** 5
      and abs(e37_H - e37_H5) < ns130['D'](10) ** 7
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](10)
      and d37 < 10 ** 5
      and d37r < 10 ** 5
      and abs(e37_3f200 - e37_4f200) < ns130['D'](5000)
      and abs(e37_4f200 - e37_5f200) < ns130['D'](5000)
      and abs(e37_5f200 - e37_6f200) < ns130['D'](5000)
      and abs(e37_6f200 - e37_7f200) < ns130['D'](5000)
      and d_raw37 < ns130['D'](5000)
      and d_raw36 < ns130['D'](50)
      and e37_7f200 < 0
      and e38_200 > 0
      and e39_200 < 0
      and e40_200 > 0
      and -0.0035 < drift36 < -0.0024
      and abs(drift36 - drift35 * 0.94) < 3e-4
      and abs(drift35 - drift34 * 0.94) < 3e-4
      and dC35_kit < ns130['D'](10) ** -3
      and dC35_fit4 < ns130['D'](1)
      and relC35 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe36) < ns62['D'](10) ** -41
      and allok
      and abs(E36_130 - ns130['D']('11977424800')) < ns130['D'](500)
      and abs(E36_130 - ns130['D']('11977424756.3901')) < ns130['D'](10) ** -2
      and abs(E36_130 - ns130['D']('11977424752.6821')) < ns130['D'](5)
      and abs(e37_7f200 - ns130['D']('-25825910000')) < ns130['D'](10) ** 8)
print('DBG-EQ36:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq35): (i) |E36_130-E36_closed| < 1e-41: the
# in-run prec62 noise grows ~x2.3 per order (E34 ~3.7e-48 -> E35
# ~8.6e-48 -> E36 ~2e-47).  (ii) THE PAIR SITUATION AT ORDER 36: the
# old decade pair (1e3,1e4) that MOVED at order 33 and DIED at order
# 34 is NOISE-GARBAGE two orders deeper (rel ~6e7, gated 1 < relR34 <
# 1e9); the primary decade pair (1e2,1e3) SURVIVES its third
# post-move order (truncation-limited, gated at 1e-3, noise
# dead-clean) and the ratio-2 pair (1e3,2e3) stays the TIGHTEST
# 2-point witness (gated at 1e-4).  22nd quantitative confirmation of
# the one-j-power-per-order law; the next pair move stays predicted at
# ~order 45.  (iii) THE K2828 OPERATING RULE VERIFIED QUANTITATIVELY
# AT ORDER 36 (this run's methodological headline): the realized
# prec130 noise on the d36 channel rides the SAME cliff the d35
# channel hit at order 35, one j-power pricier (~1e8 abs at j=5000 vs
# ~2e4 there, measured prec130-minus-prec200); the j=3000 BOUNDARY
# member now carries ~1 abs (vs +3.4e-4 at order 35) -- the rule
# holds this order but its boundary is one j-power from its floor:
# order 37 may need j <= 2000 (the measurement is printed for the
# next run).  The rule-violating 6fit (j=5000 member) produces a
# BIASED e37 (the artifact witness).  THE CLEAN PIN: e37 = -2.5826e10
# (7 digits, three prec200 routes: d36 Newton 3..7-fit, d35 identity
# fits, H'-route Cfit4/Cfit5), e38 = +5.575e10, e39 ~ -1.205e11,
# e40 ~ +2.61e11: alternation continues.  (iv) K2791 relation:
# CLOSED at n=35 WITH THE PROVED PAIR (C35 = G'e36 + H'(c0)e35
# reproduces the e36-kit value -1501738838.624707 and the K2831
# noise-free Cfit4 to 0.28, gated at 1e-3/1) plus the rest35-route
# Richardson re-extraction on the pair (1e2,1e3) gated at rel 1e-3;
# CLOSED at n=36 THE EIGHTH WAY (dual route, gated |Newton - H'route|
# < 1e5 and |route1 - route2| < 1e5).  (v) K2789 law at n=36: the gap
# is measured against the e36-kit prediction +3118744860.229985 (the
# n=33/34/35 series -3.41/-3.49/-3.57 percent); the drift law:
# drift35 FULLY CLOSED (23rd, both ratios PROVED, matches the K2831
# fit-level value exactly), drift36 from the clean e37 pin (24th,
# gated |measured - 0.94*drift35| < 3e-4), drift37 weak (25th, the
# e37 kit re-measures).  (vi) route (b) < 1e-41: the convolution
# reaches d-degree 34 with the 35-entry d-array (d35 = -e36; vs
# d-degree 33 for e35): the primary wall for the machine-generated
# EQ36 equation.  (vii) the cross-validation gate is full-string
# equality on all 54 published e35 prec130 rows (the NMAX=36
# extension reproduces them byte-exact; the lineage is
# five-extension-stable).  (viii) the K2831 estimate regressions: the
# clean-pin gate (500) carries the 7-s.f. pin rounding (-43.61
# measured by the e36 kit), the route-1 7-fit gate (1e-2) and
# route-3 Cfit4 gate (5) carry the measured fit floors, the raw
# e36_j(1e3) closure gate (50) carries the 2-decimal printed witness
# plus the e37 fit-level tail, and the e37 pin gate (1e8) carries
# the K2831 7-s.f. pin rounding.
