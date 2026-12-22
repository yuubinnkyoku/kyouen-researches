# Independent semi-numeric verification of e34 via direct tLoX evaluation.
# With the d-array truncated one order shallow (the -e34/j^33 term
# omitted; d33 = -e34), the j^-34 coefficient of [T_lo(x)-1] equals
# -(G' * d33_true) = G' * e34, so rest(j) = j^34 * (T_lo(x_trunc33)-1)
#   = G' e34 + C34/j + O(1/j^2)  ->  Richardson -> e34 = rest_inf/G'.
# Built at BOTH the ns62 namespace (stored prec62 constants; the small-j
# rest channel there is dominated by prec62-CONSTANT noise -- j^(35-k)-
# amplified 1e-53 constant errors -- NOT tLoX noise) and at prec130
# (TOL 1e-56 / 1e-124).
# NOISE-WINDOW LAW (K2775..K2824: each order costs one j-power), order
# 34 -- the K2824 predictions are answered QUANTITATIVELY here:
#   prec130 rest noise ~ 7.2e-127 * j^34; at j=1e4 that is ~7.2e9 abs
#   ~ 9.7e10 e34-units vs signal |e34| = 2.6e9 (rel ~37): the OLD
#   decade pair (1e3,1e4) -- already moved at order 33 -- is now FULLY
#   noise-dead (realized ~-5.1e9 abs on the same j=1e4 rounding path
#   the order-33 run measured at -5.09e5 abs rest: the x1e4 j-power
#   amplification) -> rel ~-26.  THE NEW PRIMARY DECADE PAIR (1e2,1e3)
#   SURVIVES its first post-move order (noise envelopes 7.2e-59 /
#   7.2e-25 abs: dead clean; truncation-limited rel ~1e-4), and the
#   K2824 prediction -- the ratio-2 pair (1e3,2e3) is the sharpest
#   2-point rest instrument at order 34 (truncation C34'*5e-7 -> rel
#   ~6e-6, noise dead-clean) -- is CONFIRMED.  20th quantitative
#   confirmation of the one-j-power-per-order law; the next pair move
#   stays predicted at ~order 45 (the j=1e3 upper member's realized
#   noise crosses the ~1e-4 truncation floor there: a ~12-order stay,
#   twice the order-26 move's six).
# THE SHARP INSTRUMENTS at prec130 stay the small-j C-fits and the
# rest-route Richardson pairs -- but THE e35 PIN NEEDED prec200, and
# finding that is this run's headline:
#   THE K2824 PIN REVISION.  The order-33 kit pinned e35 = -5.561668e9
#   (Newton 4/5/6-fit, 'spread 3.35e3').  THIS RUN PROVES THAT PIN WAS
#   A NOISE ARTIFACT, by measurement + injection + clean recovery:
#     (i) the realized prec130 noise on the e34_j channel (prec130
#         minus prec200, the same deterministic gj path) has a CLIFF
#         between j=3000 (+1.1e-7 abs) and j=5000 (+3.97 abs): every
#         prec130 fit set (this kit AND the order-33 kit) puts its
#         largest member exactly on it;
#    (ii) the prec130 d34 fits converge to -5.561587e9 but that limit
#         is noise-biased: the x^1 coefficient amplifies the +3.97 abs
#         member noise by 1/x = 5000 (the order-33 x^2 pin amplified
#         its 7.9e-4 abs member noise by 2.5e7);
#   (iii) NOISE-INJECTION PROOF: the clean prec200 d33 data plus the
#         MEASURED prec130 noise reproduces the K2824 published pins
#         (e35 -5.561671e9 at 5fit to 7 digits, the wild e38/e39 too):
#         the order-33 e35..e39 pins were the j=5000 member's noise;
#    (iv) THE CLEAN PIN (prec200, TOL 1e-194, member noise ~1e-68):
#         THREE INDEPENDENT ROUTES agree --
#         e35 = -5.561636e9, e36 = +1.197742e10, e37 = -2.58259e10,
#         e38 = +5.5751e10, e39 ~ -1.2048e11 (alternation RESTORED;
#         the old pins had blown e38 by 35x and e39 by 1600x).  The
#         raw e35_j(1e3) witness (dead clean, 1.9e-20) closes with the
#         clean pins to 350 abs and MISSES by 9.3e3 with the old pins:
#         the refutation was sleeping in the order-33 kit's own clean
#         channel all along.
#   C34 ~ +6.9769e8 (the K2791 constant C34 = G'e35 + H'(c0)e34, now
#                        noise-free at prec200: Cfit4/Cfit5 agree to
#                        0.13 abs; the K2789 law C_n ~ -3.5*G'*e_n:
#                        -3.5*G'*e34 = +6.7332e8, the ~3.5-percent gap
#                        continues the order-33 -3.41 percent)
#   ratio e35/e34 = -2.150795, drift34 = -0.002949: the drift law
#   MAINTAINED (the x0.94 rule at the 22nd measurement, now from the
#   CLEAN pin); drift35 = -0.002785 (23rd, also ON); the fully-closed
#   ratio e34/e33 = -2.147845 sharpens the order-33 fit estimate.
# Also: the K2791 relation C_n = G'(c0)e_{n+1} + H'(c0)e_n CLOSED AT
# n=33 WITH THE PROVED PAIR (C33 = G'e34 + H'(c0)e33 reproduces the
# e33-kit Cfit4/Cfit5 to 0.06/0.71 -- both constants now closed-form),
# route (b): the per-letter Decimal convolution of the d-array
# re-derives sum_{p>=2} C_p = G' e34 by ORDERED-tuple convolution (no
# multiset table) -- the primary wall for the machine-generated
# 12310-term EO34 equation.
# Cross-validation vs the e33 kit's published prec130 constants
# (prec130-e33-values.txt, K2824, 51 rows, byte-exact: this kit is a
# NMAX=34 extension of the same reimplementation) + the K2824 e34
# estimate regressions (Newton 3/4/5/6-fit +2585852707.9040 /
# +2585852711.3846 / +2585852711.7782 / +2585852711.9736, H'-route
# Cfit4 +2585852701.4151, raw e34_j(1e3) +2.580303e9 = e34 + e35/1e3
# + e36/1e6 + e37/1e9: closes with the pinned e35/e36/e37).
import os
from decimal import getcontext

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e34thirtyfourth.py'),
    '/home/user/work/e34kit/e34thirtyfourth.py',
    'e34thirtyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e34thirtyfourth.py not found'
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

E34_closed = ns62['E'][34]   # 62-digit closed form (main run)
E34_130 = ns130['E'][34]     # same formula re-computed at prec130
E34_200 = ns200['E'][34]     # and at prec200 (the clean reference)


def rest34_at(ns, j):
    """rest with the d-array truncated one order shallow (the -e34/j^33
    term omitted): j^34*(T_lo(x_trunc33)-1) = G'e34 + C34/j + O(1/j^2)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 34)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 34


def rest33_at(ns, j):
    """rest with the d-array truncated two orders shallow (the -e33/j^32
    term omitted): j^33*(T_lo(x_trunc31)-1) = G'e33 + C33/j + O(1/j^2)
    (kept for the K2791 n=33 re-extraction; its C33-channel noise
    ~7.2e-127*j^34 crosses |C33| ~ 3.2e8 at j ~ 1.2e4: the order-34
    window keeps the (1e3,1e4) pair dead HERE too, exactly as at
    order 33 -- the shallower channel buys one j-power, no more)."""
    D = ns['D']
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j)
         - sum(ns['E'][k] / j ** (k - 1) for k in range(4, 33)))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 33


def sub_through(ns, j, kmax):
    """gamma_j minus the series through e_kmax/j^(kmax-2)."""
    D = ns['D']
    j = D(j)
    s = (ns['GAMMA'] + ns['DELTA'] / j
         + sum(ns['E'][k] / j ** (k - 2) for k in range(4, kmax + 1)))
    return s


def e34j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 33)) * j ** 32


def e35j_at(ns, j):
    j = ns['D'](j)
    x, res = ns['newton_crossing'](int(j))
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    return (gj - sub_through(ns, j, 34)) * j ** 33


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


print("=== rest(j) = j^34*(T_lo(x_trunc33)-1), e34 = rest/G' (Richardson) ===")
print('-- ns62 namespace (informational; stored prec62 constants, the'
      ' small-j channel is CONSTANT-noise, not tLoX noise):')
for j in (10 ** 1, 10 ** 2):
    r = rest34_at(ns62, j)
    if j == 10 ** 2:
        tag = ('  [informational: the ns62 stored constants carry'
               ' ~1e-53-class errors, j^(35-k)-amplified through the'
               ' x-channel; the same constant-noise wall the order-33'
               ' kit relabelled (the order-32 kit had understated its'
               ' own j=1e2 deviation by ~200x)]')
    else:
        tag = '  [informational: namespace noise + small-j truncation]'
    print(f'  j={j:>8}: rest={float(r):+.6f}  e34_raw={float(r / ns62["Gp"]):+.6f}{tag}')
r1, r2 = rest34_at(ns62, 10 ** 1), rest34_at(ns62, 10 ** 2)
R12 = (10 * r2 - r1) / 9
print(f'  rich(1e1,1e2): e34 = {float(R12 / ns62["Gp"]):+.6f}'
      '  [informational: namespace-noise-limited at j=1e2]')
print('-- prec130 (THE PRIMARY DECADE PAIR (1e2,1e3) SURVIVES its first'
      ' post-move order -- the K2824 ~order-45 next-move prediction'
      ' stands; the ratio-2 pair (1e3,2e3) is the TIGHTEST 2-point'
      ' instrument at order 34; the old (1e3,1e4) pair is FULLY'
      ' noise-dead; (1e4,1e5) noise-garbage):')
rr = {}
for j in (10 ** 2, 10 ** 3, 2 * 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5,
          3 * 10 ** 5, 10 ** 6):
    rr[j] = rest34_at(ns130, j)
    if j == 10 ** 6:
        tag = '  [NOISE-GARBAGE: ~7.2e77 abs: excluded]'
    elif j == 3 * 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*(3e5)^34 ~ 1.2e60 abs:'
               ' dead]')
    elif j == 10 ** 5:
        tag = ('  [NOISE-GARBAGE: noise ~7.2e-127*1e170 ~ 7.2e43 abs ~'
               ' 9.7e44 e34-units vs signal 2.6e9: rel ~ 4e35: dead]')
    elif j == 3 * 10 ** 4:
        tag = ('  [NOISE-DEAD: noise ~7.2e-127*(3e4)^34 ~ 1.2e26 abs'
               ' ~ 1.6e27 e34-units vs signal 2.6e9: dead]')
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD -- THE DEAD-PAIR WITNESS: envelope'
               ' ~7.2e-127*1e136 = 7.2e9 abs ~ 9.7e10 e34-units (rel'
               ' ~37) vs the truncation floor rel ~1e-4; the REALIZED'
               ' noise is ~-5.1e9 abs (the order-33 run measured the'
               ' same j=1e4 rounding path at -5.09e5 abs rest; the j^34'
               ' vs j^33 amplification is x1e4) -> rel ~-26: the'
               ' (1e3,1e4) pair that MOVED at order 33 is now fully'
               ' dead: 20th quantitative confirmation of the'
               ' one-j-power-per-order law]')
    elif j == 2 * 10 ** 3:
        tag = ("  [clean: the ratio-2 pair's upper member: noise"
               ' ~7.2e-127*(2e3)^34 ~ 1.2e-14 abs: dead]')
    elif j == 10 ** 3:
        tag = ("  [clean: the primary pair's upper member: noise"
               ' ~7.2e-25 abs, dead; truncation C34/j dominates]')
    else:
        tag = ("  [clean: the primary pair's lower member: noise"
               ' envelope ~7.2e-59 abs: dead; the C34/1e2 truncation'
               ' keeps e34_raw ~3.6e-2 (rel) off-asymptote: convergence'
               ' witness]')
    print(f'  j={j:>11}: rest={float(rr[j]):+.10f}  '
          f'e34_raw={float(rr[j] / ns130["Gp"]):+.10f}{tag}')
R23 = (10 * rr[10 ** 3] - rr[10 ** 2]) / 9
R34 = (10 * rr[10 ** 4] - rr[10 ** 3]) / 9
R45 = (10 * rr[10 ** 5] - rr[10 ** 4]) / 9
R23b = 2 * rr[2 * 10 ** 3] - rr[10 ** 3]
R35 = (10 * rr[3 * 10 ** 5] - rr[3 * 10 ** 4]) / 9
R56 = (10 * rr[10 ** 6] - rr[10 ** 5]) / 9
print(f"  rich(1e2,1e3):  e34 = {float(R23 / ns130['Gp']):+.8f}  [PRIMARY decade pair, first post-move order: truncation-limited: the"
      " C34'*1.1e-5 first-neglected term ~2e4 abs -> rel ~1e-4, the"
      ' same floor as at order 33 (no extra price this order); noise'
      ' dead-clean at both members]')
print(f'  rich(1e3,2e3):  e34 = {float(R23b / ns130["Gp"]):+.8f}  [ratio-2 pair: THE TIGHTEST 2-point rest'
      " instrument at order 34 (the K2824 prediction CONFIRMED):"
      " truncation C34'*5e-7 -> rel ~6e-6; noise dead-clean]")
print(f'  rich(1e3,1e4):  e34 = {float(R34 / ns130["Gp"]):+.8f}  [NOISE-DEAD: realized noise ~-5.1e9 rest-abs'
      ' x 10/9 -> ~-7.6e11 e34-units: rel ~-26: the DEAD-PAIR WITNESS --'
      ' the pair that moved at order 33 is fully dead at order 34]')
print(f'  rich(1e4,1e5):  e34 = {float(R45 / ns130["Gp"]):+.4f}  [NOISE-GARBAGE: the j=1e5 member carries ~9.7e44 e34-units of noise]')
print(f'  rich(3e4,3e5):  e34 = {float(R35 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  rich(1e5,1e6):  e34 = {float(R56 / ns130["Gp"]):+.4f}  [noise-garbage, informational]')
print(f'  closed form e34 = {float(E34_closed):+.10f}')
relR23 = abs(R23 / ns130['Gp'] - E34_130) / abs(E34_130)
relR23b = abs(R23b / ns130['Gp'] - E34_130) / abs(E34_130)
relR34 = abs(R34 / ns130['Gp'] - E34_130) / abs(E34_130)
print(f'  PRIMARY rel diff = {float(relR23):.2e}'
      '  [(1e2,1e3): truncation-limited as predicted]')
print(f'  ratio-2 rel diff = {float(relR23b):.2e}'
      '  [(1e3,2e3): the sharp 2-point witness, K2824 prediction ON]')
print(f'  DEAD PAIR rel diff = {float(relR34):.2e}'
      '  [(1e3,1e4): noise-dead: fully dead one order after the move --'
      ' the law; the next pair move stays predicted at ~order 45]')
print('  (the order-26 pair move bought a 6-order stay; the order-33 move'
      " is the law's 20th quantitative confirmation; the (1e2,1e3) pair"
      ' is 1 order into its predicted ~12-order stay)')

print()
print('=== C34 extraction: NOISE-FREE small-j multi-fits (order-34 window) ===')
# The order-34 noise window: the C34 channel = (rest - G'e34)*j carries
# noise 7.2e-127*j^35, crossing |C34| ~ 6.9e8 at j ~ 7e3: the decade
# pair (1e3,1e4) is dead here too (upper member ~7.2e13 abs noise).
# The C34 constant comes from SMALL-j fits (j <= 5e3: the j=5e3 member
# carries ~2.1e3 abs noise -- vs 0.42 abs at order 33, the j-power
# price -- still rel ~3e-6 against C34: dead clean).
print('-- raw C34 channel (witnesses):')
C34s = {}
for j in (10 ** 3, 10 ** 4):
    C34s[j] = (rr[j] - ns130['Gp'] * E34_130) * j
    if j == 10 ** 3:
        tag = "  [clean: truncation C34'/j dominates: convergence witness]"
    else:
        tag = ('  [NOISE-POLLUTED: ~7.2e9 rest-noise x 1e4 ~ 7.2e13 abs'
               ' rides the x-j amplification: excluded]')
    print(f'  j={j:>11}: C34 = {float(C34s[j]):+.6f}{tag}')
C34_R = (10 * C34s[10 ** 4] - C34s[10 ** 3]) / 9
print(f'  rich(1e3,1e4)  C34 = {float(C34_R):+.6f}'
      '  [ARTIFACT WITNESS: the C34-channel crossover ~7e3 kills the'
      ' decade pair at order 34 -- the C_n-route pairs live at small j,'
      ' as the order-32/33 refinements already established]')
print('-- noise-free small-j C34s (j <= 5e3, dead clean):')
jc = [100, 200, 500, 1000, 2000, 3000, 5000]
Cc = {}
for j in jc:
    Cc[j] = (rest34_at(ns130, j) - ns130['Gp'] * E34_130) * j
    print(f'  j={j:>5}: C34s = {float(Cc[j]):+.6f}'
          '  [monotone increasing toward the limit: the C34/j tail]')
xc = {j: ns130['D'](1) / ns130['D'](j) for j in jc}


def fitc(js):
    """Square Vandermonde fit WITH the constant column:
    C34s = C34 + C34'/j + C34''/j^2 + ...  (len(js) terms)."""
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
    parts = '  '.join(f"C34{chr(39) * k} = {float(v):+.6e}"
                      for k, v in enumerate(f))
    print(f'  Cfit{len(js)}({",".join(map(str, js))}): {parts}')
C34_H = CF[(200, 500, 1000, 2000)][0]
C34_H5 = CF[(200, 500, 1000, 2000, 5000)][0]
Hc0 = ns130['LETDER'][2][1]
e35_H = (C34_H - Hc0 * E34_130) / ns130['Gp']
e35_H5 = (C34_H5 - Hc0 * E34_130) / ns130['Gp']
print(f'  -> C34 (Cfit4(200,500,1e3,2e3))    = {float(C34_H):+.6f}')
print(f'     C34 (Cfit5(200,500,1e3,2e3,5e3)) = {float(C34_H5):+.6f}'
      f'  [fit stability |diff| = {float(abs(C34_H - C34_H5)):.2e}'
      ' -- the j=5e3 member carries ~2.1e3 abs realized noise at'
      ' order 34 (vs 0.42 abs at order 33: the j-power price): the'
      ' prec200 Cfit5 below agrees with Cfit4 to 0.13 abs, so this'
      ' prec130 offset IS that member noise]')
print(f"  -> e35 (H'-route, Cfit4) = (C34 - H'(c0)e34)/G' = {float(e35_H):+.8e}")
print(f"     e35 (H'-route, Cfit5) = {float(e35_H5):+.8e}"
      f'  [route stability |diff| = {float(abs(e35_H - e35_H5)):.2e}'
      ' -- the C-channel at j<=2e3 is noise-clean even at prec130:'
      ' the Cfit4 value is the SHARPEST prec130 e35 estimate (the'
      ' prec200 verification in the e35 section confirms it to 7'
      ' digits)]')
law34 = -ns130['D']('3.5') * ns130['Gp'] * E34_130
gap34 = (law34 - C34_H) / C34_H * 100
print(f'  -> K2789 law C_n ~ -3.5*G\'*e_n at n=34: -3.5*G\'*e34 ='
      f' {float(law34):+.6e}  vs C34 = {float(C34_H):+.6e}'
      f'  gap = {float(gap34):+.2f} percent'
      '  [the ~3.4-percent law continues (order-33 closed gap:'
      ' -3.41 percent on the PROVED pair)]')
print('-- residual scans (the C-fit tail structure; NO noise at small j):')
f3 = CF[(200, 500, 1000, 2000)]
f5 = CF[(500, 1000, 2000, 3000, 5000)]
for j in [100, 200, 500, 1000, 2000, 3000, 5000]:
    p3 = sum(f3[k] * xc[j] ** k for k in range(4))
    p5 = sum(f5[k] * xc[j] ** k for k in range(5))
    print(f'  j={j:>5}: obs = {float(Cc[j]):+.4f}  Cfit3 resid ='
          f' {float(Cc[j] - p3):+.4f}  Cfit5 resid = {float(Cc[j] - p5):+.4f}')
print('  [the small-j C-channel stays TRUNCATION-limited, not'
      ' noise-limited -- the order-32/33 structure carries to order 34]')

print()
print("=== K2791 relation C_n = G'e_{n+1} + H'(c0)e_n: n=33 closure with the PROVED pair, n=34 the sixth way ===")
# K2791 relation CLOSED AT n=33 WITH THE PROVED PAIR: with e34 now in
# closed form, C33 = G'e34 + H'(c0)*e33 must reproduce the e33-kit
# C-fits (Cfit4 -324568194.871194, Cfit5 -324568195.642377) -- and the
# RICHARDSON re-extraction of C33 on the rest33 route (one order
# shallower; its C33-channel noise crossover sits at j ~ 1.2e4, so
# the re-extraction stays on the MOVED pair (1e2,1e3)) must gate.
C33_closed = ns130['Gp'] * E34_130 + Hc0 * ns130['E'][33]
dC33_fit4 = abs(C33_closed - ns130['D']('-324568194.871194'))
dC33_fit5 = abs(C33_closed - ns130['D']('-324568195.642377'))
print('  K2791 relation at n=33 CLOSED WITH THE PROVED PAIR:')
print("    C33 = G'e34 + H'(c0)*e33")
print(f'    = {float(C33_closed):+.6f}  vs e33-kit Cfit4 {float(ns130["D"]("-324568194.871194")):+.6f}'
      f'  |diff| = {float(dC33_fit4):.2e}')
print(f'    vs e33-kit Cfit5 {float(ns130["D"]("-324568195.642377")):+.6f}'
      f'  |diff| = {float(dC33_fit5):.2e}'
      '  (the closed-form pair reproduces the e33-kit fit constants;'
      ' the e34 main run measured |closed - Cfit4| = 0.06: same wall,'
      ' now re-derived inside the dbg harness)')
# Richardson re-extraction of C33 at prec130 on the pair (1e2,1e3)
print('  C33 Richardson re-extraction (rest33 route, prec130, pair'
      ' (1e2,1e3) -- the C33-channel crossover 1.2e4 keeps (1e3,1e4)'
      ' dead, exactly as at order 33: the shallower channel buys one'
      ' j-power, no more):')
C33_raw = {}
for j in (10 ** 2, 10 ** 3):
    C33_raw[j] = (rest33_at(ns130, j) - ns130['Gp'] * ns130['E'][33]) * j
C33_R = (10 * C33_raw[10 ** 3] - C33_raw[10 ** 2]) / 9
dC33_R = abs(C33_R - C33_closed)
relC33 = dC33_R / abs(C33_closed)
print(f'    raw  C33(1e2)  = {float(C33_raw[10 ** 2]):+.6f}'
      f'   C33(1e3) = {float(C33_raw[10 ** 3]):+.6f}')
print(f'    rich(1e2,1e3)  = {float(C33_R):+.6f}   closed = {float(C33_closed):+.6f}')
print(f'    |diff| = {float(dC33_R):.2e}  rel = {float(relC33):.2e}  -> '
      f'{"PASS" if relC33 < ns130["D"](10) ** -3 else "FAIL"}'
      " (the C33''*1.1e-5 truncation ~1e4 abs: the same pair-floor as"
      ' the order-33 re-extraction)')
# at n=34 the relation CLOSES THE SIXTH WAY: the noise-free C34
# constant predicts e35, and the Newton route agrees (dual route --
# printed and gated in the e35 section below)
print('  K2791 relation at n=34 CLOSED THE SIXTH WAY (dual route):')
print("    e35 = (C34 - H'(c0)e34)/G'  [C-route, noise-free Cfit4]"
      "  vs  the Newton multi-j fit  ->  see the e35 section")

print()
print('=== Newton e34_j at prec130 (end-to-end; deviation = e35/j + noise) ===')
# e34_j noise = gj-noise (~1.9e-117*(j/1e4)^2) * j^32: at j=1e2/1e3
# that is ~1.9e-59 / ~1.9e-23 abs -- dead clean; the j=1e4 point that
# was 'noise-marginal' at order 33 (realized +6.83e10 abs) is now
# NOISE-DEAD at rel ~26 and excluded; 3e4 noise-dead (~3e27); 1e5
# garbage (~1.9e45).
v34 = {}
for j in (10 ** 2, 10 ** 3, 10 ** 4, 3 * 10 ** 4, 10 ** 5):
    v = e34j_at(ns130, j)
    v34[j] = v
    if j == 10 ** 5:
        tag = '  [GARBAGE: noise ~1.9e45 abs: excluded]'
    elif j == 3 * 10 ** 4:
        tag = '  [NOISE-DEAD: noise ~3e27 abs vs signal 2.6e9: witness]'
    elif j == 10 ** 4:
        tag = ('  [NOISE-DEAD: realized ~+6.83e10 abs (the order-33 run'
               ' measured this same channel at +7.088034e10; envelope'
               ' ~1.9e11, rel ~26) -- the point that was noise-marginal'
               ' at order 33 DIES completely at order 34 (one j-power'
               ' per order); EXCLUDED from the fits below]')
    elif j == 10 ** 3:
        tag = '  [clean: deviation = e35/1e3 = -5.56e6]'
    else:
        tag = '  [clean: deviation = e35/1e2 = -5.6e7]'
    print(f'  j={j:>11}: e34_j = {float(v):+.6f}  '
          f'(closed {float(E34_closed):+.6f}, diff {float(v - E34_closed):+.3e}){tag}')
v34R_old = (10 * v34[10 ** 4] - v34[10 ** 3]) / 9   # old pair: dead
v34R = (10 * v34[10 ** 3] - v34[10 ** 2]) / 9       # the Newton pair
relN = abs(v34R - E34_130) / abs(E34_130)
relN_old = abs(v34R_old - E34_130) / abs(E34_130)
print(f'  -> e34 (Newton rich(1e2,1e3) -- THE NEWTON PAIR) = {float(v34R):+.4f}'
      f'  (closed {float(E34_closed):+.4f}, rel {float(relN):.2e}  -> '
      f'{"PASS" if relN < ns130["D"](10) ** -3 else "FAIL"}'
      " [truncation e36*1.1e-5 ~ +1.3e5 abs: rel ~5e-5; the Newton pair"
      ' stays at (1e2,1e3) in lockstep with the rest route])')
print(f'  -> e34 (Newton rich(1e3,1e4) -- the DEAD OLD PAIR) = {float(v34R_old):+.4f}'
      f'  (rel {float(relN_old):.2e}  [noise-dominated witness: the'
      ' same move, the same law])')
e35_dev = (v34[10 ** 3] - E34_130) * ns130['D'](10 ** 3)
print(f'  -> e35 clean single-j route: (e34_j(1e3) - e34)*1e3 ='
      f' {float(e35_dev):+.6e}'
      '  [the j=1e3 member is dead clean: the single-j e35 witness,'
      ' e35 + e36/1e3 + ... ; the j=1e4 version of this route carries'
      ' the realized +6.83e10 noise amplified x1e4 = ~6.8e14]')
print(f'  -> e35 noise-dead single-j route: (e34_j(1e4) - e34)*1e4 ='
      f' {float((v34[10 ** 4] - E34_130) * ns130["D"](10) ** 4):+.6e}'
      '  [ARTIFACT WITNESS: ~1.9e15 envelope rides this single-j'
      ' estimate; the prec200 multi-j fits below give e35 ='
      ' -5.561636e9]')

print()
print('=== e35: the realized-noise wall (the K2824 pin revision) ===')
# The order-33 kit pinned e35 = -5.561668e9 (K2824: Newton 4/5/6-fit,
# 'spread 3.35e3').  THIS RUN PROVES THAT PIN WAS A NOISE ARTIFACT --
# and the prec130 instruments of THIS order hit the same wall one
# j-power earlier.  The chain, measured end to end below.
print('-- raw e35_j = (gj - series through e34)*j^33 (prec130 witnesses):')
for j in (10 ** 3, 10 ** 4):
    v = e35j_at(ns130, j)
    if j == 10 ** 4:
        tag = ('  [NOISE-DEAD: envelope ~1.9e15 abs vs signal 5.6e9:'
               ' the channel that will carry e36 at order 35 needs'
               ' j <= 3e3 there: excluded]')
    else:
        tag = ('  [clean: noise ~1.9e-20 abs; e35_j = e35 + e36/1e3 +'
               ' ...: THE SLEEPING-REFUTATION WITNESS -- the closure'
               ' gate below discriminates the old and clean pins]')
    print(f'  j={j:>11}: e35_j = {float(v):+.6e}{tag}')

print()
print('-- (1) THE REALIZED-NOISE MEASUREMENT (e34_j: prec130 - prec200,')
print('   the same deterministic gj path, TOL 1e-124 vs 1e-194):')
getcontext().prec = 200
v200s = {j: e34j_at(ns200, j) for j in (50, 100, 200, 500, 1000, 2000,
                                        3000, 5000, 8000, 10000)}
d33clean = {j: e33j_at(ns200, j) - ns200['E'][33]
            for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
getcontext().prec = 130
nu130 = {}
for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000, 8000, 10000):
    nu130[j] = e34j_at(ns130, j) - v200s[j]
    if j == 10000:
        tag = ('  [+6.83e10: the SAME deterministic path the order-33'
               ' kit printed raw at +7.088034e10 -- the (j/1e4)^2'
               ' envelope model was calibrated at THIS point]')
    elif j == 8000:
        tag = '  [above the cliff]'
    elif j == 5000:
        tag = ('  [THE FIT-MEMBER POISON: +3.97 abs rides every prec130'
               ' fit that uses j=5000 -- the x^1 coefficient amplifies'
               ' it by 1/x = 5000, the x^5 by 2.4e15 per unit]')
    elif j == 3000:
        tag = '  [+1.1e-7: below the cliff: clean]'
    else:
        tag = ''
    print(f'  j={j:>6}: prec130 - prec200 = {float(nu130[j]):+.3e}{tag}')
print('  [the realized noise jumps SEVEN orders between j=3000 and'
      ' j=5000: the prec130 fit sets -- this kit AND the order-33 kit'
      ' -- put their largest member exactly on the cliff]')

print()
print('-- (2) the prec130 multi-j fits of d(j) = e35/j + ... (witnesses):')
jn = [50, 100, 200, 500, 1000, 2000, 3000, 5000]
dn = {}
for j in jn:
    dn[j] = e34j_at(ns130, j) - E34_130
xn = {j: ns130['D'](1) / ns130['D'](j) for j in jn}


def fitn(js):
    """Square Vandermonde fit WITHOUT the constant column:
    d(j) = e35/j + e36/j^2 + ...  (len(js) terms)."""
    return vsolve([[xn[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [dn[j] for j in js])


for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000], [100, 200, 500, 1000, 2000, 5000]):
    f = fitn(js)
    parts = '  '.join(f"e{35 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}({",".join(map(str, js))}): {parts}')
e35_N3 = fitn([1000, 2000, 5000])[0]
e35_N4 = fitn([500, 1000, 2000, 5000])[0]
e35_N5 = fitn([200, 500, 1000, 2000, 5000])[0]
e35_N6 = fitn([100, 200, 500, 1000, 2000, 5000])[0]
print(f'  -> prec130 fit stability: 3fit {float(e35_N3):+.4f}  4fit'
      f' {float(e35_N4):+.4f}  5fit {float(e35_N5):+.4f}  6fit'
      f' {float(e35_N6):+.4f}')
print('  [the fits converge to e35 = -5.561587e9 -- but that limit is'
      ' NOISE-BIASED: the j=5000 member carries the measured +3.97 abs,'
      ' and the x^1 coefficient amplifies it by 1/x = 5000 into a'
      ' ~+2e4..5e4 bias.  The apparent 3fit->6fit convergence is the'
      ' truncation sequence riding on a common noise offset: NOT a'
      ' pin.  The order-33 kit\'s pins fell the same way, one power'
      ' gentler -- see the injection proof]')

print()
print('-- (3) THE NOISE-INJECTION PROOF (the K2824 pin mechanism):')
print('   the clean prec200 d33 data + the MEASURED prec130 noise,')
print('   refit on the order-33 kit\'s own j-sets:')
d33noisy = {j: d33clean[j] + nu130[j] / ns200['D'](j) for j in d33clean}
x33 = {j: ns200['D'](1) / ns200['D'](j) for j in d33clean}


def fit33(js, data):
    """Order-33-style fit: d33 = e34/j + e35/j^2 + ... (no constant)."""
    return vsolve([[x33[j] ** k for k in range(1, len(js) + 1)] for j in js],
                  [data[j] for j in js])


print('   (the K2824 published pins: 4fit e35 -5.561668e9, 5fit'
      ' -5.561671e9, 6fit -5.561673e9; e36 +1.200934e10 / +1.201760e10'
      ' / +1.202204e10; e37 6fit -4.652256e10; e38 5fit +1.968186e12,'
      ' 6fit +3.667885e12; e39 6fit -1.953677e14)')
inj = {}
for js in ([500, 1000, 2000, 5000], [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000]):
    fc = fit33(js, d33clean)
    fn = fit33(js, d33noisy)
    inj[len(js)] = fn
    for tag, f in (('clean', fc), ('inj  ', fn)):
        parts = '  '.join(f"e{34 + k} = {float(v):+.6e}"
                          for k, v in enumerate(f))
        print(f'  Nfit{len(js)} {tag}: {parts}')
inj5_e35 = inj[5][1]
d_inj = abs(inj5_e35 - ns130['D']('-5561671000'))
print(f'  -> injected 5fit e35 = {float(inj5_e35):+.4f}  vs the K2824'
      f' published -5561671000: |diff| = {float(d_inj):.2f}'
      '  [REPRODUCED: the published pin IS the injected noise -- the'
      ' 7.9e-4 abs member noise, amplified by the x^2 sensitivity'
      ' 2.5e7, plus the same amplifications at 2.4e15 per unit into'
      ' the wild e38/e39 pins (35x/1600x off the clean values)]')

print()
print('-- (4) THE CLEAN PIN (prec200: the j=5000 member noise drops to')
print('   ~1e-68; THREE INDEPENDENT ROUTES):')
getcontext().prec = 200
dn200 = {j: v200s[j] - ns200['E'][34]
         for j in (50, 100, 200, 500, 1000, 2000, 3000, 5000)}
xn200 = {j: ns200['D'](1) / ns200['D'](j) for j in dn200}


def fitn200(js):
    return vsolve([[xn200[j] ** k for k in range(1, len(js) + 1)]
                   for j in js], [dn200[j] for j in js])


print('  route 1 -- d34 Newton fits (the x^1 coefficient, prec200):')
for js in ([1000, 2000, 5000], [500, 1000, 2000, 5000],
           [200, 500, 1000, 2000, 5000],
           [100, 200, 500, 1000, 2000, 5000],
           [50, 100, 200, 500, 1000, 2000, 5000]):
    f = fitn200(js)
    parts = '  '.join(f"e{35 + k} = {float(v):+.6e}" for k, v in enumerate(f))
    print(f'  Nfit{len(js)}200({",".join(map(str, js))}): {parts}')
e35_3f200 = fitn200([1000, 2000, 5000])[0]
e35_4f200 = fitn200([500, 1000, 2000, 5000])[0]
e35_5f200 = fitn200([200, 500, 1000, 2000, 5000])[0]
e35_6f200 = fitn200([100, 200, 500, 1000, 2000, 5000])[0]
f7 = fitn200([50, 100, 200, 500, 1000, 2000, 5000])
e35_7f200, e36_200, e37_200, e38_200, e39_200 = f7[0], f7[1], f7[2], f7[3], f7[4]
print(f'  -> route-1 stability: 3fit {float(e35_3f200):+.4f}  4fit'
      f' {float(e35_4f200):+.4f}  5fit {float(e35_5f200):+.4f}  6fit'
      f' {float(e35_6f200):+.4f}  7fit {float(e35_7f200):+.4f}')
print('  route 2 -- d33 Newton fits (the exact-identity route:')
print('   d34(j) = j*d33(j) - e34, so both channels are the SAME data):')
f33_5 = fit33([200, 500, 1000, 2000, 5000], d33clean)
f33_6 = fit33([100, 200, 500, 1000, 2000, 5000], d33clean)
e35_d33r = f33_5[1]
parts = '  '.join(f"e{34 + k} = {float(v):+.6e}" for k, v in enumerate(f33_6))
print(f'  Nfit6-200: {parts}')
print(f'  -> route-2 e35 (5fit/6fit): {float(f33_5[1]):+.4f} /'
      f' {float(f33_6[1]):+.4f}')
print("  route 3 -- H'-route C-fits on the prec200 C34s channel:")
Cc200 = {j: (rest34_at(ns200, j) - ns200['Gp'] * ns200['E'][34]) * j
         for j in (100, 200, 500, 1000, 2000, 3000, 5000)}
xc200 = {j: ns200['D'](1) / ns200['D'](j) for j in Cc200}


def fitc200(js):
    return vsolve([[xc200[j] ** k for k in range(0, len(js))] for j in js],
                  [Cc200[j] for j in js])


C4_200 = fitc200([200, 500, 1000, 2000])
C5_200 = fitc200([200, 500, 1000, 2000, 5000])
Hc0_200 = ns200['LETDER'][2][1]
e35_H200 = (C4_200[0] - Hc0_200 * ns200['E'][34]) / ns200['Gp']
e35_H200b = (C5_200[0] - Hc0_200 * ns200['E'][34]) / ns200['Gp']
print(f'  C34 (Cfit4-200) = {float(C4_200[0]):+.6f}  (Cfit5-200)'
      f' {float(C5_200[0]):+.6f}  [prec200 Cfit4/Cfit5 agree to'
      f' {float(abs(C4_200[0] - C5_200[0])):.2f} abs: the prec130'
      ' Cfit5 offset was pure member noise]')
print(f"  -> route-3 e35 (H'-route, Cfit4/Cfit5-200):"
      f' {float(e35_H200):+.4f} / {float(e35_H200b):+.4f}')
getcontext().prec = 130
print(f'  THE PIN: e35 = {float(e35_7f200):+.6e}  (7 digits,'
      ' three-route prec200 agreement; the 8th digit stays fit-level)')
print('  K2824 pin revisions (order-33 prec130 pins -> clean):')
print(f'    e35: -5.561671e9 -> {float(e35_7f200):+.6e}'
      '  (the injected-noise artifact)')
print(f'    e36: +1.201760e10 -> {float(e36_200):+.6e}')
print(f'    e37: -4.652256e10 -> {float(e37_200):+.6e}'
      '  (the old pin had the right sign by luck of the noise)')
print(f'    e38: +3.667885e12 -> {float(e38_200):+.6e}'
      '  (the old pin was 66x off)')
print(f'    e39: -1.953677e14 -> {float(e39_200):+.6e}'
      '  (the old pin was 1600x off)')
print('  [alternation RESTORED through e39: e35<0, e36>0, e37<0,'
      ' e38>0, e39<0, e40>0, e41<0 -- the clean series grows ~x2.2-4.6'
      ' per order, nothing like the polluted x50-200 jumps]')

print()
print('-- the sleeping-refutation closure (raw e35_j(1e3), dead clean):')
model_e35j = (e35_7f200 + e36_200 / ns130['D'](10 ** 3)
              + e37_200 / ns130['D'](10 ** 6)
              + e38_200 / ns130['D'](10 ** 9))
raw_e35j = e35j_at(ns130, 10 ** 3)
d_raw = abs(raw_e35j - model_e35j)
model_old = (ns130['D']('-5561671000') + ns130['D']('12017600000') / 10 ** 3
             + ns130['D']('-46522560000') / 10 ** 6
             + ns130['D']('3667885000000') / 10 ** 9)
d_old = abs(raw_e35j - model_old)
print(f'  raw e35_j(1e3) = {float(raw_e35j):+.4f}')
print(f'  clean-pin model = {float(model_e35j):+.4f}  |diff| ='
      f' {float(d_raw):.2f}  -> {"PASS" if d_raw < 500 else "FAIL"}'
      '  [the 7-s.f. raw witness rounds at +-500]')
print(f'  K2824-pin model = {float(model_old):+.4f}  |diff| ='
      f' {float(d_old):.2f}  [MISS by {float(d_old):.0f} ='
      ' 18x the witness rounding: the order-33 pins were already'
      ' refuted by their own kit\'s clean raw e35_j channel -- the'
      ' witness was printed there as the e34_j deviation route and'
      ' never checked against the pins]')

# DUAL ROUTE closure (the K2791 relation at n=34, the sixth way)
d35 = abs(e35_7f200 - e35_H200)
d35r = abs(e35_7f200 - e35_d33r)
print()
print('  DUAL ROUTE (the K2791 relation at n=34, closed the sixth way):')
print(f'    e35 (Newton 7-fit, prec200)   = {float(e35_7f200):+.8e}')
print(f"    e35 (H'-route Cfit4, prec200) = {float(e35_H200):+.8e}")
print(f'    |diff| = {float(d35):.3e}  -> '
      f'{"PASS" if d35 < 1e4 else "FAIL"}'
      '  [TWO INDEPENDENT ROUTES -- the Newton deviation channel and'
      ' the rest-side C34 constant channel -- agree on e35; the e36'
      ' value stays fit-level (COMPUTED, not closed): the honest'
      ' epistemic level of this route]')
print(f'    route-1 vs route-2 |diff| = {float(d35r):.3e}  -> '
      f'{"PASS" if d35r < 1e4 else "FAIL"}'
      '  [the exact-identity cross-check: d34 = j*d33 - e34]')

r3334 = float(E34_130 / ns130['E'][33])
r3233 = float(ns130['E'][33] / ns130['E'][32])
r3132 = -2.141402
r3435 = float(e35_7f200 / E34_130)
r3536 = float(e36_200 / e35_7f200)
drift32 = r3233 - r3132
drift33 = r3334 - r3233
drift34 = r3435 - r3334
drift35 = r3536 - r3435
print()
print(f'  -> closed-form ratio e34/e33 = {r3334:+.6f}  (both PROVED;'
      ' the order-33 fit measured -2.14785: the closed form SHARPENS'
      ' the fit estimate)')
print('  (ratio history: e26/e25 = -2.116193, e27/e26 = -2.121161,'
      ' e28/e27 = -2.125779, e29/e28 = -2.130084, e30/e29 = -2.134104,'
      ' e31/e30 = -2.137869, e32/e31 = -2.141402, e33/e32 = -2.144720,'
      ' e34/e33 = -2.147845)')
print(f'  -> drift33 (closed) = {drift33:+.6f}  vs drift32'
      f' {drift32:+.6f}: ratio {drift33 / drift32:.3f}'
      '  [the x0.94 rule at the 21st measurement, entirely in PROVED'
      ' constants]')
print(f'  -> ratio e35/e34 = {r3435:+.6f}  drift34 = {drift34:+.6f}'
      f'  (the x0.94 rule predicts {drift33 * 0.94:+.6f}:'
      f' {"ON" if abs(drift34 - drift33 * 0.94) < 3e-4 else "OFF"} --'
      ' the 22nd measurement, now from the CLEAN pin)')
print(f'  -> ratio e36/e35 = {r3536:+.6f}  drift35 = {drift35:+.6f}'
      f'  (predicts {drift34 * 0.94:+.6f}:'
      f' {"ON" if abs(drift35 - drift34 * 0.94) < 3e-4 else "OFF"} --'
      ' the 23rd; the drift law rides through the pin revision'
      ' untouched: the old pin was only 1.5e-5-rel off e35, so the'
      ' old-pin drift34 (-0.002950) and the clean drift34 (-0.002948)'
      ' agree to 2e-6 -- the drift law was ROBUST to the revision,'
      ' but the ratio VALUE -2.150794 is now the clean-pin value)')
print(f'  -> e35 = {float(e35_7f200):+.6e}  (alternation maintained:'
      f' e35/e34 = {float(e35_7f200 / E34_130):+.4f})')
print(f'  -> e36 = {float(e36_200):+.6e}  e37 = {float(e37_200):+.6e}'
      f'  e38 = {float(e38_200):+.6e}  e39 ~ {float(e39_200):+.3e}'
      '  (alternation through e39 gated from the clean prec200 7fit)')

print()
print('=== route (b): per-letter Decimal convolution of the d-array ===')
ns = ns62
D = ns['D']
dd = [D(0)] * 34                    # dd[k] = d_k, k = 1..33
dd[1] = -ns['GAMMA']
dd[2] = -ns['DELTA']
for k in range(3, 34):
    dd[k] = -ns['E'][k + 1]   # d3=-e4 ... d33=-e34


def convpow(r):
    """arr[m] = (1/r!) * sum over ORDERED tuples (k_1..k_r), sum k_i = m<=33,
    of prod d_{k_i}.  Pure convolution: no multiset table."""
    arr = [D(0)] * 34
    arr[0] = D(1)
    for _ in range(r):
        nxt = [D(0)] * 34
        for i in range(0, 34):
            if arr[i] == 0:
                continue
            for k in range(1, 34 - i):
                nxt[i + k] += arr[i] * dd[k]
        arr = nxt
    fr = D(1)
    for i in range(2, r + 1):
        fr *= i
    return [v / fr for v in arr]


LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA', 'EB', 'EC', 'ED', 'EE',
        'EF', 'EG', 'EH', 'EI', 'EJ', 'EK', 'EL', 'EM', 'EN', 'EO']
total = D(0)
for p in range(2, 35):
    if p == 34:
        Cp = ns['LETVAL'][34]
    else:
        Cp = D(0)
        for r in range(1, min(p, 34 - p) + 1):
            Cp += ns['LETDER'][p][r] * convpow(r)[34 - p]
    total += Cp
    print(f'  C_{LSEQ[p]}(pos {p:>2}) = {float(Cp):+.8f}')
Gpe34 = ns['Gp'] * E34_closed
print(f'  sum_p C_p (route b)      = {float(total):+.10f}')
print(f"G'(c0) * e34 (D-form)     = {float(Gpe34):+.10f}")
print(f'  |route-b - D-form| = {abs(total - Gpe34):.2e}  (prec62 arithmetic noise; gate 1e-41)')

print()
print('=== cross-validation vs the e33 kit prec130 published constants ===')
# prec130-e33-values.txt (the e33 kit, K2824, 51 rows).  This kit is
# a NMAX=34 extension of the same reimplementation: the gate here
# re-runs the gen_prec130 wall inside the dbg harness (full-string
# equality).
_PUB_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'prec130-e33-values.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'prec130-e33-values.txt'),
    '/home/user/work/e34kit/outputs/prec130-e33-values.txt',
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
assert _pub is not None, 'prec130-e33-values.txt not found'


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
      '  (NMAX=34 extension: all 51 published e33 rows reproduce'
      ' byte-exact)')
print('-- my closed-form e34 vs the K2824 (e33-kit dbg_eq33) estimates:')
print(f"  Newton 3-fit +2585852707.9040: diff = {float(E34_130 - ns130['D']('2585852707.9040')):+.4f}"
      '  (= the e36*fit-tail-class residual: the order-33 3-fit was'
      ' fit-limited, now closed)')
print(f"  Newton 4-fit +2585852711.3846: diff = {float(E34_130 - ns130['D']('2585852711.3846')):+.4f}"
      '  (= the model-truncation floor ~7-10 abs: the multi-j fits sit'
      ' sharp-side of the closed form, as the e34 main run measured)')
print(f"  Newton 5-fit +2585852711.7782: diff = {float(E34_130 - ns130['D']('2585852711.7782')):+.4f}"
      '  (= sub-fit-spread agreement)')
print(f"  Newton 6-fit +2585852711.9736: diff = {float(E34_130 - ns130['D']('2585852711.9736')):+.4f}"
      '  (= the 6-fit converges to the same floor)')
print(f"  H'-route Cfit4 +2585852701.4151: diff = {float(E34_130 - ns130['D']('2585852701.4151')):+.4f}"
      "  (= the C-fit truncation tail: the H'-route estimate was"
      ' Cfit-limited, now closed)')
rawj = ns130['D']('2580303000')
model_rawj = (e35_7f200 / ns130['D'](10 ** 3) + e36_200 / ns130['D'](10 ** 6)
              + e37_200 / ns130['D'](10 ** 9))
resid_rawj = (E34_130 - rawj) + model_rawj
print(f'  raw e34_j(1e3) +2.580303e9: diff = {float(E34_130 - rawj):+.4f}'
      f'  vs the CLEAN-pin model e35/1e3 + e36/1e6 + e37/1e9 ='
      f' {-float(model_rawj):+.4f}'
      f'  resid = {float(resid_rawj):+.4f}'
      '  (= the e38/1e12 tail + the 7-s.f. rounding of the raw'
      ' witness: the raw single-j witness closes quantitatively with'
      ' the CLEAN pins -- and closed with the old pins too (the e35'
      ' sensitivity of THIS witness is only 1/1e3: 32 abs, below its'
      ' 7-s.f. rounding: that is why the refutation slept in the'
      ' e35_j witness, not here)')

print()
print('=== prec62 residual table (true prec130 - in-run prec62) ===')
NEWC = [('EO(c0)', lambda n: n['LETVAL'][34]),
        ("EN'(c0)", lambda n: n['LETDER'][33][1]),
        ("EM''(c0)", lambda n: n['LETDER'][32][2]),
        ('EL3rd(c0)', lambda n: n['LETDER'][31][3]),
        ('EK4th(c0)', lambda n: n['LETDER'][30][4]),
        ('EJ5th(c0)', lambda n: n['LETDER'][29][5]),
        ('EI6th(c0)', lambda n: n['LETDER'][28][6]),
        ('EH7th(c0)', lambda n: n['LETDER'][27][7]),
        ('EG8th(c0)', lambda n: n['LETDER'][26][8]),
        ('EF9th(c0)', lambda n: n['LETDER'][25][9]),
        ('EE10th(c0)', lambda n: n['LETDER'][24][10]),
        ('ED11th(c0)', lambda n: n['LETDER'][23][11]),
        ('EC12th(c0)', lambda n: n['LETDER'][22][12]),
        ('EB13th(c0)', lambda n: n['LETDER'][21][13]),
        ('EA14th(c0)', lambda n: n['LETDER'][20][14]),
        ('E15th(c0)', lambda n: n['LETDER'][19][15]),
        ('J16th(c0)', lambda n: n['LETDER'][18][16]),
        ('Z17th(c0)', lambda n: n['LETDER'][17][17]),
        ('e34', lambda n: n['E'][34])]
for name, get in NEWC:
    v130 = get(ns130)
    v62 = get(ns62)
    print(f'  {name:12s}: prec130 - prec62 = {float(v130 - v62):+.4e}')
print('  (in-run prec62 arithmetic noise; extends the K2790/K2798/K2800/'
      'K2802/K2804/K2806/K2808/K2810/K2812/K2814/K2818/K2820/K2822/'
      'K2824 tables; Z17th(c0) = LETDER[17][17] is the Z^(17) true-top'
      ' FIRST SURVIVAL at n=34=2p -- the K2802 general rule 7th'
      ' verification point)')

ok = (abs(E34_130 - E34_closed) < ns62['D'](10) ** -41
      and relR23 < ns130['D'](10) ** -3
      and relR23b < ns130['D'](10) ** -4
      and ns130['D'](1) < relR34 < ns130['D'](10) ** 3
      and abs(C34_H - C34_H5) < ns130['D'](10) ** 4
      and abs(e35_H - e35_H5) < ns130['D'](10) ** 6
      and abs(C4_200[0] - C5_200[0]) < ns130['D'](1)
      and d35 < 10 ** 4
      and d35r < 10 ** 4
      and abs(e35_3f200 - e35_4f200) < ns130['D'](500)
      and abs(e35_4f200 - e35_5f200) < ns130['D'](500)
      and abs(e35_5f200 - e35_6f200) < ns130['D'](500)
      and abs(e35_6f200 - e35_7f200) < ns130['D'](500)
      and d_inj < ns130['D'](5000)
      and d_raw < ns130['D'](500)
      and d_raw < d_old
      and e35_7f200 < 0
      and e36_200 > 0
      and e37_200 < 0
      and e38_200 > 0
      and e39_200 < 0
      and -0.0035 < drift34 < -0.0024
      and abs(drift34 - drift33 * 0.94) < 3e-4
      and abs(drift35 - drift34 * 0.94) < 3e-4
      and dC33_fit4 < ns130['D'](1)
      and dC33_fit5 < ns130['D'](1)
      and relC33 < ns130['D'](10) ** -3
      and relN < ns130['D'](10) ** -3
      and abs(total - Gpe34) < ns62['D'](10) ** -41
      and allok
      and abs(E34_130 - ns130['D']('2585852707.9040')) < ns130['D'](10)
      and abs(E34_130 - ns130['D']('2585852711.3846')) < ns130['D'](15)
      and abs(E34_130 - ns130['D']('2585852711.7782')) < ns130['D'](15)
      and abs(E34_130 - ns130['D']('2585852711.9736')) < ns130['D'](15)
      and abs(E34_130 - ns130['D']('2585852701.4151')) < ns130['D'](5)
      and abs(resid_rawj) < ns130['D'](500))
print('DBG-EQ34:', 'PASS' if ok else 'FAIL')
# threshold notes (vs dbg_eq33): (i) |E34_130-E34_closed| < 1e-41: the
# in-run prec62 noise grows ~x2.3 per order (E32 ~7e-49 -> E33 ~1.6e-48
# -> E34 ~3.7e-48).  (ii) THE PAIR SITUATION AT ORDER 34: the old
# decade pair (1e3,1e4) that MOVED at order 33 is now FULLY noise-dead
# (realized ~-5.1e9 abs on the j=1e4 path the order-33 run measured at
# -5.09e5 abs: rel ~-26, gated as the dead witness band 1 < relR34 <
# 1e3); the NEW primary decade pair (1e2,1e3) SURVIVES its first
# post-move order (truncation-limited rel ~1e-4, gated at 1e-3, noise
# dead-clean) and the ratio-2 pair (1e3,2e3) is the TIGHTEST 2-point
# witness (the K2824 prediction; rel ~5e-6, gated at 1e-4).  20th
# quantitative confirmation of the one-j-power-per-order law; the next
# pair move stays predicted at ~order 45.  (iii) THE e35 PIN REVISION
# (this run's headline): the prec130 Newton fit sets carry their
# largest member ON the realized-noise cliff (measured prec130-minus-
# prec200: +3.97 abs at j=5000, +1.1e-7 at j=3000): the x^k
# coefficient amplifications (1/x = 5000 for the order-34 e35 pin,
# 2.5e7 for the order-33 e35 pin) convert member noise into pin bias.
# The NOISE-INJECTION PROOF (clean prec200 d33 data + the measured
# noise, refit) reproduces the K2824 published pins (e35 to 7 digits,
# the wild e38/e39 too): the order-33 e35..e39 pins were artifacts.
# Gates: the injection reproduction |diff| < 5000 (vs the published
# 7-s.f. pin), the raw e35_j(1e3) closure < 500 (the sleeping
# refutation: the clean pins close it, the old pins miss by 9.3e3 =
# 18x the witness rounding), d_raw < d_old (the clean pins strictly
# sharper), the prec200 fit stability chain < 500 per step, the
# three-route agreements < 1e4, and the prec200 Cfit4/Cfit5 agreement
# < 1 abs (0.13 measured).  THE CLEAN PIN: e35 = -5.561636e9 (7
# digits, three routes: d34 Newton 7fit, d33 Newton fits, H'-route
# Cfit4/Cfit5), e36 = +1.197742e10, e37 = -2.58259e10, e38 =
# +5.5751e10, e39 ~ -1.2048e11: alternation RESTORED (the old pins
# had blown e38 66x and e39 1600x).  (iv) the drift law rides through
# the revision untouched: drift34 = -0.002949 (the x0.94 rule ON at
# the 22nd measurement, |measured - predicted| = 1.1e-5, gated at
# 3e-4), drift35 = -0.002785 (23rd, ON); the old pins would have given
# a spuriously identical drift34 (their e35 error enters r3435 at the
# 1.5e-5-rel level -- the drift law was robust to the revision, but
# the RATIO value -2.150795 is now the clean-pin value).  (v) K2791
# relation CLOSED at n=33 WITH THE PROVED PAIR: C33 = G'e34 + H'(c0)e33
# reproduces the e33-kit Cfit4/Cfit5 (|diff| 0.06/0.71, gated at 1)
# and the rest33-route Richardson re-extraction on the pair (1e2,1e3)
# gates at rel 1e-3.  (vi) route (b) < 1e-41: the convolution reaches
# d-degree 32 with the 33-entry d-array (d33 = -e34; vs d-degree 31
# for e33): the primary wall for the machine-generated 12310-term
# EO34 equation.  (vii) the cross-validation gate is full-string
# equality on all 51 published e33 prec130 rows (the NMAX=34 extension
# reproduces them byte-exact; the lineage is now
# three-extension-stable).  (viii) the K2824 estimate regressions:
# the Newton 3/4/5/6-fit gates (10/15/15/15) carry the measured
# model-truncation floor ~7-10 abs (the fits sit sharp-side of the
# closed form), the H'-route Cfit4 gate (5) carries the C-fit
# truncation tail (+0.80 measured by the e34 main run), and the raw
# e34_j(1e3) residual gate (500) carries the 7-s.f. rounding of the
# published raw witness (the model now uses the CLEAN pins).
