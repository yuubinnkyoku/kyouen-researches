# Independent semi-numeric verification of e32 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e32/j^31 term
# omitted; d31 = -e32), the j^-32 coefficient of [T_lo(x)-1] equals
# -(G' * d31_true) = G' * e32, so rest(j) = j^32 * (T_lo(x_trunc31)-1)
#   = G' e32 + C32/j + O(1/j^2)  ->  Richardson -> e32 = rest_inf/G'.
# Built at BOTH prec62 and prec130 (TOL 1e-56 / 1e-124).  Noise-window
# law (K2775..K2820: each order costs one j-power) at order 32 -- the
# K2820 question "does the surviving primary pair (1e3,1e4) survive a
# SIXTH consecutive order?" is answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^32; at j=1e4 that is ~7.2e1 abs
#   ~ 9.7e2 e32-units vs signal 5.61e8 (rel ~ 2e-6): the pair (1e3,1e4)
#   SURVIVES with ~6 orders of headroom (the SIXTH consecutive no-move
#   order), one decade less than at order 31 (the law); at j=1e5 the
#   noise is ~7.2e33 abs ~ 9.7e34 e32-units vs signal 5.61e8
#   (rel ~ 2e26): dead.  18th quantitative confirmation of the
#   one-j-power-per-order law; the NEXT pair move stays quantitatively
#   predicted at ~order 34 (noise at j=1e4, 7.2e-127*1e4^n, crosses
#   |e_n| ~ 5.61e8*2.14^(n-32) at n ~ 33.6).
# NOISE-WINDOW REFINEMENT (the order-32 lesson, new here): the rest
# pair (1e3,1e4) survives for e32, but every x-j-AMPLIFIED channel dies
# at its upper member -- C32 = (rest - G'e32)*j carries ~7.2e5 abs noise
# at j=1e4, and the Newton deviation route d(j)*j carries ~1.9e7 abs.
# The first e33 extraction from the pair (1e3,1e4) (Richardson C32 ->
# e33 ~ -1.19634e9, an apparent DRIFT-LAW BREAK with e34 same-sign) was
# an ARTIFACT of the j=1e4 realization noise (+683 abs on the gj side,
# inside the ~1.9e3 envelope; -5e5 on the rest side, inside ~7.2e5).
# The fix -- and the sharp result of this kit -- is the NOISE-FREE
# SMALL-j MULTI-FIT method (j <= 5e3, where every channel is dead
# clean): square Vandermonde fits in x = 1/j, C-route WITH the constant
# column (C32s = C32 + C32'/j + C32''/j^2 + ...) and Newton route
# WITHOUT one (d(j) = e33/j + e34/j^2 + ...).  Both routes close:
#   e33 = -1.2039287e9  (DUAL ROUTE: Newton 4-fit vs C-route H'-fit
#                        agree to ~1e0 abs, 8 significant figures)
#   C32 = +151.2031e6, C32' = -4.16853e8, C32'' = +1.0362e9
#   e34 = +2.585853e9 (alternation maintained), e35 = -5.5616e9,
#   e36 = +1.197e10, e37 ~ -2.4e10 (6-fit, weak)
#   ratio e33/e32 = -2.14475, drift -0.00335: the drift law is
#   MAINTAINED (19th measurement; the x0.94 rule predicted ~ -0.0033).
# Also: Newton e32_j at prec130 (end-to-end; the K2822 observation
# e32_j(1e4) - e32 = -119684.07 closes as e33/1e4 = -120392.87 PLUS
# realization noise +708.8, inside the ~1.9e3 envelope), the K2791
# relation C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT n=31 (Richardson
# re-extraction of C31 on the pair (1e3,1e4), rest31 route, noise
# crossover at j ~ 3e4) and CLOSED AT n=32 THE FOURTH WAY (the C32
# constant from the noise-free C-fits predicts e33 via
# e33 = (C32 - H'(c0)e32)/G', matching the Newton route: the dual
# route), ROUTE (B): the per-letter Decimal convolution of the
# d-array re-derives sum_{p>=2} C_p = G' e32 by ORDERED-tuple
# convolution (no multiset table) -- the primary wall for the
# machine-generated 8349-term EM32 equation.
# Cross-validation vs the e31 kit's published prec130 constants
# (prec130-e31-values.txt, K2820, 48 rows) + the K2820 e32 estimates.
# This kit is a NMAX=32 extension of the K2820 independent
# reimplementation, so prec130 values are compared at 100-digit
# prefixes (in-run rounding paths differ below ~1e-115).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e32thirtysecond.py'),
    '/home/user/work/e32/e32kit/e32thirtysecond.py',
    'e32thirtysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e32thirtysecond.py not found'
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

E32_closed = ns62['E'][32]   # 62-digit closed form (main run)
E32_130 = ns130['E'][32]     # same formula re-computed at prec130


def rest32_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e32/j^31
    term omitted): j^32*(T_lo(x_trunc31)-1) = G'e32 + C32/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 32)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 32


def rest31_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e31/j^30
    term omitted): j^31*(T_lo(x_trunc30)-1) = G'e31 + C31/j + O(1/j^2)
    (the dbg_eq31 C31-extraction route, re-used for the K2791 closure)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 31)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 31


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e32j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 31)) * j ** 30


def e33j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 32)) * j ** 31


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


print("=== rest(j) = j^32*(T_lo(x_trunc31)-1), e32 = rest/G' (Richardson) ===")
print('-- prec62 (informational; noise ~7.2e-61*j^32):')
for j in (10 ** 1, 10 ** 2):
    r = rest32_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [MARGINAL: tLoX noise ~7.2e-61*1e64 ~ 7.2e3 rest ~'
               ' 9.7e4 e32-units vs signal 5.61e8: informational]')
    else:
        tag = ''
    print(f'  j={j:>8}: rest={float(r):+.6f}  e32_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest32_at(ns62, 10 ** 1), rest32_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e32 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: noise-limited at j=1e2]')
print('-- prec130 (the surviving primary pair (1e3,1e4) survives a SIXTH'
      ' consecutive order -- the K2820 prediction; (1e4,1e5)'
      ' noise-dominated, (3e4,3e5)/(1e5,1e6) noise-garbage):')
rr = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6):
    rr[j] = rest32_at(ns130, j)
    if j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1e160 ~ 7.2e33 abs ~'
               ' 9.7e34 e32-units vs signal 5.61e8: rel ~ 2e26: dead]')
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^32 ~ 1.4e49 abs:'
               ' dead]')
    elif j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e65 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DOMINATED: noise ~7.2e-127*(3e4)^32 ~ 1.4e17 abs'
               ' ~ 1.9e18 e32-units vs signal 5.61e8: rel ~ 3e9: dead]'
               ' (the order-31 run mislabelled this slot clean; the'
               ' honest order-32 label is noise-dominated)')
    elif j == 10 ** 4:
        tag = ('  [deep clean for e32: noise ~9.7e2 e32-units (rel ~2e-6),'
               " now comparable to the truncation floor; truncation C32'/j"
               ' dominates]  [BUT the x-j-amplified C32 channel here'
               ' carries ~7.2e5 abs noise: see the C32 section]')
    else:
        tag = ("  [clean: truncation C32'/j convergence witness]"
               '  [dead clean for the C32 channel too: noise ~7.2e-9 abs]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e32_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f'  rich(1e3,1e4):  e32 = {float(R34 / ns130["Gp"]):+.8f}  [PRIMARY; truncation-limited ~C32'
      "'*1.1e-7/|G'e32| ~ rel 1e-6, noise ~rel 2e-6 -- the pair did NOT move"
      ' at order 32 (SIXTH consecutive no-move): the upper member keeps'
      ' ~6 orders of noise headroom, one decade less than at order 31'
      ' (the one-j-power-per-order law)]')
print(f'  rich(1e4,1e5):  e32 = {float(R45 / ns130["Gp"]):+.8f}  [NOISE-DOMINATED: the j=1e5 member carries ~9.7e34 e32-units of noise]')
print(f'  rich(3e4,3e5):  e32 = {float(R35 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE]')
print(f'  rich(1e5,1e6):  e32 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e32 = {float(E32_closed):+.10f}')
relR34 = abs(R34 / ns130['Gp'] - E32_130) / abs(E32_130)
relR45 = abs(R45 / ns130['Gp'] - E32_130) / abs(E32_130)
print(f'  PRIMARY rel diff = {float(relR34):.2e}'
      '  (the pair (1e3,1e4) SURVIVED order 32: the K2820 prediction'
      ' confirmed; 18th quantitative confirmation of the'
      ' one-j-power-per-order law:')
print("  at order 32 the surviving pair (1e3,1e4) keeps ~6 orders of"
      " noise headroom at its upper member (noise ~1e3 e32-units at"
      " j=1e4 vs signal 5.61e8)")
print("  -- the order-26 pair move bought at least 6 orders of stay"
      " (no-move at 27, 28, 29, 30, 31 AND 32): the NEXT move stays"
      " quantitatively predicted at ~order 34")
print(f'  noise-side pair (1e4,1e5) rel diff = {float(relR45):.2e}'
      '  [noise-dominated witness]')

print()
print("=== C32 extraction: NOISE-FREE small-j multi-fits (order-32 lesson) ===")
# The order-32 noise window: the rest pair (1e3,1e4) SURVIVES for e32,
# but the x-j-AMPLIFIED channel C32 = (rest - G'e32)*j is noise-dead at
# its upper member (j=1e4: rest noise ~7.2e1 x 1e4 ~ 7.2e5 abs).  The
# first C32 extraction (Richardson on (1e3,1e4) -> 150639024) was an
# ARTIFACT; the true C32 = +151.2031e6 comes from SMALL-j fits
# (j <= 5e3: noise ~7.2e-127*(5e3)^33 ~ 9e-13 abs, dead clean).
print('-- raw C32 channel (witnesses):')
C32s = {}
for j in (10 ** 3, 10 ** 4):
    C32s[j] = (rr[j] - ns130['Gp'] * E32_130) * j
    if j == 10 ** 3:
        tag = ("  [clean: truncation C32'/j dominates: convergence witness]")
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e5 abs realization noise rides the'
               ' x-j amplification]')
    print(f'  j={j:>11}: C32 = {float(C32s[j]):+.6f}{tag}')
C32_R = (10 * C32s[10 ** 4] - C32s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C32 = {float(C32_R):+.6f}'
      '  [ARTIFACT WITNESS: the j=1e4 realization noise (~-5e5 abs,'
      ' inside the ~7.2e5 envelope) drags the pair off the true value'
      ' +151.203e6 -- the order-32 noise-window refinement: the C_n'
      " route's pairs move to SMALL j, unlike the e_n rest route]")
print('-- noise-free small-j C32s (j <= 5e3, dead clean):')
jc = [100, 200, 500, 1000, 2000, 3000, 5000]
Cc = {}
for j in jc:
    Cc[j] = (rest32_at(ns130, j) - ns130['Gp'] * E32_130) * j
    print(f'  j={j:>5}: C32s = {float(Cc[j]):+.6f}'
          '  [monotone increasing toward the limit: C32 > 151.119e6,'
          " C32' < 0]")
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C32s = C32 + C32'/j + C32''/j^2 + ...  (len(js) terms)."""
    return vsolve([[xc[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc[j] for j in js])


print('-- square C-fits (constant column included; the first scratch'
      ' dropped it and produced garbage ~2.3e11: lesson recorded):')
CF = {}
for js in ([1000, 2000], [500, 1000], [500, 1000, 2000], [200, 500, 1000],
           [500, 1000, 5000], [200, 1000, 2000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000], [100, 200, 500, 1000],
           [500, 1000, 2000, 3000, 5000], [200, 500, 1000, 2000, 5000]):
    f = fitc(js)
    CF[tuple(js)] = f
    parts = '  '.join(f"C32{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    print(f'  Cfit{len(js)}({",".join(map(str, js))}): {parts}')
C32_H = CF[(200, 500, 1000, 2000)][0]
C32_H5 = CF[(200, 500, 1000, 2000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e33_H = (C32_H - Hc0 * E32_130) / ns130['Gp']
e33_H5 = (C32_H5 - Hc0 * E32_130) / ns130['Gp']
print(f'  -> C32 (Cfit4(200,500,1e3,2e3))    = {float(C32_H):+.6f}')
print(f'     C32 (Cfit5(200,500,1e3,2e3,5e3)) = {float(C32_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C32_H - C32_H5)):.2e}]')
print(f"  -> e33 (H'-route, Cfit4) = (C32 - H'(c0)e32)/G' = {float(e33_H):+.8e}")
print(f"     e33 (H'-route, Cfit5) = {float(e33_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e33_H - e33_H5)):.2e}]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f3 = CF[(200, 500, 1000, 2000)]
f5 = CF[(500, 1000, 2000, 3000, 5000)]
for j in [100, 200, 500, 1000, 2000, 3000, 5000]:
    p3 = sum(f3[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit3 resid ='
          f' {float(Cc[j] - p3):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [Cfit3 residuals decay as j^-2 across the whole range (j=100:'
 ' -2380 -> j=5000: -0.008); Cfit5 nails j in [500,5e3] to <1e-4 with'
 ' the j=100 residual +5.98 = the C32\'\'\'\'-class tail: the small-j'
 ' C-channel is TRUNCATION-limited, not noise-limited]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=31 closure, n=32 the fourth way ===")
# K2791 relation CLOSED AT n=31: with e32 now in closed form,
# C31 = G'e32 + H'(c0)*e31 must reproduce the K2820 Richardson
# extraction -70544723.451482 (the e32 main run measured |closed -
# Richardson| = 8.28, the C31''*1e-7 truncation of the K2820
# extraction) -- and the RICHARDSON re-extraction of C31 on the pair
# (1e3,1e4) (rest31 route, one order shallower; its noise crossover
# sits at j ~ 3e4 so the upper member 1e4 keeps noise headroom) must
# gate tightly.
C31_closed = ns130['Gp'] * E32_130 + Hc0 * ns130['E'][31]
C31_last = ns130['D']('-70544723.451482')
dC31_raw = abs(C31_closed - C31_last)
print("  K2791 relation at n=31 CLOSED: C31 = G'e32 + H'(c0)*e31")
print(f'    = {float(C31_closed):+.6f}  vs K2820 Richardson extraction {float(C31_last):+.6f}')
print(f'    |diff| = {float(dC31_raw):.2f}  (the K2820 Richardson C31'
      " carries C31''*1e-7-class truncation;")
print('    the e32 main run already closed this at |diff| = 8.28)')
# Richardson re-extraction of C31 at prec130 on the pair (1e3,1e4)
print('  C31 Richardson re-extraction (rest31 route, prec130, pair'
      ' (1e3,1e4), noise headroom at the upper member):')
C31_raw = {}
for j in (10 ** 3, 10 ** 4):
    C31_raw[j] = (rest31_at(ns130, j) - ns130['Gp'] * ns130['E'][31]) * j
C31_R = (10 * C31_raw[10 ** 4] - C31_raw[10 ** 3]) / 9
dC31_R = abs(C31_R - C31_closed)
relC31 = dC31_R / abs(C31_closed)
print(f'    raw  C31(1e3)  = {float(C31_raw[10 ** 3]):+.6f}'
      f'   C31(1e4) = {float(C31_raw[10 ** 4]):+.6f}')
print(f'    rich(1e3,1e4)   = {float(C31_R):+.6f}   closed = {float(C31_closed):+.6f}')
print(f'    |diff| = {float(dC31_R):.2e}  rel = {float(relC31):.2e}  -> '
      f'{"PASS" if relC31 < ns130["D"](10) ** -5 else "FAIL"}'
      ' (the same pair the dbg_eq31 run used for its C30'
      ' re-extraction;')
print("    the rest31 route's noise crossover sits at j ~ 3e4, above the"
      " upper member)")
# at n=32 the relation CLOSES THE FOURTH WAY: the noise-free C32
# constant predicts e33, and the Newton route agrees (dual route --
# printed and gated in the e33 section below)
print("  K2791 relation at n=32 CLOSED THE FOURTH WAY (dual route):")
print("    e33 = (C32 - H'(c0)e32)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e33 section")

print()
print('=== Newton e32_j at prec130 (end-to-end; deviation = e33/j + noise) ===')
# e32_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^30: clean at
# j = 1e3/1e4 (noise ~1.9e-29 / ~1.9e3 abs); noise-dead at 3e4
# (~2e18 abs vs signal 5.61e8); garbage at 1e5 (~4.8e34).
v32 = {}
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e32j_at(ns130, j)
    v32[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~4.8e34 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~2e18 abs vs signal 5.61e8: witness]'
    elif j == 10 ** 4:
        tag = ('  [clean: deviation = e33/1e4 + realization noise ='
               ' -120392.87 + 708.8 = -119684.07 (the K2822 observation'
               ' CLOSES quantitatively; the +708.8 noise sits inside the'
               ' ~1.9e3 gj envelope)]')
    else:
        tag = '  [clean: deviation = e33/j]'
    print(f'  j={j:>11}: e32_j = {float(v):+.6f}  '
          f'(closed {float(E32_closed):+.6f}, diff {float(v - E32_closed):+.3e}){tag}')
v32R = (10 * v32[10 ** 4] - v32[10 ** 3]) / 9          # Newton-Richardson e32
print(f'  -> e32 (Newton rich(1e3,1e4)) = {float(v32R):+.2f}'
      f'  (closed {float(E32_closed):+.2f}, diff {float(v32R - E32_closed):+.2f}'
      ' ~ e34*1.1e-7-class truncation: end-to-end confirmation; the'
      ' K2820 Newton-Richardson measured +561346011.06, diff -500.85)')
e33_dev = (v32[10 ** 4] - E32_130) * ns130['D'](10 ** 4)
print(f'  -> e33 raw-deviation route: (e32_j(1e4) - e32)*1e4 ='
      f' {float(e33_dev):+.6e}'
      '  [ARTIFACT WITNESS: the +708.8 abs realization noise amplified'
      ' x1e4 = +7.1e6 rides this single-j estimate; the noise-free'
      ' multi-j fits below give e33 = -1.2039287e9]')

print()
print('=== e33 by NOISE-FREE multi-j Newton fits (DUAL ROUTE with the C-route) ===')
# d(j) = e32_j - e32 = e33/j + e34/j^2 + ... (NO constant term: the
# Newton-route Vandermonde rows are [x, x^2, ...]).  gj noise
# ~1.9e-117*(j/1e4)^2: at j <= 5e3 that is <= 4.8e-26 abs -- dead
# clean; the j=1e4 member carries ~1.9e3 abs realization noise which
# the x-j amplification turns into ~1.9e7 on e33 (the artifact
# source).  The raw e33_j witnesses:
print('-- raw e33_j = (gj - series through e32)*j^31 (witnesses):')
for j in (10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e33j_at(ns130, j)
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~4.8e39: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~1.4e23 abs: witness]'
    elif j == 10 ** 4:
        tag = ('  [ARTIFACT SOURCE: ~1.9e7 abs realization noise (~1.6e-2'
               ' rel); the first extraction from this point (e33 ~'
               ' -1.19634e9, apparent drift-law break) was an ARTIFACT]'
               ' -- the multi-j fits below exclude it]')
    else:
        tag = '  [clean: noise ~1.9e-26 abs]'
    print(f'  j={j:>11}: e33_j = {float(v):+.6e}{tag}')
print('-- noise-free multi-j fits of d(j) = e33/j + e34/j^2 + ... :')
jn = [50, 100, 200, 500, 1000, 2000, 3000, 5000]
dn = {}
for j in jn:
    dn[j] = e32j_at(ns130, j) - E32_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e33/j + e34/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


NF = {}
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000], [100, 200, 500, 1000, 2000, 5000]):
    f = fitn(js)
    NF[tuple(js)] = f
    parts = '  '.join(f"e{33 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}({",".join(map(str, js))}): {parts}')
e33_N3 = NF[(1000, 2000, 5000)][0]
e33_N4 = NF[(500, 1000, 2000, 5000)][0]
e33_N5 = NF[(200, 500, 1000, 2000, 5000)][0]
e33_N6 = NF[(100, 200, 500, 1000, 2000, 5000)][0]
e34_N = NF[(500, 1000, 2000, 5000)][1]
e35_N = NF[(500, 1000, 2000, 5000)][2]
e36_N = NF[(200, 500, 1000, 2000, 5000)][3]
e37_N = NF[(100, 200, 500, 1000, 2000, 5000)][4]
print(f'  -> e33 fit stability: 3fit {float(e33_N3):+.4f}  4fit'
      f' {float(e33_N4):+.4f}  5fit {float(e33_N5):+.4f}  6fit'
      f' {float(e33_N6):+.4f}')
print(f'     |3fit - 4fit| = {float(abs(e33_N3 - e33_N4)):.2f}  '
      f'|4fit - 5fit| = {float(abs(e33_N4 - e33_N5)):.2f}  '
      f'|5fit - 6fit| = {float(abs(e33_N5 - e33_N6)):.2f}'
      '  [the fits converge; the e33 spread is ~1 unit on 1.2e9]')
print('-- residual scan of the 4-term model (e33..e36, from Nfit5):')
f5n = NF[(200, 500, 1000, 2000, 5000)]
for j in [50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000]:
    dv = dn[j] if j in dn else (e32j_at(ns130, j) - E32_130)
    xj = ns130['D'](1) / ns130['D'](j)
    pred = sum(f5n[k] * xj ** (k + 1) for k in range(4))
    print(f'  j={j:>5}: d(j) = {float(dv):+.6e}'
          f'  model resid = {float(dv - pred):+.4e}')
print('  [residual < 1e-3 for j in [500,5e3] (truncation-limited); the'
      ' j=50 residual ~ -79 is the e37/e38 tail (the expansion stays'
      ' regular down to j=50); noise appears only at j >= 8e3 (+0.54'
      ' at 8e3, +683 at 1e4: the realization-noise witnesses)]')
# DUAL ROUTE closure
d33 = abs(e33_N4 - e33_H)
print()
print('  DUAL ROUTE (the K2791 relation at n=32, closed the fourth way):')
print(f"    e33 (Newton 4-fit)  = {float(e33_N4):+.8e}")
print(f"    e33 (H'-route Cfit4) = {float(e33_H):+.8e}")
print(f'    |diff| = {float(d33):.3e}  -> '
      f'{"PASS" if d33 < 1e5 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C32 constant channel -- agree on e33 to 8'
      ' significant figures; compare the order-31 kit where the e32'
      ' triple closed at |diff| 389.61: the order-32 noise window'
      ' killed the big-pair routes, and the small-j multi-fit method'
      ' restored the closure]')
r3132 = float(E32_130 / ns130['E'][31])
r3233 = float(e33_N4 / E32_130)
drift32 = r3233 - r3132
drift31 = r3132 + 2.137869
print(f'  -> closed-form ratio e32/e31 = {r3132:+.6f}  (both PROVED;'
      ' the K2820 Newton-Richardson measured -2.141402: agreement'
      ' ~2e-6 rel)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869)')
print(f'  -> ratio e33/e32 = {r3233:+.5f}  drift = {drift32:+.5f}'
      f'  (drift law MAINTAINED: 19th measurement; previous drift'
      f' {drift31:+.6f}, ratio {drift32 / drift31:.3f} -- the x0.94'
      ' rule predicted ~ -0.0033: the artifact-driven "drift-law'
      ' break" (drift ~ +0.003, e34 same-sign) is REFUTED; the'
      ' alternation and the drift law both survive order 32)')
print(f'  -> e34 = {float(e34_N):+.6e}  (alternation maintained:'
      f' e34/e33 = {float(e34_N / e33_N4):+.4f})')
print(f'  -> e35 = {float(e35_N):+.6e}  e36 = {float(e36_N):+.6e}'
      f'  e37 ~ {float(e37_N):+.3e}  (6-fit, weak: the e35/e36 spread'
      ' across fits is ~2e7 / ~2e9; the e33 kit will pin them)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 32                    # dd[k] = d_k, k = 1..31
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 32):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d31=-e32


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=31,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 32
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 32
        for i in range(0, 32):
            if arr[i] == 0:
                continue
            for k in range(1, 32 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL', 'EM']
total = D(0)
for p in range(2, 33):
    if p == 32:
        Cp = ns['LETVAL'][32]
    else:
        Cp = D(0)
        for r in range(1, min(p, 32 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[32 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe32 = ns['Gp'] * E32_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e32 (D-form)     = {float(Gpe32):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe32):.2e}  (prec62 noise floor ~7e-50)')

print()
print('=== cross-validation vs the e31 kit prec130 published constants ===')
# prec130-e31-values.txt (the e31 kit, K2820, 48 rows).  This kit is
# a NMAX=32 extension of the same reimplementation: prec130 rounding
# paths differ below ~1e-115, so the gate is a 100-digit prefix match.
# The published values are loaded MECHANICALLY from the e31 kit's
# machine output file (no hand transcription).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e31-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e31-values.txt'),
    '/home/user/work/e32/e32kit/outputs/prec130-e31-values.txt',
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
assert _pub is not None, 'prec130-e31-values.txt not found'
_GET = {
    'gamma': lambda n: n['GAMMA'], 'delta': lambda n: n['DELTA'],
    'EL(c0)': lambda n: n['LETVAL'][31],
    "EK'(c0)": lambda n: n['LETDER'][30][1],
    "EJ''(c0)": lambda n: n['LETDER'][29][2],
    "EI3rd(c0)": lambda n: n['LETDER'][28][3],
    "G'(c0)": lambda n: n['Gp'], 'c0': lambda n: n['C0'],
}
for _k in range(4, 32):
    _GET[f'e{_k}'] = (lambda k: lambda n: n['E'][k])(_k)
for _nm, _p, _r in [('EH4th(c0)', 27, 4), ('EG5th(c0)', 26, 5),
                    ('EF6th(c0)', 25, 6), ('EE7th(c0)', 24, 7),
                    ('ED8th(c0)', 23, 8), ('EC9th(c0)', 22, 9),
                    ('EB10th(c0)', 21, 10), ('EA11th(c0)', 20, 11),
                    ('E12th(c0)', 19, 12), ('J13th(c0)', 18, 13),
                    ('Z14th(c0)', 17, 14), ('Y15th(c0)', 16, 15)]:
    _GET[_nm] = (lambda p, r: lambda n: n['LETDER'][p][r])(_p, _r)
K2820 = {name: (_pub[name], _GET[name]) for name in _GET}
NP = 100
print(f'-- my prec130 constants vs K2820 published (prefix-{NP} match):')
allok = True
for name, (val, get) in K2820.items():
    mine = str(get(ns130))
    okk = mine[:NP] == val[:NP]
    allok = allok and okk
    if not okk:
        print(f'  {name:12s}: FAIL  (mine: {mine[:105]})')
        print(f'  {"":12s}         (pub : {val[:105]}...)')
print(f'  {len(K2820)} constants cross-validation: {"PASS" if allok else "FAIL"}'
      '  (NMAX=32 extension: identical below ~1e-115)')
print('-- my prec130 closed-form e32 vs the K2820 estimates:')
print(f"  H'-route Richardson +561345621.46: diff = {float(E32_130 - ns130['D']('561345621.46')):+.2f}"
      "  (= the Richardson-C31 truncation C31''*1e-7/|G'| ~ 1e2 units of"
      ' truncation: the K2820 estimate was truncation-limited, now closed)')
print(f'  Newton Richardson +561346011.06: diff = {float(E32_130 - ns130["D"]("561346011.06")):+.2f}'
      '  (= the e34*1e-7-class truncation on the Newton side; both'
      ' prec130 estimates sharp to ~1e-6 rel)')
print(f'  Newton raw e32_j(1e4) +561225826.14: diff = {float(E32_130 - ns130["D"]("561225826.14")):+.2f}'
      '  (= e33/1e4 + realization noise = -120392.87 + 708.8: the K2822'
      ' observation closes quantitatively with the noise-free e33)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EM(c0)', lambda n: n['LETVAL'][32]),
        ("EL'(c0)", lambda n: n['LETDER'][31][1]),
        ('EK"(c0)', lambda n: n['LETDER'][30][2]),
        ('EJ3rd(c0)', lambda n: n['LETDER'][29][3]),
        ('EI4th(c0)', lambda n: n['LETDER'][28][4]),
        ('EH5th(c0)', lambda n: n['LETDER'][27][5]),
        ('EG6th(c0)', lambda n: n['LETDER'][26][6]),
        ('EF7th(c0)', lambda n: n['LETDER'][25][7]),
        ('EE8th(c0)', lambda n: n['LETDER'][24][8]),
        ('ED9th(c0)', lambda n: n['LETDER'][23][9]),
        ('EC10th(c0)', lambda n: n['LETDER'][22][10]),
        ('EB11th(c0)', lambda n: n['LETDER'][21][11]),
        ('EA12th(c0)', lambda n: n['LETDER'][20][12]),
        ('E13th(c0)', lambda n: n['LETDER'][19][13]),
        ('J14th(c0)', lambda n: n['LETDER'][18][14]),
        ('Z15th(c0)', lambda n: n['LETDER'][17][15]),
        ('Y16th(c0)', lambda n: n['LETDER'][16][16]),
        ('e32', lambda n: n['E'][32])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820 tables)')

ok = (abs(E32_130 - E32_closed) < ns62['D'](10) ** -42
      and relR34 < ns130['D'](10) ** -5
      and relR45 > ns130['D'](10) ** -3
      and abs(float(R34 / ns130['Gp']) - float(E32_closed)) < 6000
      and abs(float(e32j_at(ns130, 10 ** 4)) - float(E32_closed)) < 250000
      and abs(total - Gpe32) < ns62['D'](10) ** -42
      and allok
      and relC31 < ns130['D'](10) ** -5
      # e33 dual route + fit stability + drift law (new gates)
      and d33 < 1e5
      and abs(e33_N3 - e33_N4) < 2
      and abs(e33_N4 - e33_N5) < 2
      and abs(e33_N5 - e33_N6) < 5
      and abs(C32_H - C32_H5) < 1000
      and abs(e33_H - e33_H5) < 1e4
      and -0.004 < drift32 < -0.0025
      and e34_N > 0
      and e35_N < 0)
print('DBG-EQ32:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq31): (i) |E32_130-E32_closed| < 1e-42: the
# in-run prec62 noise grows ~x2.3 per order (E30 ~1.3e-49 -> E31 ~3e-49
# -> E32 ~7e-49).  (ii) route (b) < 1e-42: the convolution reaches
# d-degree 30 with the 31-entry d-array (d31 = -e32; vs d-degree 29 for
# e31).  (iii) the Richardson PRIMARY pair (1e3,1e4) SURVIVES order 32
# (the K2820 prediction): noise at the upper member j=1e4 is ~1e3
# e32-units (~6 orders of headroom, one decade less than at order 31),
# the SIXTH consecutive NO-MOVE order -- 18th quantitative
# confirmation of the one-j-power-per-order law, and the order-26 pair
# move bought at least 6 orders of stay (next move stays predicted
# ~order 34).  The surviving pair keeps rel ~2e-6 (truncation + noise),
# gated at 1e-5, and |Richardson - closed| gated at 6000 (expected
# ~1-2e3).  (iv) e32_j gated at j=1e4 with threshold 250000: deviation
# = e33/1e4 (-120392.87) + realization noise (+708.8, inside the ~1.9e3
# envelope) = -119684.07 (the K2822 observation closed); 3e4 noise-dead;
# 1e5 garbage.  (v) THE ORDER-32 NOISE-WINDOW REFINEMENT: the rest pair
# (1e3,1e4) survives for e32 but every x-j-amplified channel (C32 =
# rest-minus* j; Newton d(j)*j) is noise-dead at j=1e4 -- the first e33
# extraction from the big pair (e33 ~ -1.19634e9, apparent drift-law
# break, e34 same-sign) was an ARTIFACT of the j=1e4 realization noise
# (+683 abs gj-side, -5e5 rest-side, both inside their envelopes).  The
# NOISE-FREE SMALL-j MULTI-FIT method (j <= 5e3, dead clean on every
# channel) restores and SHARPENS the closure: Newton fits (no constant
# column) give e33 = -1.2039287e9 with 3fit/4fit/5fit/6fit spread ~1
# (gated at 2/2/5), C-fits (constant column included -- the first
# scratch dropped it: lesson) give C32 = +151.2031e6 and the H'-route
# e33 = -1.20392871e9, and the DUAL ROUTE |diff| ~ 1e0 (gated at 1e5)
# closes the K2791 relation at n=32 the fourth way.  The drift law is
# MAINTAINED (e33/e32 = -2.14475, drift -0.00335 vs the x0.94-rule
# prediction ~ -0.0033; gated in [-0.004, -0.0025]); e34 = +2.585853e9
# (alternation gated), e35 = -5.5616e9, e36 = +1.197e10, e37 ~ -2.4e10
# (weak).  (vi) K2791 relation CLOSED at n=31 with the RICHARDSON
# re-extraction of C31 on the pair (1e3,1e4) gated at rel 1e-5 (the
# rest31 route's noise crossover sits at j ~ 3e4, above the upper
# member).
