#!/usr/bin/env python3
"""verify_m0_dp4.py - M=0 RAW-STEP-4 refutation + D(p,4) M<=4 slice map (K8399, fast lane).

CONTEXT (K8365 tail-biomial program; D(p,n) = d_{p+n}(M+1-p), s_u = NumL_a(a, M+1+u, v),
M = floor((a-1)/(v+1)), N = M+1+m).  Published state before this kit:
  - D(p,4) all-row positive on M in {5..16}: K8390/K8391/K8392 (m=4 route via
    RAW-STEP-4-M5..M12 + RAW-STEP-2), K8393 (BEYOND-COL4 M in {5..8}),
    K8395 Corollary 2 (M in {13..16}), cross-checked in K8398 (G4/G4b).
  - M in {0..4}: NOT covered by any published theorem.  K8396 censused the
    u=4 certificate families and found M=0 is the only fully contaminated
    slice (D4-exact all-15-negative), so the R-MONO route cannot even start.
  - K8389 published the d_{M+5}(0) <= 0 boards: M=1 a=6 three boards
    (6,2),(6,3),(6,4) and M=2 v=2 two boards (7,2),(8,2).
  - K8398 published BEYOND-COL3-COMPLETE: D(p,3) > 0 on all boards M <= 16
    except (6,2),(7,2) (which fail only at p = M+1).

NEW RESULTS PROVED HERE (universal; hand proofs in this docstring,
machine-checked by the gates below):

  (1) Theorem RAW-STEP-4-M0-REFUTED.  RAW-STEP-4 (s_4 > (M+5) s_3) FAILS on
  the M=0 slice as follows:
    - a=6: on EVERY board (v >= 5):  E_6(k) = s4-5s3 at v=5+k equals
      -34523400 -35237930 k -14659225 k^2 -3104065 k^3 -333935 k^4 -14565 k^5,
      ALL coefficients strictly negative, hence E_6(k) < 0 for all k >= 0.
    - a=7: E_7(k) at v=6+k equals
      1730280960 +1374541560 k +408783240 k^2 +50501970 k^3 +728010 k^4
      -363690 k^5 -22770 k^6;
      E_7(k) > 0 exactly for k in [0,12] (v=6..18, 13 pinned values) and
      E_7(k) < 0 for all k >= 13: direct pins at k=13..18 (v=19..24) and the
      shifted certificate E_7(19+x) =
      -1355081832000 -483691247280 x -64592369460 x^2 -4330678770 x^3
      -157122090 x^4 -2959470 x^5 -22770 x^6, ALL coefficients negative,
      hence E_7 < 0 for all v >= 25.
  So the hypothesis (H1) at u=4 of Lemma NEWTON-PAIR (K8398) is genuinely
  necessary at M=0: d_5(0) > 0 holds on these boards (see (2)) even though
  s_4 <= 5 s_3.  This is the first exhibited failure of RAW-STEP-4 on any
  M slice and confirms K8396's census (M=0 fully contaminated) at value
  level.  a >= 8: E_a(k) has all-nonnegative coefficients for a in {8..25}
  (census, NOT a universal claim).

  (2) Theorem M0-DP4-A67.  On EVERY M=0 board with a in {6,7} (v >= a-1):
  D(p,4) > 0 for both p in {0,1} (the only rows, since M+1 = 1).
  Proof: M=0 boards have NumL_a(a,0,v) = 0 (every term carries a zero
  factor: t1,t2 via prod_{i=0..3}(tv-i), t3,t4 via the explicit t factor,
  t5 via prod_{i=0..a-1}(tv-i), t6 via (t-1)t), hence
      d_5(0) = s_4 - 5 s_3 + 10 s_2 - 10 s_1 + 5 s_0
  and the k-polynomials of d_5(0) and d_4(1) at v = a-1+k have ALL
  coefficients strictly positive (pinned below), so both are > 0 for all
  k >= 0.  Explicit certificates:
      a=6: d4(1) = 25293600 +27407040 k +11642184 k^2 +2429304 k^3
                   +249360 k^4 +10080 k^5
           d5(0) = 11342400 +13319280 k +5947560 k^2 +1278480 k^3
                   +133200 k^4 +5400 k^5
      a=7: d4(1) = 7492899168 +7456942944 k +3087116280 k^2 +680287248 k^3
                   +84129624 k^4 +5533920 k^5 +151200 k^6
           d5(0) = 5291192160 +5229122400 k +2147965560 k^2 +469193040 k^3
                   +57451320 k^4 +3736800 k^5 +100800 k^6
  Note a=6 proves d_5(0) > 0 WITHOUT RAW-STEP-4 (which fails there): the
  NEWTON-PAIR sufficient condition is not necessary.

  (3) Census M0-DP4-A8UP (finite, NOT a theorem): all 368 M=0 boards with
  a in {8..30}, v in [a-1, a+14] have D(p,4) > 0 (0 violations), and
  RAW-STEP-4-M0 holds at value level for a in {8..25} via all-nonnegative
  E_a(k) coefficients.  Conjecture M0-DP4-ALLA: D(p,4) > 0 on ALL M=0
  boards (a >= 8 part open; route: universal nonnegativity of the E_a(k)
  coefficient family, same wall as K8396 GEN (a)).

  (4) Census M14-DP4-EXCEPTIONS (finite, NOT a theorem): in the window
  M in {1..4}, a in [6,40], v in [2,45] (625 boards), D(p,4) <= 0 occurs
  on EXACTLY the five boards (6,2),(6,3),(6,4),(7,2),(8,2) - the same set
  as K8389's d_{M+5}(0) <= 0 boards - with violation p-sets:
      (6,2): p in {0,1,2}; (6,3): p in {0,1,2}; (6,4): p in {1,2};
      (7,2): p in {1,2,3}; (8,2): p in {3}.
  Every violation at p = M+1 coincides with K8389's published d_{M+5}(0)
  values; the additional violations at p < M+1 are new pinned data.
  M in {3,4}: ZERO violations in the window.  D(p,3)'s exception boards
  (6,2),(7,2) (K8398) are a subset of these five.

GATES (deterministic, stdlib only, exact int/Fraction, fail-closed):
  G1-REG    engine regression: K8398 col-3 pins on (6,2),(7,2), M=0 s-values,
            d_5(0) expansion identity (NumL_a(a,0,v) = 0 on M=0 boards).
  G2-REFUTE RAW-STEP-4-M0 refutation certificates (E_6, E_7, shift-19).
  G3-A67    Theorem M0-DP4-A67 certificates (4 k-polynomials, all-positive).
  G4-M0CEN  M=0 census a in {8..30} (368 boards) + E_a(k) nonneg a in {8..25}.
  G5-M14CEN M in {1..4} census (625 boards) - exactly the pinned 12 violations.
  G6-TIE    K8389 d_{M+5}(0) pins and K8398 col-3 pins on the five boards.

Run: python3 scripts/verify_m0_dp4.py
(stdout: the JSON record; stderr: pass/fail line).  check.py/build.py not run
(PC unreachable in this session).  The 11x11 empty board remains UNKNOWN; no
verdicts consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's exclusive prerogative.
"""
import json
import sys
import time
from math import comb

t0 = time.time()
CHECKS = 0
FAILS = []
GATES = []


def chk(cond, gate, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(f"{gate}: {label}")


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))


def params(a, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    c = v - r
    return M, r, c


def D(p, n, a, v):
    M = params(a, v)[0]
    return diff(p + n, M + 1 - p, a, v)


def poly_eval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def interpolate(xs, ys):
    n = len(xs)
    coeffs = [0] * n
    from fractions import Fraction
    coeffs = [Fraction(0)] * n
    for i in range(n):
        basis = [Fraction(1)]
        for j in range(i):
            nb = [Fraction(0)] * (len(basis) + 1)
            for k, bc in enumerate(basis):
                nb[k] += bc * (-xs[j])
                nb[k + 1] += bc
            basis = nb
        c = list(map(Fraction, ys[:i + 1]))
        for j in range(1, i + 1):
            for m in range(i, j - 1, -1):
                c[m] = (c[m] - c[m - 1]) / (xs[m] - xs[m - j])
        dd = c[-1]
        for k, bc in enumerate(basis):
            coeffs[k] += bc * dd
    return coeffs


def kpoly(a, fn, extra=55):
    vals = [fn(v) for v in range(a - 1, a - 1 + extra)]
    d = vals[:]
    deg = 0
    while len(set(d)) > 1:
        d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
        deg += 1
    cs = interpolate(list(range(deg + 1)), vals[:deg + 1])
    for k in range(deg + 1, extra - 5):
        chk(poly_eval(cs, k) == vals[k], "KP", f"kpoly a={a} verify k={k}")
    return cs, deg


def shift_poly(cs, K):
    from fractions import Fraction
    n = len(cs)
    res = [Fraction(0)] * n
    for i, c in enumerate(cs):
        pows = [Fraction(1)]
        for _ in range(i):
            pows.append(pows[-1] * K)
        for j in range(i + 1):
            res[j] += c * comb(i, j) * pows[i - j]
    return res


# ============ pinned data (extracted from the engine, independent re-derivation below)
E6_KPOLY = [-34523400, -35237930, -14659225, -3104065, -333935, -14565]
E7_KPOLY = [1730280960, 1374541560, 408783240, 50501970, 728010, -363690, -22770]
E7_SHIFT19 = [-1355081832000, -483691247280, -64592369460, -4330678770,
              -157122090, -2959470, -22770]
A6_D4_1 = [25293600, 27407040, 11642184, 2429304, 249360, 10080]
A6_D5_0 = [11342400, 13319280, 5947560, 1278480, 133200, 5400]
A7_D4_1 = [7492899168, 7456942944, 3087116280, 680287248, 84129624, 5533920, 151200]
A7_D5_0 = [5291192160, 5229122400, 2147965560, 469193040, 57451320, 3736800, 100800]
E7_V6_24 = [1730280960, 3564449280, 6517065600, 10850500800, 16721791200,
            24098009760, 32655242880, 41661172800, 49841265600, 55228564800,
            54997090560, 45278844480, 20964420000, -24512781600, -99408729600,
            -213917336640, -380435425920, -613844092800, -931806460800]
M14_VIOL = [
    (1, 6, 2, 0, -985152), (1, 6, 2, 1, -994800), (1, 6, 2, 2, -865440),
    (1, 6, 3, 0, -1025856), (1, 6, 3, 1, -2306880), (1, 6, 3, 2, -2531520),
    (1, 6, 4, 1, -2343840), (1, 6, 4, 2, -5163840),
    (2, 7, 2, 1, -14492160), (2, 7, 2, 2, -21296160), (2, 7, 2, 3, -20371680),
    (2, 8, 2, 3, -1048320),
]
K8389_TIE = {(6, 2): -865440, (6, 3): -2531520, (6, 4): -5163840,
             (7, 2): -20371680, (8, 2): -1048320}
K8398_COL3 = {(6, 2): [179184, 9648, -129360], (7, 2): [30350592, 17172864, 6804000, -924480]}

c1, f1 = 0, len(FAILS)

# ============================== G1-REG
g = "G1-REG"
# (a) K8398 col-3 pins on the two exception boards
for (a, v), expect in K8398_COL3.items():
    M = params(a, v)[0]
    for p in range(0, M + 2):
        chk(D(p, 3, a, v) == expect[p], g, f"K8398 col3 pin ({a},{v}) p={p}")
# (b) M=0 boards: NumL_a(a,0,v) = 0 (the d_5(0) expansion basis)
for a in range(6, 16):
    for v in range(a - 1, a + 6):
        chk(NumL_a(a, 0, v) == 0, g, f"NumL_a(a,0,v)=0 a={a} v={v}")
        chk(params(a, v)[0] == 0, g, f"M=0 a={a} v={v}")
# (c) d_5(0) expansion identity on M=0 boards:
# d5(0) = s4 - 5 s3 + 10 s2 - 10 s1 + 5 s0 (since NumL_a(a,0,v)=0)
for a in range(6, 14):
    for v in range(a - 1, a + 5):
        s = [NumL_a(a, 1 + u, v) for u in range(5)]
        lhs = diff(5, 0, a, v)
        rhs = s[4] - 5 * s[3] + 10 * s[2] - 10 * s[1] + 5 * s[0]
        chk(lhs == rhs, g, f"d5(0) expansion a={a} v={v}")
# (d) s-value pins a=6 v=5 (from exploration, engine-anchored)
s65 = [NumL_a(6, 1 + u, 5) for u in range(5)]
chk(s65 == [360, 262080, 4848480, 31774080, 124347000], g, "s pins a=6 v=5")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G2-REFUTE
g = "G2-REFUTE"
# (a) E_6 k-poly: re-derive and pin
cs6, deg6 = kpoly(6, lambda v: NumL_a(6, 5, v) - 5 * NumL_a(6, 4, v))
chk([int(c) for c in cs6] == E6_KPOLY, g, "E6 kpoly pinned coeffs")
chk(deg6 == 5, g, f"E6 degree {deg6}")
chk(all(c < 0 for c in cs6), g, "E6 all coefficients negative")
chk(poly_eval(cs6, 0) == -34523400, g, "E6(0) pin")
for k in range(0, 30):
    v = 5 + k
    chk(poly_eval(cs6, k) == NumL_a(6, 5, v) - 5 * NumL_a(6, 4, v), g,
        f"E6 engine tie k={k}")
    chk(poly_eval(cs6, k) < 0, g, f"E6(k) < 0 k={k}")
# (b) E_7 k-poly: re-derive and pin
cs7, deg7 = kpoly(7, lambda v: NumL_a(7, 5, v) - 5 * NumL_a(7, 4, v))
chk([int(c) for c in cs7] == E7_KPOLY, g, "E7 kpoly pinned coeffs")
chk(deg7 == 6, g, f"E7 degree {deg7}")
for k in range(0, 30):
    v = 6 + k
    chk(poly_eval(cs7, k) == NumL_a(7, 5, v) - 5 * NumL_a(7, 4, v), g,
        f"E7 engine tie k={k}")
# (c) E_7 value pins v=6..24 (19 values: 13 positive, 6 negative)
for i, val in enumerate(E7_V6_24):
    v = 6 + i
    chk(NumL_a(7, 5, v) - 5 * NumL_a(7, 4, v) == val, g, f"E7 pin v={v}")
    chk(poly_eval(cs7, v - 6) == val, g, f"E7 kpoly pin v={v}")
for i in range(0, 13):
    chk(E7_V6_24[i] > 0, g, f"E7 positive v={6+i}")
for i in range(13, 19):
    chk(E7_V6_24[i] < 0, g, f"E7 negative v={6+i}")
# (d) shift-19 certificate: E7(19+x) all-negative
s19 = shift_poly(cs7, 19)
chk([int(c) for c in s19] == E7_SHIFT19, g, "E7 shift19 pinned coeffs")
chk(all(c < 0 for c in s19), g, "E7(19+x) all coefficients negative")
for x in range(0, 12):
    chk(poly_eval(s19, x) == poly_eval(cs7, 19 + x), g, f"shift tie x={x}")
    chk(poly_eval(s19, x) < 0, g, f"E7(19+x) < 0 x={x}")
# (e) first nonpositive v for a=7 is exactly 19
first = None
for v in range(6, 25):
    if NumL_a(7, 5, v) - 5 * NumL_a(7, 4, v) <= 0:
        first = v
        break
chk(first == 19, g, f"first nonpositive v = {first}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G3-A67
g = "G3-A67"
for a, pin_d4, pin_d5 in ((6, A6_D4_1, A6_D5_0), (7, A7_D4_1, A7_D5_0)):
    csA, degA = kpoly(a, lambda v: diff(4, 1, a, v))
    csB, degB = kpoly(a, lambda v: diff(5, 0, a, v))
    chk([int(c) for c in csA] == pin_d4, g, f"a={a} d4(1) pinned coeffs")
    chk([int(c) for c in csB] == pin_d5, g, f"a={a} d5(0) pinned coeffs")
    chk(degA == a - 1 and degB == a - 1, g, f"a={a} degrees {degA},{degB}")
    chk(all(c > 0 for c in csA), g, f"a={a} d4(1) all coefficients positive")
    chk(all(c > 0 for c in csB), g, f"a={a} d5(0) all coefficients positive")
    for k in range(0, 25):
        v = a - 1 + k
        chk(params(a, v)[0] == 0, g, f"a={a} v={v} M=0")
        chk(poly_eval(csA, k) == D(0, 4, a, v), g, f"a={a} D(0,4) tie k={k}")
        chk(poly_eval(csB, k) == D(1, 4, a, v), g, f"a={a} D(1,4) tie k={k}")
        chk(D(0, 4, a, v) > 0, g, f"a={a} D(0,4)>0 k={k}")
        chk(D(1, 4, a, v) > 0, g, f"a={a} D(1,4)>0 k={k}")
# M=0 boards have exactly p in {0,1}: M+1 = 1
for a in (6, 7):
    for v in (a - 1, a, a + 3):
        chk(params(a, v)[0] == 0 and params(a, v)[0] + 1 == 1, g,
            f"p-domain a={a} v={v}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G4-M0CEN
g = "G4-M0CEN"
n_boards = 0
for a in range(8, 31):
    for v in range(a - 1, a + 15):
        chk(params(a, v)[0] == 0, g, f"census M=0 a={a} v={v}")
        n_boards += 1
        for p in (0, 1):
            chk(D(p, 4, a, v) > 0, g, f"D(p,4)>0 a={a} v={v} p={p}")
chk(n_boards == 368, g, f"census size {n_boards}")
# RAW-STEP-4-M0 holds at value level for a in {8..25} (all-nonneg E_a(k))
for a in range(8, 26):
    csE, degE = kpoly(a, lambda v: NumL_a(a, 5, v) - 5 * NumL_a(a, 4, v), extra=45)
    chk(all(c >= 0 for c in csE), g, f"E_a kpoly nonneg a={a}")
    chk(degE == a - 1, g, f"E_a degree a={a}")
    for k in range(0, 12):
        v = a - 1 + k
        chk(poly_eval(csE, k) == NumL_a(a, 5, v) - 5 * NumL_a(a, 4, v), g,
            f"E_a engine tie a={a} k={k}")
        chk(NumL_a(a, 5, v) - 5 * NumL_a(a, 4, v) > 0, g,
            f"RAW-STEP-4-M0 a={a} v={v}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G5-M14CEN
g = "G5-M14CEN"
viol = []
n_boards = 0
for a in range(6, 41):
    for v in range(2, 46):
        M = params(a, v)[0]
        if M not in (1, 2, 3, 4):
            continue
        n_boards += 1
        for p in range(0, M + 2):
            d = D(p, 4, a, v)
            if d <= 0:
                viol.append((M, a, v, p, d))
chk(n_boards == 625, g, f"window size {n_boards}")
chk(len(viol) == 12, g, f"violation count {len(viol)}")
chk(sorted(viol) == sorted(M14_VIOL), g, "violations match pinned set")
vset = {(x[1], x[2]) for x in viol}
chk(vset == {(6, 2), (6, 3), (6, 4), (7, 2), (8, 2)}, g, f"violation boards {vset}")
# violation p-sets per board
psets = {}
for (M, a, v, p, d) in viol:
    psets.setdefault((a, v), []).append(p)
chk(sorted(psets[(6, 2)]) == [0, 1, 2], g, "(6,2) pset")
chk(sorted(psets[(6, 3)]) == [0, 1, 2], g, "(6,3) pset")
chk(sorted(psets[(6, 4)]) == [1, 2], g, "(6,4) pset")
chk(sorted(psets[(7, 2)]) == [1, 2, 3], g, "(7,2) pset")
chk(sorted(psets[(8, 2)]) == [3], g, "(8,2) pset")
# M in {3,4}: zero violations
chk(all(x[0] in (1, 2) for x in viol), g, "no M in {3,4} violations")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G6-TIE
g = "G6-TIE"
# (a) K8389 d_{M+5}(0) pins on the five boards
for (a, v), expect in K8389_TIE.items():
    M = params(a, v)[0]
    chk(diff(M + 5, 0, a, v) == expect, g, f"K8389 dM5(0) pin ({a},{v})")
    chk(D(M + 1, 4, a, v) == expect, g, f"D(M+1,4) = dM5(0) ({a},{v})")
    chk(expect < 0, g, f"dM5(0) < 0 ({a},{v})")
# (b) K8398 col-3 pins (subset of G1, re-checked on the five-board set)
for (a, v) in [(6, 2), (7, 2)]:
    M = params(a, v)[0]
    for p in range(0, M + 2):
        chk(D(p, 3, a, v) == K8398_COL3[(a, v)][p], g, f"K8398 tie ({a},{v}) p={p}")
# (c) the five boards are exactly the boards where d_{M+5}(0) <= 0 in the window
bad = []
for a in range(6, 41):
    for v in range(2, 46):
        M = params(a, v)[0]
        if M not in (1, 2, 3, 4):
            continue
        if diff(M + 5, 0, a, v) <= 0:
            bad.append((a, v))
chk(set(bad) == {(6, 2), (6, 3), (6, 4), (7, 2), (8, 2)}, g,
    f"dM5(0)<=0 boards {set(bad)}")
# (d) D(p,3) exception boards (K8398) are a subset of the five
col3_bad = []
for a in range(6, 41):
    for v in range(2, 46):
        M = params(a, v)[0]
        if M not in (1, 2, 3, 4):
            continue
        for p in range(0, M + 2):
            if D(p, 3, a, v) <= 0:
                col3_bad.append((a, v))
                break
chk(set(col3_bad) == {(6, 2), (7, 2)}, g, f"col3 exception boards {set(col3_bad)}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== report
elapsed = time.time() - t0
report = {
    "kit": "caps-m4row-m0dp4-20270101",
    "lane": "fast",
    "date": "2027-01-01",
    "gates": [{"gate": gg, "checks": cc, "fails": ff} for gg, cc, ff in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "status": "PASS" if not FAILS else "FAIL",
    "fail_samples": FAILS[:20],
    "census": {
        "m0_a8_30_boards": 368,
        "m14_window_boards": 625,
        "m14_violation_boards": ["(6,2)", "(6,3)", "(6,4)", "(7,2)", "(8,2)"],
        "m14_violations": 12,
        "rawstep4_m0_refuted": "a=6 all v>=5; a=7 v>=19 (universal, certificates)",
        "rawstep4_m0_holds_census": "a in {8..25} (all-nonneg E_a(k), NOT universal)",
        "m0_dp4_a67": "universal: D(p,4) > 0 on all M=0 boards with a in {6,7}",
        "conjecture_m0_dp4_alla": "D(p,4) > 0 on ALL M=0 boards (a>=8 open)",
    },
    "deterministic": True,
}
print(json.dumps(report, indent=1))
if FAILS:
    print(f"\n*** {len(FAILS)} FAILURES ***", file=sys.stderr)
    sys.exit(1)
print(f"ALL GATES PASS ({CHECKS} checks, {elapsed:.1f}s) "
      f"[output JSON is byte-reproducible]", file=sys.stderr)
