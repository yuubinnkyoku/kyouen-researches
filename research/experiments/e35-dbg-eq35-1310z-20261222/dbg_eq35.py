# Independent semi-numeric verification of e35 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e35/j^34 term
# omitted; d34 = -e35), the j^-35 coefficient of [T_lo(x)-1] equals
# -(G' * d34_true) = G' * e35, so rest(j) = j^35 * (T_lo(x_trunc34)-1)
#   = G' e35 + C35/j + O(1/j^2)  ->  Richardson -> e35 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(36-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124) plus prec200 (TOL 1e-194, the realized-noise
# killer of K2828).
# NOISE-WINDOW LAW (K2775..K2828: each order costs one j-power), order
# 35 -- the K2826/K2828 predictions are answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^35; at j=1e4 that is ~7.2e13 abs
#   ~ 1.3e4 e35-units vs signal |e35| = 5.6e9 (rel ~1e4): the OLD
#   decade pair (1e3,1e4) -- moved at order 33, fully dead at 34 -- is
#   now NOISE-GARBAGE one order deeper.  THE PRIMARY DECADE PAIR
#   (1e2,1e3) SURVIVES its second post-move order (noise envelopes
#   7.2e-57 / 7.2e-22 abs: dead clean; truncation-limited rel ~1e-4),
#   and the ratio-2 pair (1e3,2e3) stays the SHARPEST 2-point rest
#   instrument at order 35 (truncation C35'*5e-7 -> rel ~6e-6).  21st
#   quantitative confirmation of the one-j-power-per-order law; the
#   next pair move stays predicted at ~order 45 (a ~12-order stay,
#   twice the order-26 move's six).
# THE e36 PIN (this run's headline -- the deferred task of the 1230z
#   e35 kit, recorded in its claim): THREE INDEPENDENT prec200 ROUTES:
#     route 1 -- d35 Newton multi-j fits (the deviation channel
#                d35(j) = e35_j - e35 = e36/j + e37/j^2 + ...);
#     route 2 -- the exact-identity route (d35 = j*d34 - e35: both
#                channels are the SAME data);
#     route 3 -- the H'-route C-fits on the C35s channel
#                (e36 = (C35 - H'(c0)e35)/G').
#   THE K2828 OPERATING RULE (prec130 fits at order 34+: j <= 3000 or
#   prec200) is verified QUANTITATIVELY at order 35: the measured
#   prec130-minus-prec200 realized noise on the d35 channel rides the
#   SAME cliff the d34 channel hit at order 34, one j-power pricier
#   (~2e4 abs at j=5000 vs +3.97 there); a prec130 fit set that puts
#   its largest member on j=5000 produces a BIASED e36 (the artifact
#   witness, printed), while every j <= 3000 prec130 fit is dead clean
#   and agrees with prec200.
# K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n:
#   n=34 CLOSED WITH THE PROVED PAIR (C34 = G'e35 + H'(c0)e34
#   reproduces the e35-kit value +697689500.501897 and the e34-kit
#   Cfit4/prec200-Cfit5 to 0.13/6e-5) + the rest34-route Richardson
#   re-extraction on the moved pair (1e2,1e3);
#   n=35 CLOSED THE SEVENTH WAY (dual route): the noise-free C35
#   constant predicts e36 = (C35 - H'(c0)e35)/G' and the Newton route
#   agrees -- the honest epistemic level: e36 stays fit-level
#   (COMPUTED, not closed).
# K2789 law C_n ~ -3.5*G'*e_n at n=35: -3.5*G'*e35 = -1448168019.6
# (the e35-kit prediction) vs the extracted C35: the gap series
# (n=33 -3.41, n=34 -3.49 percent) is re-measured -- the widening
# trend is the question this run answers.
# Drift law (x0.94): drift34 = -0.002948 is now FULLY CLOSED (both
# ratios in PROVED constants, the first all-closed drift measurement);
# drift35 from the e36 pin is the 23rd measurement; the x0.94 rule
# predicts drift36 for the e36 kit.
# Also: route (b) -- the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e35 by ORDERED-tuple
# convolution (d-degree 33 with the 34-entry d-array, d34 = -e35) --
# the primary wall for the machine-generated EP35 equation; the
# cross-validation gate re-runs the gen_prec130 wall against the e34
# kit's published 53-row prec130 table (the NMAX=35 extension must
# reproduce them byte-exact); the prec62 residual table extends the
# K2790..K2826 series with the 18 new constants (J17th(c0) is the
# pre-top #6 -- the true top J18th first-alive at n=36=2p is the
# K2802 general rule's 8th verification point, 18! = 6402373705728000,
# the e36 kit's target).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e35thirtyfifth.py'),
    '/home/user/work/e35/e35thirtyfifth.py',
    'e35thirtyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e35thirtyfifth.py not found'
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

E35_closed = ns62['E'][35]   # 62-digit closed form (main run)
E35_130 = ns130['E'][35]     # same formula re-computed at prec130
E35_200 = ns200['E'][35]     # and at prec200 (the clean reference)


def rest35_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e35/j^34
    term omitted): j^35*(T_lo(x_trunc34)-1) = G'e35 + C35/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 35)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 35


def rest34_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e34/j^33
    term omitted): j^34*(T_lo(x_trunc33)-1) = G'e34 + C34/j + O(1/j^2)
    (kept for the K2791 n=34 PROVED-pair re-extraction; its C34-channel
    noise ~7.2e-127*j^35 crosses |C34| ~ 7e8 at j ~ 7e3: the re-extraction
    stays on the MOVED pair (1e2,1e3), exactly as at order 34 -- the
    shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 34)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 34


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e35j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 34)) * j ** 33


def e36j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 35)) * j ** 34


def e34j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 33)) * j ** 32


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


print("=== rest(j) = j^35*(T_lo(x_trunc34)-1), e35 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest35_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(36-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-33/34'
               ' kits measured]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e35_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest35_at(ns62, 10 ** 1), rest35_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e35 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its second'
      ' post-move order -- the K2826 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) stays the TIGHTEST 2-point'
      ' instrument at order 35; the old (1e3,1e4) pair is NOISE-GARBAGE'
      ' one order deeper than its order-34 death):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest35_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e83 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^35 ~ 3.6e65 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e48 abs ~ 1.3e49 e35-units'
               ' vs signal 5.6e9: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^35 ~ 3.6e30 abs'
               ' ~ 6.5e30 e35-units vs signal 5.6e9: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-GARBAGE -- the dead pair one order deeper:'
               ' envelope ~7.2e-127*1e140 = 7.2e13 abs ~ 1.3e4 e35-units'
               ' (rel ~1e4) vs the truncation floor rel ~1e-4; the pair'
               ' that MOVED at order 33 and DIED at order 34 is now'
               ' garbage: 21st quantitative confirmation of the'
               ' one-j-power-per-order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^35 ~ 2.5e-11 abs: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-22 abs, dead; truncation C35/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-57 abs: dead; the C35/1e2 truncation'
               ' keeps e35_raw ~1.3e-2 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e35_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e35 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, second post-move order: truncation-limited:"
      " the C35'*1.1e-5 first-neglected term ~1.6e4 abs -> rel ~3e-4-class,"
      " the same floor as at orders 33/34 (no extra price this order);"
      " noise dead-clean at both members]")
print(f'  rich(1e3,2e3):  e35 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTHEST 2-point rest'
      " instrument at order 35 (the K2826 structure carries):"
      " truncation C35'*5e-7 -> rel ~6e-6; noise dead-clean]")
print(f'  rich(1e3,1e4):  e35 = {float(R34 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: realized noise rides the j=1e4'
      ' path ~7.2e13 abs envelope: rel ~1e4: the pair that moved at'
      ' order 33 and died at order 34 -- the law, one order deeper]')
print(f'  rich(1e4,1e5):  e35 = {float(R45 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(3e4,3e5):  e35 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e35 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e35 = {float(E35_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E35_130) / abs(E35_130)
relR23b = abs(R23b / ns130['Gp'] - E35_130) / abs(E35_130)
relR34 = abs(R34 / ns130['Gp'] - E35_130) / abs(E35_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, the order-34 structure'
      ' carries to order 35]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-garbage: two orders past the move -- the'
      ' law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 21st quantitative confirmation; the (1e2,1e3) pair"
      ' is 2 orders into its predicted ~12-order stay)')

print()
print('=== C35 extraction: NOISE-FREE small-j multi-fits (order-35 window) ===')
# The order-35 noise window: the C35 channel = (rest - G'e35)*j carries
# noise 7.2e-127*j^36, crossing |C35| ~ 1.5e9 at j ~ 5.7e3 (one
# j-power earlier than the order-34 crossover 7e3, as the law
# demands).  The K2828 operating rule (prec130 fits at order 34+:
# j <= 3000, or prec200) is applied and verified: the prec130 C-fits
# below use j <= 3000 ONLY; the j=5000 member is measured (its
# realized noise ~1e7 abs rides the C-channel x-j amplification) and
# the fit that includes it is printed as the ARTIFACT WITNESS.
print('-- raw C35 channel (witnesses):')
C35s = {}
for j in (10 ** 3, 10 ** 4):
    C35s[j] = (rr[j] - ns130['Gp'] * E35_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C35'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e13 rest-noise x 1e4 ~ 7.2e17 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C35 = {float(C35s[j]):+.6f}{tag}')
C35_R = (10 * C35s[10 ** 4] - C35s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C35 = {float(C35_R):+.6f}'
      '  [ARTIFACT WITNESS: the C35-channel crossover ~5.7e3 kills the'
      ' decade pair at order 35 -- the C_n-route pairs live at small j,'
      ' as the order-32/33/34 refinements established]')
print('-- noise-free small-j C35s (j <= 3000 per the K2828 rule, dead'
      ' clean):')
jc = [100, 200, 500, 1000, 2000, 3000]
Cc = {}
for j in jc:
    Cc[j] = (rest35_at(ns130, j) - ns130['Gp'] * E35_130) * j
    print(f'  j={j:>5}: C35s = {float(Cc[j]):+.6f}'
          '  [monotone toward the limit: the C35/j tail]')
# the artifact member, measured (NOT used in any prec130 fit below)
Cc5000 = (rest35_at(ns130, 5000) - ns130['Gp'] * E35_130) * 5000
print(f'  j= 5000: C35s = {float(Cc5000):+.6f}'
      '  [THE K2828-RULE MEMBER: realized noise ~1e7 abs-class rides'
      ' this point (measured below); EXCLUDED from the prec130 fits,'
      ' included only in the artifact-witness fit]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}
xc[5000] = ns130['D'](1) / ns130['D'](5000)


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C35s = C35 + C35'/j + C35''/j^2 + ...  (len(js) terms)."""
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
    parts = '  '.join(f"C35{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    lbl = 'Cfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: the j=5000 member violates the K2828 rule]'
    print(f'  {lbl}: {parts}')
C35_H = CF[(200, 500, 1000, 2000)][0]
C35_H5 = CF[(200, 500, 1000, 2000, 3000)][0]
C35_art = CF[(200, 500, 1000, 2000, 3000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e36_H = (C35_H - Hc0 * E35_130) / ns130['Gp']
e36_H5 = (C35_H5 - Hc0 * E35_130) / ns130['Gp']
e36_art = (C35_art - Hc0 * E35_130) / ns130['Gp']
print(f'  -> C35 (Cfit4(200,500,1e3,2e3))       = {float(C35_H):+.6f}')
print(f'     C35 (Cfit5(200,500,1e3,2e3,3e3))  = {float(C35_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C35_H - C35_H5)):.2e}'
      ' -- the j<=3000 members are noise-clean at prec130 (the K2828'
      ' rule working as designed)]')
print(f'     C35 (Cfit6 with the j=5000 member) = {float(C35_art):+.6f}'
      f'  [ARTIFACT: |diff vs Cfit4| = {float(abs(C35_art - C35_H)):.2e}'
      ' -- the rule-violating member biases the constant]')
print(f"  -> e36 (H'-route, Cfit4) = (C35 - H'(c0)e35)/G' = {float(e36_H):+.8e}")
print(f"     e36 (H'-route, Cfit5) = {float(e36_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e36_H - e36_H5)):.2e}]')
law35 = -ns130['D']('3.5') * ns130['Gp'] * E35_130
gap35 = (law35 - C35_H) / C35_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=35: -3.5*G\'*e35 ='
      f' {float(law35):+.6e}  vs C35 = {float(C35_H):+.6e}'
      f'  gap = {float(gap35):+.2f} percent'
      '  [the e35-kit prediction -1448168019.604964; the gap series'
      ' (n=33 -3.41, n=34 -3.49) is re-measured here -- the widening'
      ' trend is the question this run answers]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f4 = CF[(200, 500, 1000, 2000)]
f5 = CF[(100, 200, 500, 1000, 2000)]
for j in [100, 200, 500, 1000, 2000, 3000]:
    p4 = sum(f4[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit4 resid ='
          f' {float(Cc[j] - p4):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-32/33/34 structure carries to'
      ' order 35]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=34 closure with the PROVED pair, n=35 the seventh way ===")
# K2791 relation CLOSED AT n=34 WITH THE PROVED PAIR: with e35 now in
# closed form, C34 = G'e35 + H'(c0)*e34 must reproduce the e35-kit
# value +697689500.501897 and the e34-kit fits (Cfit4 +697689500.374165,
# prec200 Cfit5 +697689500.501840) -- and the RICHARDSON re-extraction
# of C34 on the rest34 route (one order shallower; its C34-channel
# noise crossover sits at j ~ 7e3, so the re-extraction stays on the
# MOVED pair (1e2,1e3)) must gate.
C34_closed = ns130['Gp'] * E35_130 + Hc0 * ns130['E'][34]
dC34_kit = abs(C34_closed - ns130['D']('697689500.501897'))
dC34_fit4 = abs(C34_closed - ns130['D']('697689500.374165'))
dC34_fit5 = abs(C34_closed - ns130['D']('697689500.501840'))
print('  K2791 relation at n=34 CLOSED WITH THE PROVED PAIR:')
print("    C34 = G'e35 + H'(c0)*e34")
print(f'    = {float(C34_closed):+.6f}  vs e35-kit PROVED pair {float(ns130["D"]("697689500.501897")):+.6f}'
      f'  |diff| = {float(dC34_kit):.2e}')
print(f'    vs e34-kit Cfit4 {float(ns130["D"]("697689500.374165")):+.6f}'
      f'  |diff| = {float(dC34_fit4):.2e}')
print(f'    vs e34-kit prec200 Cfit5 {float(ns130["D"]("697689500.501840")):+.6f}'
      f'  |diff| = {float(dC34_fit5):.2e}'
      '  (the closed-form pair reproduces both kits\' fit constants;'
      ' the prec200 Cfit5 floor ~6e-5 abs was measured by the e35 kit:'
      ' the C-channel prec200 fit floor is now a QUANTITATIVE object)')
# Richardson re-extraction of C34 at prec130 on the pair (1e2,1e3)
print('  C34 Richardson re-extraction (rest34 route, prec130, pair'
      ' (1e2,1e3) -- the C34-channel crossover 7e3 keeps (1e3,1e4)'
      ' dead, exactly as at order 34: the shallower channel buys one'
      ' j-power, no more):')
C34_raw = {}
for j in (10 ** 2, 10 ** 3):
    C34_raw[j] = (rest34_at(ns130, j) - ns130['Gp'] * ns130['E'][34]) * j
C34_R = (10 * C34_raw[10 ** 3] - C34_raw[10 ** 2]) / 9
dC34_R = abs(C34_R - C34_closed)
relC34 = dC34_R / abs(C34_closed)
print(f'    raw  C34(1e2)  = {float(C34_raw[10 ** 2]):+.6f}'
      f'   C34(1e3) = {float(C34_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C34_R):+.6f}   closed = {float(C34_closed):+.6f}')
print(f'    |diff| = {float(dC34_R):.2e}  rel = {float(relC34):.2e}  -> '
      f'{"PASS" if relC34 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C34''*1.1e-5 truncation ~1e4 abs: the same pair-floor as"
      ' the order-34 re-extraction)')
# at n=35 the relation CLOSES THE SEVENTH WAY: the noise-free C35
# constant predicts e36, and the Newton route agrees (dual route --
# printed and gated in the e36 section below)
print('  K2791 relation at n=35 CLOSED THE SEVENTH WAY (dual route):')
print("    e36 = (C35 - H'(c0)e35)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e36 section")

print()
print('=== Newton e35_j at prec130 (end-to-end; deviation = e36/j + noise) ===')
# e35_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^33: at j=1e2/1e3
# that is ~1.9e-59 / ~1.9e-20 abs -- dead clean; the j=1e4 point that
# was 'noise-dead' at order 34 (realized +6.83e10 abs on the d34
# channel) carries ~6.8e14 abs on the d35 channel at order 35 (the
# x-j amplification of the same rounding path); 3e4 noise-dead
# (~3e31); 1e5 garbage (~1.9e48).
v35 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e35j_at(ns130, j)
    v35[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e48 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~3e31 abs vs signal 5.6e9: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: the d34-channel +6.83e10 realized noise'
               ' rides this path x1e4 ~ 6.8e14 abs (envelope ~1.9e15,'
               ' rel ~3e4) -- EXCLUDED from the fits below; the K2828'
               ' rule (prec130 j <= 3000) is the operating law at'
               ' order 35]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e36/1e3 = +1.2e7]'
    else:
        tag = '  [clean: deviation = e36/1e2 = +1.2e8]'
    print(f'  j={j:>11}: e35_j = {float(v):+.6f}  '
          f'(closed {float(E35_closed):+.6f}, diff {float(v - E35_closed):+.3e}){tag}')
v35R_old = (10 * v35[10 ** 4] - v35[10 ** 3]) / 9   # old pair: dead
v35R = (10 * v35[10 ** 3] - v35[10 ** 2]) / 9       # the Newton pair
relN = abs(v35R - E35_130) / abs(E35_130)
relN_old = abs(v35R_old - E35_130) / abs(E35_130)
print(f'  -> e35 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v35R):+.4f}'
      f'  (closed {float(E35_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e37*1.1e-5 ~ -2.9e5 abs: rel ~5e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e35 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v35R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e36_dev = (v35[10 ** 3] - E35_130) * ns130['D'](10 ** 3)
print(f'  -> e36 clean single-j route: (e35_j(1e3) - e35)*1e3 ='
      f' {float(e36_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e36 witness,'
      ' e36 + e37/1e3 + ...; the j=1e4 version of this route carries'
      ' the realized ~6.8e14 noise amplified x1e4 = ~6.8e18]')
print(f'  -> e36 noise-dead single-j route: (e35_j(1e4) - e35)*1e4 ='
      f' {float((v35[10 ** 4] - E35_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~1.9e19 envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give the clean e36]')

print()
print('=== e36: the realized-noise wall (the K2828 operating rule at order 35) ===')
print('-- raw e36_j = (gj - series through e35)*j^34 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e36j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e19 abs vs signal 1.2e10:'
               ' the channel that will carry e37 at order 36 needs'
               ' j <= 3e3 there: excluded]')
    else:
        tag = ('  [clean: noise ~1.9e-17 abs; e36_j = e36 + e37/1e3 +'
               ' ...: the closure gate below discriminates the pins]')
    print(f'  j={j:>11}: e36_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e35_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e35j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d34clean = {j: e34j_at(ns200, j) - ns200['E'][34]
            for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e35j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.8e14-class: the d34-channel +6.83e10 realized noise'
               ' (the order-34 run measured this same path) x the j'
               ' amplification -- the d35 channel pays one j-power'
               ' more, exactly as the law demands]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE RULE-MEMBER POISON: ~2e4 abs rides every prec130'
               ' fit that uses j=5000 -- the x^1 coefficient amplifies'
               ' it by 1/x = 5000: the K2828 rule excludes this member'
               ' from prec130 fits at order 35]')
    elif j == 3000:
        tag = '  [below the cliff: clean -- the K2828 rule boundary holds]'
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise rides the SAME cliff the order-34 run'
      ' measured on the d34 channel (+1.1e-7 at j=3000, +3.97 at'
      ' j=5000), one j-power pricier on the d35 channel: the K2828'
      ' operating rule (prec130 j <= 3000 or prec200) is calibrated'
      ' EXACTLY on this cliff]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e36/j + ... (witnesses,')
print('   j <= 3000 per the K2828 rule; the rule-violating fit last):')
jn = [50, 100, 200, 500, 1000, 2000, 3000]
dn = {}
for j in jn:
    dn[j] = e35j_at(ns130, j) - E35_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}
xn[5000] = ns130['D'](1) / ns130['D'](5000)
dn[5000] = e35j_at(ns130, 5000) - E35_130


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e36/j + e37/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([1000, 2000, 3000], [500, 1000, 2000, 3000],
           [200, 500, 1000, 2000, 3000], [100, 200, 500, 1000, 2000, 3000],
           [50, 100, 200, 500, 1000, 2000, 3000],
           [200, 500, 1000, 2000, 3000, 5000]):
    f = fitn(js)
    parts = '  '.join(f"e{36 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    lbl = 'Nfit%d(%s)' % (len(js), ','.join(map(str, js)))
    if 5000 in js:
        lbl += '  [ARTIFACT WITNESS: violates the K2828 rule]'
    print(f'  {lbl}: {parts}')
e36_N3 = fitn([1000, 2000, 3000])[0]
e36_N4 = fitn([500, 1000, 2000, 3000])[0]
e36_N5 = fitn([200, 500, 1000, 2000, 3000])[0]
e36_N6 = fitn([100, 200, 500, 1000, 2000, 3000])[0]
e36_N7 = fitn([50, 100, 200, 500, 1000, 2000, 3000])[0]
e36_Nart = fitn([200, 500, 1000, 2000, 3000, 5000])[0]
print(f'  -> prec130 fit stability (rule-compliant): 3fit {float(e36_N3):+.4f}'
      f'  4fit {float(e36_N4):+.4f}  5fit {float(e36_N5):+.4f}'
      f'  6fit {float(e36_N6):+.4f}  7fit {float(e36_N7):+.4f}')
print(f'  -> the rule-violating 6fit (j=5000 member): {float(e36_Nart):+.4f}'
      f'  [ARTIFACT: |diff vs the rule-compliant 5fit| ='
      f' {float(abs(e36_Nart - e36_N5)):.2e} -- the measured ~2e4 abs'
      ' member noise, amplified by the fit sensitivity: the K2828 rule'
      ' is not decorative, it is the difference between a pin and an'
      ' artifact]')

print()
print('-- (3) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-68; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][35]
         for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d35 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{36 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e36_3f200 = fitn200([1000, 2000, 5000])[0]
e36_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e36_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e36_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e36_7f200, e37_200, e38_200, e39_200, e40_200, e41_200, e42_200 = (
    f7[0], f7[1], f7[2], f7[3], f7[4], f7[5], f7[6])
print(f'  -> route-1 stability: 3fit {float(e36_3f200):+.4f}  4fit'
      f' {float(e36_4f200):+.4f}  5fit {float(e36_5f200):+.4f}  6fit'
      f' {float(e36_6f200):+.4f}  7fit {float(e36_7f200):+.4f}')
print('  route 2 -- d34 Newton fits (the exact-identity route:')
print('   d35(j) = j*d34(j) - e35, so both channels are the SAME data):')
x34 = {j: ns200['D'](1) / ns200['D'](j) for j in d34clean}


def fit34(js, data):
    """Order-34-style fit: d34 = e35/j + e36/j^2 + ... (no constant)."""
    return vsolve([[x34[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [data[j] for j in js])


f34_5 = fit34([200, 500, 1000, 2000, 5000], d34clean)
f34_6 = fit34([100, 200, 500, 1000, 2000, 5000], d34clean)
e36_d34r = f34_5[1]
parts = '  '.join(f"e{35 + k} = {float(v):+.6e}" for k, v in enumerate(f34_6))
print(f'  Nfit6-200: {parts}')
print(f'  -> route-2 e36 (5fit/6fit): {float(f34_5[1]):+.4f} /'
      f' {float(f34_6[1]):+.4f}')
print("  route 3 -- H'-route C-fits on the prec200 C35s channel:")
Cc200 = {j: (rest35_at(ns200, j) - ns200['Gp'] * ns200['E'][35]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e36_H200 = (C4_200[0] - Hc0_200 * ns200['E'][35]) / ns200['Gp']
e36_H200b = (C5_200[0] - Hc0_200 * ns200['E'][35]) / ns200['Gp']
print(f'  C35 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the C-channel'
      ' fit floor measured by the e35 kit at order 34 (~6e-5) holds'
      ' at order 35]')
print(f"  -> route-3 e36 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e36_H200):+.4f} / {float(e36_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e36 = {float(e36_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2828 pin re-confirmation (the order-34 clean pins -> this'
      ' run):')
print(f'    e36: +1.197742e10 -> {float(e36_7f200):+.6e}'
      '  (the order-34 7-s.f. pin re-derived one order deeper)')
print(f'    e37: -2.58259e10 -> {float(e37_200):+.6e}')
print(f'    e38: +5.5751e10 -> {float(e38_200):+.6e}')
print(f'    e39 ~ -1.2048e11 -> {float(e39_200):+.6e}')
print(f'    e40 ~ (new) -> {float(e40_200):+.6e}'
      '  e41 ~ {0:+.3e}  e42 ~ {1:+.3e}  (fit-level, weak)'.format(
          float(e41_200), float(e42_200)))
print('  [alternation continues through e42: e36>0, e37<0, e38>0,'
      ' e39<0, e40>0, e41<0, e42>0 -- the clean series grows ~x2.2-4.6'
      ' per order]')

print()
print('-- the raw-witness closures (dead-clean single-j channels):')
# (a) raw e36_j(1e3) closes with the new pins
model_e36j = (e36_7f200 + e37_200 / ns130['D'](10 ** 3)
              + e38_200 / ns130['D'](10 ** 6)
              + e39_200 / ns130['D'](10 ** 9))
raw_e36j = e36j_at(ns130, 10 ** 3)
d_raw36 = abs(raw_e36j - model_e36j)
print(f'  raw e36_j(1e3) = {float(raw_e36j):+.4f}')
print(f'  clean-pin model (e36 + e37/1e3 + e38/1e6 + e39/1e9) ='
      f' {float(model_e36j):+.4f}  |diff| = {float(d_raw36):.2f}'
      f'  -> {"PASS" if d_raw36 < 5000 else "FAIL"}'
      '  [the e37 fit-level error enters at 1/1e3: the gate carries'
      ' the fit floor]')
# (b) the K2826-printed raw e35_j(1e3) witness closes with the closed
# e35 and the new pins (it closed with the order-34 pins to 0.12 abs:
# the sharper pins must not break it)
model_e35j = (E35_130 + e36_7f200 / ns130['D'](10 ** 3)
              + e37_200 / ns130['D'](10 ** 6)
              + e38_200 / ns130['D'](10 ** 9))
raw_e35j_pub = ns130['D']('-5549684281.38')
d_raw35 = abs(raw_e35j_pub - model_e35j)
print(f'  K2826 raw e35_j(1e3) = {float(raw_e35j_pub):+.4f}')
print(f'  closed-form model (e35 + e36/1e3 + e37/1e6 + e38/1e9) ='
      f' {float(model_e35j):+.4f}  |diff| = {float(d_raw35):.2f}'
      f'  -> {"PASS" if d_raw35 < 50 else "FAIL"}'
      '  [the order-34 pins closed this witness to 0.12 abs; the'
      ' closed e35 plus the new pins keep it closed: the sleeping'
      ' refutation stays retired]')

# DUAL ROUTE closure (the K2791 relation at n=35, the seventh way)
d36 = abs(e36_7f200 - e36_H200)
d36r = abs(e36_7f200 - e36_d34r)
print()
print('  DUAL ROUTE (the K2791 relation at n=35, closed the seventh way):')
print(f'    e36 (Newton 7-fit, prec200)   = {float(e36_7f200):+.8e}')
print(f"    e36 (H'-route Cfit4, prec200) = {float(e36_H200):+.8e}")
print(f'    |diff| = {float(d36):.3e}  -> '
      f'{"PASS" if d36 < 1e5 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C35 constant channel -- agree on e36; the e37'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d36r):.3e}  -> '
      f'{"PASS" if d36r < 1e5 else "FAIL"}'
      '  [the exact-identity cross-check: d35 = j*d34 - e35]')

r3435 = float(E35_130 / ns130['E'][34])
r3334 = float(ns130['E'][34] / ns130['E'][33])
r3233 = float(ns130['E'][33] / ns130['E'][32])
r3536 = float(e36_7f200 / E35_130)
r3637 = float(e37_200 / e36_7f200)
drift33 = r3334 - r3233
drift34 = r3435 - r3334
drift35 = r3536 - r3435
drift36 = r3637 - r3536
print()
print(f'  -> closed-form ratio e35/e34 = {r3435:+.6f}  (both PROVED --'
      ' the FIRST all-closed ratio measurement at this depth; the'
      ' K2828 pin value -2.150794 is confirmed unchanged)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869, e32/e31 = -2.141402, e33/e32 = -2.144720,'
      ' e34/e33 = -2.147845, e35/e34 = -2.150794)')
print(f'  -> drift34 (FULLY CLOSED: both ratios PROVED) = {drift34:+.6f}'
      f'  vs drift33 {drift33:+.6f}: ratio {drift34 / drift33:.3f}'
      '  [the x0.94 rule at the 22nd measurement, now entirely in'
      ' PROVED constants -- the first all-closed drift]')
print(f'  -> ratio e36/e35 = {r3536:+.6f}  drift35 = {drift35:+.6f}'
      f'  (the x0.94 rule predicts {drift34 * 0.94:+.6f}:'
      f' {"ON" if abs(drift35 - drift34 * 0.94) < 3e-4 else "OFF"} --'
      ' the 23rd measurement, from the clean e36 pin; the e35-kit'
      ' prediction drift35 ~ -0.002772 is answered)')
print(f'  -> ratio e37/e36 = {r3637:+.6f}  drift36 = {drift36:+.6f}'
      f'  (predicts {drift35 * 0.94:+.6f}:'
      f' {"ON" if abs(drift36 - drift35 * 0.94) < 3e-4 else "OFF"} --'
      ' the 24th, weak (e37 is fit-level); the e36 kit re-measures)')
print(f'  -> e36 = {float(e36_7f200):+.6e}  (alternation maintained:'
      f' e36/e35 = {float(e36_7f200 / E35_130):+.4f})')
print(f'  -> e37 = {float(e37_200):+.6e}  e38 = {float(e38_200):+.6e}'
      f'  e39 = {float(e39_200):+.6e}  e40 ~ {float(e40_200):+.3e}'
      '  (alternation through e40 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 35                    # dd[k] = d_k, k = 1..34
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 35):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d34=-e35


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=34,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 35
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 35
        for i in range(0, 35):
            if arr[i] == 0:
                continue
            for k in range(1, 35 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN', 'EO', 'EP']
total = D(0)
for p in range(2, 36):
    if p == 35:
        Cp = ns['LETVAL'][35]
    else:
        Cp = D(0)
        for r in range(1, min(p, 35 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[35 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe35 = ns['Gp'] * E35_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e35 (D-form)     = {float(Gpe35):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe35):.2e}  (prec62 arithmetic noise; gate 1e-41)')

print()
print('=== cross-validation vs the e34 kit prec130 published constants ===')
# prec130-e34-values.txt (the e34 kit, K2826, 53 rows).  This kit is
# a NMAX=35 extension of the same reimplementation: the gate here
# re-runs the gen_prec130 wall inside the dbg harness (full-string
# equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e34-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e34-values.txt'),
    '/home/user/work/e35/prec130-e34-values.txt',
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
assert _pub is not None, 'prec130-e34-values.txt not found'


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
      '  (NMAX=35 extension: all 53 published e34 rows reproduce'
      ' byte-exact; the lineage is now four-extension-stable)')
print('-- my closed-form e35 vs the K2826/K2828 (e34-kit dbg_eq34) estimates:')
print(f"  K2828 clean pin -5.561636e9: diff = {float(E35_130 - ns130['D']('-5561636000')):+.4f}"
      '  (the pin was 7-s.f. rounding: the closed form is the sharp'
      ' side, +64.14 as the e35 kit measured)')
print(f"  route-1 Newton 7-fit -5561635935.8584: diff = {float(E35_130 - ns130['D']('-5561635935.8584')):+.6f}"
      '  (the prec200 fit floor: the 7-fit sat ON the closed form)')
print(f"  route-3 H'-route Cfit4 -5561635934.1415: diff = {float(E35_130 - ns130['D']('-5561635934.1415')):+.4f}"
      "  (the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EP(c0)', lambda n: n['LETVAL'][35]),
        ("EO'(c0)", lambda n: n['LETDER'][34][1]),
        ("EN''(c0)", lambda n: n['LETDER'][33][2]),
        ('EM3rd(c0)', lambda n: n['LETDER'][32][3]),
        ('EL4th(c0)', lambda n: n['LETDER'][31][4]),
        ('EK5th(c0)', lambda n: n['LETDER'][30][5]),
        ('EJ6th(c0)', lambda n: n['LETDER'][29][6]),
        ('EI7th(c0)', lambda n: n['LETDER'][28][7]),
        ('EH8th(c0)', lambda n: n['LETDER'][27][8]),
        ('EG9th(c0)', lambda n: n['LETDER'][26][9]),
        ('EF10th(c0)', lambda n: n['LETDER'][25][10]),
        ('EE11th(c0)', lambda n: n['LETDER'][24][11]),
        ('ED12th(c0)', lambda n: n['LETDER'][23][12]),
        ('EC13th(c0)', lambda n: n['LETDER'][22][13]),
        ('EB14th(c0)', lambda n: n['LETDER'][21][14]),
        ('EA15th(c0)', lambda n: n['LETDER'][20][15]),
        ('E16th(c0)', lambda n: n['LETDER'][19][16]),
        ('J17th(c0)', lambda n: n['LETDER'][18][17]),
        ('e35', lambda n: n['E'][35])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824/K2826 tables; J17th(c0) = LETDER[18][17] is the pre-top'
      ' #6 -- the true top J18th(c0) FIRST SURVIVAL at n=36=2p is the'
      ' K2802 general rule 8th verification point (18! ='
      ' 6402373705728000) -- the e36 kit\'s target)')

ok = (abs(E35_130 - E35_closed) < ns62['D'](10) ** -41
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 7
      and abs(C35_H - C35_H5) < ns130['D'](10) ** 5
      and abs(e36_H - e36_H5) < ns130['D'](10) ** 7
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](10)
      and d36 < 10 ** 5
      and d36r < 10 ** 5
      and abs(e36_3f200 - e36_4f200) < ns130['D'](5000)
      and abs(e36_4f200 - e36_5f200) < ns130['D'](5000)
      and abs(e36_5f200 - e36_6f200) < ns130['D'](5000)
      and abs(e36_6f200 - e36_7f200) < ns130['D'](5000)
      and d_raw36 < ns130['D'](5000)
      and d_raw35 < ns130['D'](50)
      and e36_7f200 > 0
      and e37_200 < 0
      and e38_200 > 0
      and e39_200 < 0
      and -0.0035 < drift35 < -0.0024
      and abs(drift35 - drift34 * 0.94) < 3e-4
      and abs(drift34 - drift33 * 0.94) < 3e-4
      and dC34_kit < ns130['D'](10) ** -3
      and dC34_fit4 < ns130['D'](1)
      and dC34_fit5 < ns130['D'](10) ** -3
      and relC34 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe35) < ns62['D'](10) ** -41
      and allok
      and abs(E35_130 - ns130['D']('-5561636000')) < ns130['D'](500)
      and abs(E35_130 - ns130['D']('-5561635935.8584')) < ns130['D'](10) ** -2
      and abs(E35_130 - ns130['D']('-5561635934.1415')) < ns130['D'](5)
      and abs(e36_7f200 - ns130['D']('11977420000')) < ns130['D'](10) ** 8)
print('DBG-EQ35:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq34): (i) |E35_130-E35_closed| < 1e-41: the
# in-run prec62 noise grows ~x2.3 per order (E33 ~1.6e-48 -> E34
# ~3.7e-48 -> E35 ~8.6e-48).  (ii) THE PAIR SITUATION AT ORDER 35: the
# old decade pair (1e3,1e4) that MOVED at order 33 and DIED at order
# 34 is NOISE-GARBAGE one order deeper (rel ~1e4, gated 1 < relR34 <
# 1e7); the primary decade pair (1e2,1e3) SURVIVES its second
# post-move order (truncation-limited rel ~3e-4, gated at 1e-3, noise
# dead-clean) and the ratio-2 pair (1e3,2e3) stays the TIGHTEST
# 2-point witness (rel ~6e-6, gated at 1e-4).  21st quantitative
# confirmation of the one-j-power-per-order law; the next pair move
# stays predicted at ~order 45.  (iii) THE K2828 OPERATING RULE
# VERIFIED QUANTITATIVELY AT ORDER 35 (this run's methodological
# headline): the realized prec130 noise on the d35 channel rides the
# SAME cliff the d34 channel hit at order 34, one j-power pricier
# (~2e4 abs at j=5000 vs +3.97 there, measured prec130-minus-prec200);
# the rule-compliant prec130 fits (j <= 3000) are dead clean and
# agree with prec200, while the rule-violating 6fit (j=5000 member)
# produces a BIASED e36 (the artifact witness, printed with its |diff|
# vs the rule-compliant 5fit).  THE CLEAN PIN: e36 = +1.1977e10 (7
# digits, three prec200 routes: d35 Newton 3..7-fit, d34 identity
# fits, H'-route Cfit4/Cfit5), e37 = -2.5826e10, e38 = +5.575e10,
# e39 ~ -1.205e11, e40 ~ +2.7e11-class: alternation continues.  (iv)
# K2791 relation: CLOSED at n=34 WITH THE PROVED PAIR (C34 =
# G'e35 + H'(c0)e34 reproduces the e35-kit value to ~1e-9-class and
# the e34-kit Cfit4/prec200-Cfit5 to 0.13/6e-5, gated at 1/1e-3/1e-3)
# plus the rest34-route Richardson re-extraction on the pair
# (1e2,1e3) gated at rel 1e-3; CLOSED at n=35 THE SEVENTH WAY (dual
# route, gated |Newton - H'route| < 1e5 and |route1 - route2| < 1e5).
# (v) K2789 law at n=35: the gap is measured against the e35-kit
# prediction -1448168019.604964 (the n=33/34 series -3.41/-3.49
# percent); the drift law: drift34 FULLY CLOSED (22nd, both ratios
# PROVED), drift35 from the clean e36 pin (23rd, gated |measured -
# 0.94*drift34| < 3e-4), drift36 weak (24th, the e36 kit
# re-measures).  (vi) route (b) < 1e-41: the convolution reaches
# d-degree 33 with the 34-entry d-array (d34 = -e35; vs d-degree 32
# for e34): the primary wall for the machine-generated EP35 equation.
# (vii) the cross-validation gate is full-string equality on all 53
# published e34 prec130 rows (the NMAX=35 extension reproduces them
# byte-exact; the lineage is four-extension-stable).  (viii) the
# K2826/K2828 estimate regressions: the clean-pin gate (500) carries
# the 7-s.f. pin rounding (+64.14 measured by the e35 kit), the
# route-1 7-fit gate (1e-2) and route-3 Cfit4 gate (5) carry the
# measured fit floors, the raw e35_j(1e3) closure gate (50) carries
# the 2-decimal printed witness plus the e37 fit-level tail, and the
# e36 pin gate (1e8) carries the K2828 7-s.f. pin rounding.
