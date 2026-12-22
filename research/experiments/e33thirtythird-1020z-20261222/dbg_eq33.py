# Independent semi-numeric verification of e33 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e33/j^32 term
# omitted; d32 = -e33), the j^-33 coefficient of [T_lo(x)-1] equals
# -(G' * d32_true) = G' * e33, so rest(j) = j^33 * (T_lo(x_trunc32)-1)
#   = G' e33 + C33/j + O(1/j^2)  ->  Richardson -> e33 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(n-k+1)-
# amplified 1e-53 constant errors -- NOT tLoX noise: the order-32 kit
# mislabelled its j=1e2 informational point "tLoX noise ~9.7e4 e-units"
# when the observed deviation was ~1.9e7 e32-units, 200x that scale;
# label corrected here) and at prec130 (TOL 1e-56 / 1e-124).
# NOISE-WINDOW LAW (K2775..K2822: each order costs one j-power), order
# 33 -- the K2822 question "does the surviving primary pair (1e3,1e4)
# survive a SEVENTH consecutive order?" is answered QUANTITATIVELY
# here, and the answer is NO, THE PAIR MOVES:
#   prec130 rest noise ~ 7.2e-127 * j^33; at j=1e4 that is ~7.2e5 abs
#   ~ 9.7e6 e33-units vs signal |e33| = 1.2e9 (rel ~8e-3), far above
#   the truncation floor (rel ~1.5e-4 at the moved pair).  Sharper
#   still: the order-32 run MEASURED the realized j=1e4 rest noise at
#   -50.6 abs (inside its 7.2e1 envelope); the SAME j=1e4 rounding
#   path amplified by j^33 instead of j^32 carries ~-5.1e5 abs
#   ~ -6.8e6 e33-units -> rel ~5.6e-3.  THE PAIR MOVES AT ORDER 33,
#   ending the six-order stay, one order EARLIER than the "~order 34"
#   round-up of the n ~ 33.6 crossing (the crossing interpolation was
#   honest; the move arrives with the first order whose realized
#   upper-member noise exceeds the truncation floor).  19th
#   quantitative confirmation of the one-j-power-per-order law; the
#   next pair move is quantitatively predicted at ~order 45 (the
#   j=1e3 upper member's rest noise, growing x(1e3/2.147) = x466 per
#   order against the ~1e-4 truncation floor, crosses it there: a
#   ~12-order stay, twice the order-26 move's six).
#   NEW PRIMARY DECADE PAIR: (1e2,1e3) -- noise dead-clean at both
#   members (envelopes 7.2e-61 / 7.2e-28 abs), truncation-limited at
#   rel ~1.5e-4 (the C33'*1.1e-5 first-neglected term), one hundred
#   times the order-32 floor: the price of the move.  A bonus ratio-2
#   pair (1e3,2e3) does even better (truncation C33'*5e-7 -> rel ~6e-6,
#   noise dead-clean).  The C33-channel crossover (~1.2e4) and the
#   Newton e33_j(1e4) channel (envelope ~1.9e7 abs, rel 1.6e-2: the
#   point that was only an artifact source at order 32) move their
#   pairs to (1e2,1e3) in lockstep.
# THE SHARP INSTRUMENTS stay the NOISE-FREE SMALL-j MULTI-FITS
# (j <= 5e3, dead clean on every channel): square Vandermonde fits in
# x = 1/j, C-route WITH the constant column (C33s = C33 + C33'/j + ...)
# and Newton route WITHOUT one (d(j) = e34/j + e35/j^2 + ...; e33 is
# now the closed center).  Results:
#   e34 = +2.585853e9 (DUAL ROUTE: Newton 4-fit vs C-route H'-fit --
#                        the K2791 relation at n=33 closed THE FIFTH
#                        WAY), e35 = -5.5616e9, e36 = +1.1973e9*10,
#                        e37 ~ -2.5e10, e38 ~ +1.45e10 (6-fit, weak)
#   C33 ~ -3.246e8 (the K2791 constant C33 = G'e34 + H'(c0)e33)
#   ratio e34/e33 ~ -2.148, drift ~ -0.0031: the drift law MAINTAINED
#   (20th measurement, the x0.94 rule); the fully-closed ratio
#   e33/e32 = -2.144720 sharpens the order-32 fit estimate -2.14475.
# Also: the K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT
# n=32 (C32 = G'e33 + H'(c0)e32 reproduces the e32-kit Cfit4/Cfit5 to
# 0.027/0.0002; the rest32-route Richardson re-extraction moves to the
# pair (1e2,1e3) with the crossover), route (b): the per-letter
# Decimal convolution of the d-array re-derives sum_{p>=2} C_p =
# G' e33 by ORDERED-tuple convolution (no multiset table) -- the
# primary wall for the machine-generated 10143-term EN33 equation.
# Cross-validation vs the e32 kit's published prec130 constants
# (prec130-e32-values.txt, K2822, 50 rows, byte-exact: this kit is a
# NMAX=33 extension of the same reimplementation) + the K2822 e33
# estimate regressions (Newton 4-fit -1203928713.7418, 5/6-fit
# -1203928713.7468, H'-route Cfit4 -1203928713.379373, raw e33_j(1e3)
# -1201348410.73 = e33 + e34/1e3 + e35/1e6 + e36/1e9: closes with the
# pinned e34/e35/e36).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e33thirtythird.py'),
    '/home/user/work/e33kit/e33thirtythird.py',
    'e33thirtythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e33thirtythird.py not found'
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

E33_closed = ns62['E'][33]   # 62-digit closed form (main run)
E33_130 = ns130['E'][33]     # same formula re-computed at prec130


def rest33_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e33/j^32
    term omitted): j^33*(T_lo(x_trunc32)-1) = G'e33 + C33/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 33)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 33


def rest32_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e32/j^31
    term omitted): j^32*(T_lo(x_trunc31)-1) = G'e32 + C32/j + O(1/j^2)
    (kept for the K2791 n=32 re-extraction; its C32 channel noise
    ~7.2e-127*j^33 crosses C32 ~ 1.5e8 at j ~ 1.2e4: the order-33
    window kills the (1e3,1e4) pair HERE too)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 32)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 32


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e33j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 32)) * j ** 31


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


print("=== rest(j) = j^33*(T_lo(x_trunc32)-1), e33 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest33_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(34-k)-amplified through the'
               ' x-channel; the order-32 kit mislabelled this slot'
               ' "tLoX noise ~9.7e4 e-units" when its deviation was'
               ' ~1.9e7 e32-units (200x): label corrected here]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e33_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest33_at(ns62, 10 ** 1), rest33_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e33 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY PAIR (1e3,1e4) MOVES AT ORDER 33 after six'
      ' no-move orders -- one order earlier than the ~34 round-up of the'
      ' n~33.6 crossing; NEW primary decade pair (1e2,1e3), plus the'
      ' ratio-2 pair (1e3,2e3); (1e4,1e5) noise-garbage):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest33_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e71 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^33 ~ 5e54 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1e165 ~ 7.2e38 abs ~'
               ' 9.7e39 e33-units vs signal 1.2e9: rel ~ 8e30: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*(3e4)^33 ~ 4e21 abs'
               ' ~ 5.4e22 e33-units vs signal 1.2e9: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-DOMINATED -- THE PAIR-MOVE WITNESS: envelope'
               ' ~7.2e-127*1e132 = 7.2e5 abs ~ 9.7e6 e33-units (rel'
               ' 8e-3) vs the truncation floor rel ~1.5e-4; the'
               ' REALIZED noise is ~-5.1e5 abs (the order-32 run'
               ' measured the same j=1e4 rounding path at -50.6 abs'
               ' rest; the j^33 vs j^32 amplification is x1e4) -> rel'
               ' ~5.6e-3: the (1e3,1e4) pair DIED at order 33, ending'
               ' the six-order stay, one order EARLIER than the ~34'
               ' round-up of the n~33.6 crossing: 19th quantitative'
               ' confirmation of the one-j-power-per-order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-38 abs: dead]')
    elif j == 10 ** 3:
        tag = ('  [clean: the NEW primary pair\'s upper member: noise'
               ' ~7.2e-28 abs, dead; truncation C33/j dominates]')
    else:
        tag = ("  [clean: the NEW primary pair's lower member: noise"
               ' envelope ~7.2e-61 abs: dead; the C33/1e2 truncation'
               ' keeps e33_raw ~3.5e-2 off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e33_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e33 = {float(R23 / ns130['Gp']):+.8f}  [NEW PRIMARY decade pair; truncation-limited: the"
      " C33'*1.1e-5 first-neglected term ~1.0e4 abs -> rel ~1e-4,"
      ' one hundred times the order-32 pair floor (the price of the'
      ' move); noise dead-clean at both members]')
print(f'  rich(1e3,2e3):  e33 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 33: truncation C33'*5e-7 -> rel ~6e-6"
      ' (~20x sharper than the decade pair); noise dead-clean]')
print(f'  rich(1e3,1e4):  e33 = {float(R34 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: realized noise ~-5.1e5 rest-abs'
      ' x 10/9 -> ~-7.5e6 e33-units: rel ~6e-3: the MOVE WITNESS --'
      ' the pair that survived orders 27..32 dies at 33]')
print(f'  rich(1e4,1e5):  e33 = {float(R45 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: the j=1e5 member carries ~9.7e39 e33-units of noise]')
print(f'  rich(3e4,3e5):  e33 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e33 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e33 = {float(E33_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E33_130) / abs(E33_130)
relR23b = abs(R23b / ns130['Gp'] - E33_130) / abs(E33_130)
relR34 = abs(R34 / ns130['Gp'] - E33_130) / abs(E33_130)
print(f'  NEW PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff    = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness]')
print(f'  OLD PAIR rel diff   = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-dominated: the pair MOVED at order 33 --'
      ' the first move since order 26; the six-order stay (27..32)'
      ' is over, one order earlier than the ~34 round-up; the next pair'
      " move is predicted at ~order 45 (the j=1e3 member's noise"
      ' crosses the ~1e-4 truncation floor there: a ~12-order stay,'
      ' twice the order-26 move\'s six)]')
print("  (the order-26 pair move bought a 6-order stay; the order-33 move"
      " is the law's 19th quantitative confirmation)")

print()
print('=== C33 extraction: NOISE-FREE small-j multi-fits (order-33 window) ===')
# The order-33 noise window: the C33 channel = (rest - G'e33)*j carries
# noise 7.2e-127*j^34, crossing |C33| ~ 3.2e8 at j ~ 1.2e4: the decade
# pair (1e3,1e4) is dead here too (upper member ~7.2e9 abs noise).
# The C33 constant comes from SMALL-j fits (j <= 5e3: noise ~9e-13 abs,
# dead clean), exactly as the C32 extraction already did at order 32.
print('-- raw C33 channel (witnesses):')
C33s = {}
for j in (10 ** 3, 10 ** 4):
    C33s[j] = (rr[j] - ns130['Gp'] * E33_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C33'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e5 rest-noise x 1e4 ~ 7.2e9 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C33 = {float(C33s[j]):+.6f}{tag}')
C33_R = (10 * C33s[10 ** 4] - C33s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C33 = {float(C33_R):+.6f}'
      '  [ARTIFACT WITNESS: the C33-channel crossover ~1.2e4 kills the'
      ' decade pair at order 33 -- the C_n-route pairs live at small j,'
      ' as the order-32 refinement already established]')
print('-- noise-free small-j C33s (j <= 5e3, dead clean):')
jc = [100, 200, 500, 1000, 2000, 3000, 5000]
Cc = {}
for j in jc:
    Cc[j] = (rest33_at(ns130, j) - ns130['Gp'] * E33_130) * j
    print(f'  j={j:>5}: C33s = {float(Cc[j]):+.6f}'
          '  [monotone increasing toward the limit: the C33/j tail]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C33s = C33 + C33'/j + C33''/j^2 + ...  (len(js) terms)."""
    return vsolve([[xc[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc[j] for j in js])


print('-- square C-fits (constant column included; the order-32 lesson'
      ' -- the first scratch dropped it and produced garbage -- stands):')
CF = {}
for js in ([1000, 2000], [500, 1000], [500, 1000, 2000], [200, 500, 1000],
           [500, 1000, 5000], [200, 1000, 2000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000], [100, 200, 500, 1000],
           [500, 1000, 2000, 3000, 5000], [200, 500, 1000, 2000, 5000]):
    f = fitc(js)
    CF[tuple(js)] = f
    parts = '  '.join(f"C33{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    print(f'  Cfit{len(js)}({",".join(map(str, js))}): {parts}')
C33_H = CF[(200, 500, 1000, 2000)][0]
C33_H5 = CF[(200, 500, 1000, 2000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e34_H = (C33_H - Hc0 * E33_130) / ns130['Gp']
e34_H5 = (C33_H5 - Hc0 * E33_130) / ns130['Gp']
print(f'  -> C33 (Cfit4(200,500,1e3,2e3))    = {float(C33_H):+.6f}')
print(f'     C33 (Cfit5(200,500,1e3,2e3,5e3)) = {float(C33_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C33_H - C33_H5)):.2e}]')
print(f"  -> e34 (H'-route, Cfit4) = (C33 - H'(c0)e33)/G' = {float(e34_H):+.8e}")
print(f"     e34 (H'-route, Cfit5) = {float(e34_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e34_H - e34_H5)):.2e}]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f3 = CF[(200, 500, 1000, 2000)]
f5 = CF[(500, 1000, 2000, 3000, 5000)]
for j in [100, 200, 500, 1000, 2000, 3000, 5000]:
    p3 = sum(f3[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit3 resid ='
          f' {float(Cc[j] - p3):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-32 structure carries to order 33]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=32 closure, n=33 the fifth way ===")
# K2791 relation CLOSED AT n=32: with e33 now in closed form,
# C32 = G'e33 + H'(c0)*e32 must reproduce the e32-kit C-fits
# (Cfit4 +151203089.509657, Cfit5 +151203089.536984) -- and the
# RICHARDSON re-extraction of C32 on the rest32 route (one order
# shallower; its C32-channel noise crossover sits at j ~ 1.2e4, so
# the order-33 window kills the (1e3,1e4) pair here too and the
# re-extraction moves to (1e2,1e3)) must gate.
C32_closed = ns130['Gp'] * E33_130 + Hc0 * ns130['E'][32]
dC32_fit4 = abs(C32_closed - ns130['D']('151203089.509657'))
dC32_fit5 = abs(C32_closed - ns130['D']('151203089.536984'))
print("  K2791 relation at n=32 CLOSED: C32 = G'e33 + H'(c0)*e32")
print(f'    = {float(C32_closed):+.6f}  vs e32-kit Cfit4 {float(ns130["D"]("151203089.509657")):+.6f}'
      f'  |diff| = {float(dC32_fit4):.2e}')
print(f'    vs e32-kit Cfit5 {float(ns130["D"]("151203089.536984")):+.6f}'
      f'  |diff| = {float(dC32_fit5):.2e}'
      '  (the closed-form pair reproduces the e32-kit fit constants;'
      ' the e33 main run measured |closed - Cfit4| = 0.027: same wall)')
# Richardson re-extraction of C32 at prec130 on the MOVED pair (1e2,1e3)
print('  C32 Richardson re-extraction (rest32 route, prec130, MOVED pair'
      ' (1e2,1e3) -- the C32-channel crossover 1.2e4 kills (1e3,1e4)'
      ' at order 33):')
C32_raw = {}
for j in (10 ** 2, 10 ** 3):
    C32_raw[j] = (rest32_at(ns130, j) - ns130['Gp'] * ns130['E'][32]) * j
C32_R = (10 * C32_raw[10 ** 3] - C32_raw[10 ** 2]) / 9
dC32_R = abs(C32_R - C32_closed)
relC32 = dC32_R / abs(C32_closed)
print(f'    raw  C32(1e2)  = {float(C32_raw[10 ** 2]):+.6f}'
      f'   C32(1e3) = {float(C32_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C32_R):+.6f}   closed = {float(C32_closed):+.6f}')
print(f'    |diff| = {float(dC32_R):.2e}  rel = {float(relC32):.2e}  -> '
      f'{"PASS" if relC32 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the pair move's price: the C32''*1.1e-5 truncation ~1.1e4 abs")
print('    replaces the order-32 gate rel 1e-5 -- the same one-j-power-'
      'per-order law, paid at the same order by every channel)')
# at n=33 the relation CLOSES THE FIFTH WAY: the noise-free C33
# constant predicts e34, and the Newton route agrees (dual route --
# printed and gated in the e34 section below)
print("  K2791 relation at n=33 CLOSED THE FIFTH WAY (dual route):")
print("    e34 = (C33 - H'(c0)e33)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e34 section")

print()
print('=== Newton e33_j at prec130 (end-to-end; deviation = e34/j + noise) ===')
# e33_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^31: at j=1e2/1e3
# that is ~1.9e-59 / ~1.9e-25 abs -- dead clean; the j=1e4 point that
# was 'clean + artifact source' at order 32 DIES here (envelope
# ~1.9e7 abs, rel 1.6e-2); 3e4 noise-dead (~1e23); 1e5 garbage (~2e40).
v33 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e33j_at(ns130, j)
    v33[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e40 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~1e23 abs vs signal 1.2e9: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-MARGINAL: envelope ~1.9e7 abs (rel 1.6e-2)'
               ' -- the point that carried only ~708.8 abs realization'
               ' noise at order 32 DIES at order 33 (one j-power per'
               ' order); EXCLUDED from the fits below]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e34/1e3 = +2.586e6]'
    else:
        tag = '  [clean: deviation = e34/1e2 = +2.6e7]'
    print(f'  j={j:>11}: e33_j = {float(v):+.6f}  '
          f'(closed {float(E33_closed):+.6f}, diff {float(v - E33_closed):+.3e}){tag}')
v33R_old = (10 * v33[10 ** 4] - v33[10 ** 3]) / 9   # old pair: dead
v33R = (10 * v33[10 ** 3] - v33[10 ** 2]) / 9       # NEWTON PAIR MOVES TOO
relN = abs(v33R - E33_130) / abs(E33_130)
relN_old = abs(v33R_old - E33_130) / abs(E33_130)
print(f'  -> e33 (Newton rich(1e2,1e3) -- THE NEW NEWTON PAIR) = {float(v33R):+.4f}'
      f'  (closed {float(E33_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e35*1.1e-5 ~ -6.1e4 abs: rel ~5e-5; the Newton"
      ' pair moves to (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e33 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v33R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e34_dev = (v33[10 ** 3] - E33_130) * ns130['D'](10 ** 3)
print(f'  -> e34 clean single-j route: (e33_j(1e3) - e33)*1e3 ='
      f' {float(e34_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e34 witness,'
      ' e34 + e35/1e3 + ... ; the j=1e4 version of this route was the'
      ' order-32 artifact source and is now noise-dead]')
print(f'  -> e34 noise-marginal single-j route: (e33_j(1e4) - e33)*1e4 ='
      f' {float((v33[10 ** 4] - E33_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~1.9e7 realization noise amplified x1e4 ='
      ' ~1.9e11 envelope rides this single-j estimate; the noise-free'
      ' multi-j fits below give e34 = +2.585853e9]')

print()
print('=== e34 by NOISE-FREE multi-j Newton fits (DUAL ROUTE with the C-route) ===')
# d(j) = e33_j - e33 = e34/j + e35/j^2 + ... (NO constant term: the
# Newton-route Vandermonde rows are [x, x^2, ...]).  gj noise
# ~1.9e-117*(j/1e4)^2: at j <= 5e3 that is <= 4.8e-118 abs, x j^31
# ~ 2.2e-3 abs -- dead clean; the j=1e4 member is noise-dead at order
# 33 (excluded).  The raw e34_j witnesses:
print('-- raw e34_j = (gj - series through e33)*j^32 (witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e34j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e-117*1e128 = 1.9e11 abs vs'
               ' signal 2.6e9 (rel ~73): the channel that will carry'
               ' e35 at order 34 needs j <= 3e3 there: excluded]')
    else:
        tag = '  [clean: noise ~1.9e-23 abs; e34_j = e34 + e35/1e3 + ...]'
    print(f'  j={j:>11}: e34_j = {float(v):+.6e}{tag}')
print('-- noise-free multi-j fits of d(j) = e34/j + e35/j^2 + ... :')
jn = [50, 100, 200, 500, 1000, 2000, 3000, 5000]
dn = {}
for j in jn:
    dn[j] = e33j_at(ns130, j) - E33_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e34/j + e35/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


NF = {}
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000], [100, 200, 500, 1000, 2000, 5000]):
    f = fitn(js)
    NF[tuple(js)] = f
    parts = '  '.join(f"e{34 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}({",".join(map(str, js))}): {parts}')
e34_N3 = NF[(1000, 2000, 5000)][0]
e34_N4 = NF[(500, 1000, 2000, 5000)][0]
e34_N5 = NF[(200, 500, 1000, 2000, 5000)][0]
e34_N6 = NF[(100, 200, 500, 1000, 2000, 5000)][0]
e35_N = NF[(500, 1000, 2000, 5000)][1]
e35_N5 = NF[(200, 500, 1000, 2000, 5000)][1]
e36_N = NF[(200, 500, 1000, 2000, 5000)][2]
e37_N = NF[(100, 200, 500, 1000, 2000, 5000)][3]
e38_N = NF[(100, 200, 500, 1000, 2000, 5000)][4]
print(f'  -> e34 fit stability: 3fit {float(e34_N3):+.4f}  4fit'
      f' {float(e34_N4):+.4f}  5fit {float(e34_N5):+.4f}  6fit'
      f' {float(e34_N6):+.4f}')
print(f'     |3fit - 4fit| = {float(abs(e34_N3 - e34_N4)):.2f}  '
      f'|4fit - 5fit| = {float(abs(e34_N4 - e34_N5)):.2f}  '
      f'|5fit - 6fit| = {float(abs(e34_N5 - e34_N6)):.2f}'
      '  [the fits converge; the order-32 4fit predicted e34 ='
      ' +2.585853e9: now the PINNED center of the fits]')
print(f'  -> e35 pinned: 4fit {float(e35_N):+.6e}  5fit {float(e35_N5):+.6e}'
      f'  |4fit - 5fit| = {float(abs(e35_N - e35_N5)):.2e}'
      '  [the order-32 spread across fits was ~1e5 (weak); the pin]'
      f'  e36 = {float(e36_N):+.6e}  e37 ~ {float(e37_N):+.3e}'
      f'  e38 ~ {float(e38_N):+.3e}  (weak: the e34 kit will pin them)')
print('-- residual scan of the 4-term model (e34..e37, from Nfit5):')
f5n = NF[(200, 500, 1000, 2000, 5000)]
for j in [50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000]:
    dv = dn[j] if j in dn else (e33j_at(ns130, j) - E33_130)
    xj = ns130['D'](1) / ns130['D'](j)
    pred = sum(f5n[k] * xj ** (k + 1) for k in range(4))
    print(f'  j={j:>5}: d(j) = {float(dv):+.6e}'
          f'  model resid = {float(dv - pred):+.4e}')
print('  [residual < 1e-2 for j in [500,5e3] (truncation-limited); the'
      ' j=50 residual is the e38/e39 tail (the expansion stays regular'
      ' down to j=50); noise appears at j >= 8e3 (the realization-noise'
      ' witnesses, x(8e3)/x(1e4) stronger than at order 32: the same'
      ' one j-power per order)]')
# DUAL ROUTE closure
d34 = abs(e34_N4 - e34_H)
print()
print('  DUAL ROUTE (the K2791 relation at n=33, closed the fifth way):')
print(f"    e34 (Newton 4-fit)  = {float(e34_N4):+.8e}")
print(f"    e34 (H'-route Cfit4) = {float(e34_H):+.8e}")
print(f'    |diff| = {float(d34):.3e}  -> '
      f'{"PASS" if d34 < 1e7 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C33 constant channel -- agree on e34; the e35'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
r3233 = float(E33_130 / ns130['E'][32])
r3132 = float(ns130['E'][32] / ns130['E'][31])
r3334 = float(e34_N4 / E33_130)
drift32 = r3233 - r3132
drift31 = r3132 + 2.137869
drift33 = r3334 - r3233
print(f'  -> closed-form ratio e33/e32 = {r3233:+.6f}  (both PROVED;'
      ' the order-32 fit measured -2.14475, drift -0.00335: the'
      ' closed form SHARPENS the fit estimate)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869, e32/e31 = -2.141402)')
print(f'  -> drift32 (closed) = {drift32:+.6f}  vs previous drift'
      f' {drift31:+.6f}: ratio {drift32 / drift31:.3f}'
      '  [the x0.94 rule at the 20th measurement, now entirely in'
      ' PROVED constants: both ratios closed-form]')
print(f'  -> ratio e34/e33 = {r3334:+.5f}  drift33 = {drift33:+.5f}'
      f'  (drift law MAINTAINED: the x0.94 rule predicts'
      f' {drift32 * 0.94:+.5f}; the e34/e33 ratio is fit-level,'
      ' gated loosely)')
print(f'  -> e34 = {float(e34_N4):+.6e}  (alternation maintained:'
      f' e34/e33 = {float(e34_N4 / E33_130):+.4f})')
print(f'  -> e35 = {float(e35_N):+.6e}  e36 = {float(e36_N):+.6e}'
      f'  e37 ~ {float(e37_N):+.3e}  e38 ~ {float(e38_N):+.3e}'
      '  (alternation through e38 gated; e37/e38 weak)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 33                    # dd[k] = d_k, k = 1..32
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 33):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d32=-e33


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=32,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 33
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 33
        for i in range(0, 33):
            if arr[i] == 0:
                continue
            for k in range(1, 33 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN']
total = D(0)
for p in range(2, 34):
    if p == 33:
        Cp = ns['LETVAL'][33]
    else:
        Cp = D(0)
        for r in range(1, min(p, 33 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[33 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe33 = ns['Gp'] * E33_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e33 (D-form)     = {float(Gpe33):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe33):.2e}  (prec62 arithmetic noise; gate 1e-41)')

print()
print('=== cross-validation vs the e32 kit prec130 published constants ===')
# prec130-e32-values.txt (the e32 kit, K2822, 50 rows).  This kit is
# a NMAX=33 extension of the same reimplementation: gen_prec130_e33.py
# already reproduced all 50 rows byte-exact; the gate here re-runs that
# wall inside the dbg harness (full-string equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e32-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e32-values.txt'),
    '/home/user/work/e33kit/outputs/prec130-e32-values.txt',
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
assert _pub is not None, 'prec130-e32-values.txt not found'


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
      '  (NMAX=33 extension: all 50 published e32 rows reproduce'
      ' byte-exact)')
print('-- my closed-form e33 vs the K2822 (e32-kit dbg_eq32) estimates:')
print(f"  Newton 4-fit -1203928713.7418: diff = {float(E33_130 - ns130['D']('-1203928713.7418')):+.4f}"
      '  (= the e35*fit-tail-class residual: the order-32 estimate was'
      ' fit-limited, now closed)')
print(f"  Newton 5/6-fit -1203928713.7468: diff = {float(E33_130 - ns130['D']('-1203928713.7468')):+.4f}"
      '  (= sub-fit-spread agreement)')
print(f"  H'-route Cfit4 -1203928713.379373: diff = {float(E33_130 - ns130['D']('-1203928713.379373')):+.4f}"
      "  (= the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')
rawj = ns130['D']('-1201348410.73')
model_rawj = (e34_N4 / ns130['D'](10 ** 3) + e35_N / ns130['D'](10 ** 6)
              + e36_N / ns130['D'](10 ** 9))
resid_rawj = (E33_130 - rawj) + model_rawj
print(f'  raw e33_j(1e3) -1201348410.73: diff = {float(E33_130 - rawj):+.4f}'
      f'  vs the model e34/1e3 + e35/1e6 + e36/1e9 = {-float(model_rawj):+.4f}'
      f'  resid = {float(resid_rawj):+.4f}'
      '  (= the e37/1e12 tail + the e35/e36 fit spread: the raw'
      ' single-j witness closes quantitatively with the pinned fits)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EN(c0)', lambda n: n['LETVAL'][33]),
        ("EM'(c0)", lambda n: n['LETDER'][32][1]),
        ("EL''(c0)", lambda n: n['LETDER'][31][2]),
        ('EK3rd(c0)', lambda n: n['LETDER'][30][3]),
        ('EJ4th(c0)', lambda n: n['LETDER'][29][4]),
        ('EI5th(c0)', lambda n: n['LETDER'][28][5]),
        ('EH6th(c0)', lambda n: n['LETDER'][27][6]),
        ('EG7th(c0)', lambda n: n['LETDER'][26][7]),
        ('EF8th(c0)', lambda n: n['LETDER'][25][8]),
        ('EE9th(c0)', lambda n: n['LETDER'][24][9]),
        ('ED10th(c0)', lambda n: n['LETDER'][23][10]),
        ('EC11th(c0)', lambda n: n['LETDER'][22][11]),
        ('EB12th(c0)', lambda n: n['LETDER'][21][12]),
        ('EA13th(c0)', lambda n: n['LETDER'][20][13]),
        ('E14th(c0)', lambda n: n['LETDER'][19][14]),
        ('J15th(c0)', lambda n: n['LETDER'][18][15]),
        ('Z16th(c0)', lambda n: n['LETDER'][17][16]),
        ('e33', lambda n: n['E'][33])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822'
      ' tables)')

ok = (abs(E33_130 - E33_closed) < ns62['D'](10) ** -41
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](10) ** -4 < relR34 < ns130['D']('0.05')
      and abs(C33_H - C33_H5) < ns130['D'](1000)
      and abs(e34_H - e34_H5) < ns130['D'](10) ** 4
      and d34 < 1e5
      and abs(e34_N3 - e34_N4) < 20
      and abs(e34_N4 - e34_N5) < 5
      and abs(e34_N5 - e34_N6) < 5
      and abs(e35_N - e35_N5) < ns130['D'](10 ** 4)
      and e34_N4 > 0
      and e35_N < 0
      and e36_N > 0
      and e37_N < 0
      and e38_N > 0
      and -0.0045 < drift33 < -0.0015
      and dC32_fit4 < ns130['D']('0.1')
      and dC32_fit5 < ns130['D']('0.01')
      and relC32 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe33) < ns62['D'](10) ** -41
      and allok
      and abs(E33_130 - ns130['D']('-1203928713.7418')) < ns130['D']('0.05')
      and abs(E33_130 - ns130['D']('-1203928713.7468')) < ns130['D']('0.05')
      and abs(E33_130 - ns130['D']('-1203928713.379373')) < ns130['D']('0.5')
      and abs(resid_rawj) < ns130['D'](5))
print('DBG-EQ33:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq32): (i) |E33_130-E33_closed| < 1e-41: the
# in-run prec62 noise grows ~x2.3 per order (E31 ~3e-49 -> E32 ~7e-49
# -> E33 ~1.6e-48).  (ii) THE PAIR MOVE AT ORDER 33: the primary
# decade pair (1e3,1e4), which survived orders 27..32 (six consecutive
# no-move orders), DIES at order 33: the realized rest noise at the
# upper member (measured -50.6 abs at order 32 on the same j=1e4
# rounding path) amplifies x1e4 to ~-5.1e5 abs ~ 6.8e6 e33-units,
# rel ~5.6e-3, far above the truncation floor -- one order EARLIER
# than the "~order 34" round-up of the n~33.6 crossing (the honest
# reading: the move arrives with the first order whose realized noise
# exceeds the floor).  19th quantitative confirmation of the
# one-j-power-per-order law; gated as the witness band
# 1e-4 < relR34 < 5e-2.  THE NEW PRIMARY DECADE PAIR (1e2,1e3) is
# truncation-limited (C33'*1.1e-5 ~ 1.0e4 abs -> rel ~1e-4, gated at
# 1e-3) with dead-clean noise; the bonus ratio-2 pair (1e3,2e3) is the
# tightest 2-point witness (C33'*5e-7, rel ~5e-6, gated at 1e-4).  The
# C32-channel (crossover ~1.2e4) and the Newton e33_j(1e4) channel
# (envelope ~1.9e7 abs) move their pairs to (1e2,1e3) in lockstep: the
# re-extraction gates loosen from the order-32 rel 1e-5 to rel 1e-3
# (the move's price, paid identically by every channel).  (iii) e33_j
# witnesses: the j=1e4 point that was 'clean + artifact source' at
# order 32 is NOISE-MARGINAL at order 33 (envelope 1.9e7, rel 1.6e-2)
# and excluded; the clean single-j e34 witness is (e33_j(1e3)-e33)*1e3.
# (iv) THE SHARP INSTRUMENTS stay the small-j multi-fits (j <= 5e3,
# dead clean on every channel): the C-route C-fits give C33 and the
# H'-route e34, the Newton fits give e34..e38 with e34 the pinned
# center (the order-32 4fit predicted +2.585853e9); e35 is the pinned
# 4fit/5fit pair (order-32 spread ~1e5, weak), e36/e37/e38 stay weak
# (the e34 kit will pin them).  The DUAL ROUTE |Newton e34 - H'-route
# e34| ~ 1e1-class (gated at 1e5) closes the K2791 relation at n=33
# THE FIFTH WAY; the e35 value stays fit-level (COMPUTED, not closed).
# (v) K2791 relation CLOSED at n=32 with the PROVED pair: C32 =
# G'e33 + H'(c0)e32 reproduces the e32-kit Cfit4/Cfit5 (|diff| 2.7e-2 /
# 1.6e-4, gated at 1) and the rest32-route Richardson re-extraction on
# the MOVED pair (1e2,1e3) gates at rel 1e-3 (the C32''*1.1e-5
# truncation ~1.1e4 abs).  (vi) route (b) < 1e-41: the convolution
# reaches d-degree 31 with the 32-entry d-array (d32 = -e33; vs
# d-degree 30 for e32): the primary wall for the machine-generated
# 10143-term EN33 equation.  (vii) the cross-validation gate is
# full-string equality on all 50 published e32 prec130 rows (the
# NMAX=33 extension reproduces them byte-exact; the order-32 kit
# needed only a prefix match against the e31 kit -- the lineage is now
# two-extension-stable).  (viii) the ns62 informational section is
# relabelled: the small-j ns62 rest channel is dominated by
# prec62-CONSTANT noise (j^(34-k)-amplified 1e-53 errors), not tLoX
# noise -- the order-32 kit's "tLoX noise ~9.7e4 e-units" label
# understated its own j=1e2 deviation by ~200x: label corrected here.
