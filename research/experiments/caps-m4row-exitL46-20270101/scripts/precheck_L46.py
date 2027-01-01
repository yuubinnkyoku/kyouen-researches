"""precheck_L46.py — constructor-only precheck for L(46)=(46,1), d=2 side.

Builds NumL46 via the independent constructor build_NumL_a(46) (K8303 G6
lineage) and checks the 0225z advance-computation predictions (92d0b6af,
research/experiments/caps-m4row-exitL46-predict-20270101/predict_L46.py)
and the 0225z scope claim (be09a553) BEFORE adapting the verifier.
Claim-first: every target below is an assertion that can output
**REFUTED**. The 0225z predictions came from predict_L46.py, a
SAME-CONSTRUCTOR advance run — this precheck is a fresh claim-first
re-implementation written from the published precheck_L45.py pattern
(caps-m4row-exitL45-20270101 kit), NOT an independent verification in
the strict sense (same constructor); the deeper corroboration is the
6-gate verify_exitL46_phase.py produced afterwards by adapt_exitL46.py.

  P1  e(2) = 108 (+3 — from a=40 the increments alternate +3/+2
      (40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2, 46:+3), SEVEN
      consecutive terms; observation law, unproven. Deterministic series
      a=38..46: 90, 93, 95, 98, 100, 103, 105, 108)
      e(3) = 285 (+6 — the K8348/K8352 closed form
      e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
      r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(1) = 25 — the SIXTH
      consecutive out-of-sample hit (a=41: 253, a=42: 260, a=43: 266,
      a=44: 272, a=45: 279, a=46: 285). Ratio 285/108 = 2.6389 turns
      down from 2.6571 (+3 years push the ratio down)
  P2  m(2) = 38 (46 = 6 mod 8, OUTSIDE the L3 branch years a = 5 mod 8:
      old L3 stall law a-5-floor((a-22)/8) = 46-5-3 = 38 and K8338
      L3-PRIME a-5-floor((a-21)/8) = 38 AGREE; the a-7 straight line
      = 39 takes its FIRST LOSS — the winning law diverges from the
      a-7 line for the first time; 46 is a STALL year (46 = 6 mod 8))
      m(3) = 43 = a-3 (NINTH year on the a-3 line, the 2010z K8352
      offset-block model [38,55] -> -1)
  P3/P4  TRIPLE FRONT-EVENT YEAR (the most eventful year observed):
      v=2 ADVANCES to the 12-LEVEL front {0..11} (k_lo=12 FIRST FIRING
      — the every-3 line 34, 37, 40, 43, 46), v=4 DEEPENS to the
      6-POINT seed {0..5} (every-5 line; 21st t-deepening), v=8
      ADVANCES to the two-point seed {0,1} (10th year of the sowing,
      first advance); all other fronts KEPT: v=3 {0..7} (2nd year of
      the 8-level front); v=5 {0,1,2,3} (4th year); v=6 {0,1,2} (4th
      year); v=7 {0,1} (6th year); v=9 {0} (6th year); v=10 {0}
      (2nd year); v=11..13 on the POSITIVE side, d_0(4,11) > 0,
      seed(11) = 49 = 4*11+5, untracked.
      Equality sets: d_0 {4..10} KEPT; d_1 EXTENDS to the FIVE-VALUE
      {4..8} (v=8 advance); d_2 {4,5,6}, d_3 {4,5}, d_4 {4} KEPT;
      d_5 {4} NEW (v=4 6-point deepening)
  P5  degenerate region tv <= 44: 55 tracked points, THREE-POINT
      growth (a-2 = 44 = 2^2*11 composite, K8334 DEGEN-GROWTH): the new
      points are (4,11), (11,4), (22,2) — NOTE (2,22) has t = 2 < 4 and
      is OUTSIDE the t >= 4 convention (erratum 8bab5332 to the K8376
      "next a=46" text; the growth is THREE points, 52 -> 55)
  P6  VSTAR-A 33rd consecutive hit: A47(3) < 0 < A47(4), v*(46) = 4
      (the lead side is universally proved by VSTAR-A-LEAD-COMPLETE,
      ad7f4f1b; the b-side run extends to 33)
  P7  lead structure: A47 = 39 v^44 + ..., v^45 coeff 0; A47(v) =
      2v^3(v+1)^42 - (v+1)^45 - v^45
  P8  D^47 NumL46 = 47! * A47(v); t^1 coefficient = -46! (alternating
      rule: L(44) -44!, L(45) +45!, L(46) -46!)

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, v = w-2, N = t(w-1).
"""

import sys
from math import comb


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


# v-polynomial arithmetic (lists, ascending)
def vadd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r


def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def vscale(a, c):
    return [c * x for x in a]


def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8375 G2.)"""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    def NL(j):
        return lin(1, 1, j)

    def TV(i):
        return lin(0, 1, i)

    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r

    def tscale(p, c):
        return [vscale(x, c) for x in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num


A = 46
NUML46_TPOLY = build_NumL_a(A)
DEG = len(NUML46_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL46(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML46_TPOLY[k], v)
    return r


def A47(v):
    return 2 * v**3 * (v + 1)**42 - (v + 1)**45 - v**45


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL46(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 47)")
    assert DEG == 47

    # t^1 coefficient: alternating rule L(39) +39!, L(40) -40!, L(41) +41!,
    # L(42) -42!, L(43) +43!, L(44) -44!, L(45) +45!, L(46) -46! (check
    # BEFORE any table embedding: the factorial may collide with a normal
    # coefficient — the L(37)/L(33)/L(34) trap; sign EXTRACTED from the
    # constructor, never predicted)
    F46 = 1
    for i in range(1, 47):
        F46 *= i
    assert NUML46_TPOLY[1] == [-F46, 0], (NUML46_TPOLY[1][:2], F46)
    print("t^1 coefficient PASS: -46! (alternating rule), 46! =", F46)

    # P7 lead structure
    lead_cs = NUML46_TPOLY[47]
    a47_poly = [0] * 46
    # 2 v^3 (v+1)^42
    for j in range(43):
        a47_poly[j + 3] += 2 * comb(42, j)
    # -(v+1)^45
    for j in range(46):
        a47_poly[j] -= comb(45, j)
    # -v^45
    a47_poly[45] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (46 elements, v^0..v^45 with v^45 coeff 0)
    assert lead_cs == a47_poly, (lead_cs, a47_poly)
    assert a47_poly[45] == 0 and a47_poly[44] == 39, a47_poly[43:46]
    print("P7 PASS: A47 lead v^45 coeff 0, v^44 coeff 39 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A47(v), v
    print("P7b PASS: A47(v) closed form 2v^3(v+1)^42-(v+1)^45-v^45, 14 values")

    # P6 VSTAR-A
    assert A47(3) < 0 < A47(4), (A47(3), A47(4))
    print("P6 PASS: A47(3) = ", A47(3), "< 0 < A47(4) = ", A47(4),
          "-> v*(46) = 4, VSTAR-A 33rd consecutive hit")
    assert A47(2) == -11 * 3**42 - 2**45
    assert A47(3) == -10 * 4**42 - 3**45
    print("P6b PASS: closed values A47(2), A47(3)")

    # P8 D^47 constant
    F47 = F46 * 47
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 47) == F47 * A47(v), v
        assert dNum(9, v, 47) == dNum(4, v, 47)
    print("P8 PASS: D^47 NumL46 = 47! * A47(v), 47! =", F47)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 108), (3, 285)):
        t = 4
        assert NumL46(4, v) == 0, (v, NumL46(4, v))
        while NumL46(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL46(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 38), (3, 43)):
        ks = [dNum(4, v, k) for k in range(48)]
        m = max(k for k in range(48) if ks[k] > 0)
        for k in range(m + 1, 48):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))
    print("P2b m(2): 46 = 6 mod 8 OUTSIDE the L3 branch years — old L3")
    print("    stall law 46-5-floor((46-22)/8) = 38 and K8338 L3-PRIME")
    print("    46-5-floor((46-21)/8) = 38 AGREE; the a-7 straight line 39")
    print("    takes its FIRST LOSS (the winning law diverges from the")
    print("    a-7 line for the first time; 46 is a stall year). m(3) =")
    print("    43 = a-3: offset block [38,55] -> -1, 9th year (K8352).")

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..12
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                 3: [0, 1, 2, 3, 4, 5, 6, 7], 4: [0, 1, 2, 3, 4, 5],
                 5: [0, 1, 2, 3], 6: [0, 1, 2], 7: [0, 1], 8: [0, 1],
                 9: [0], 10: [0], 11: [], 12: [], 13: []}
    for v in range(2, 14):
        front = [k for k in range(48) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))
    # v=11 positive side (seed(11) = 49, untracked)
    assert dNum(4, 11, 0) > 0, dNum(4, 11, 0)
    print("P3b PASS: v=11 on the positive side, d_0(4,11) =", dNum(4, 11, 0),
          "> 0 (seed(11) = 49 = 4*11+5)")

    # equality sets for d_0..d_4 over v >= 4 (FRONT-DEPTH structure)
    for k, pred in ((0, [4, 5, 6, 7, 8, 9, 10]), (1, [4, 5, 6, 7, 8]),
                    (2, [4, 5, 6]), (3, [4, 5]), (4, [4]), (5, [4])):
        eq = [v for v in range(4, 21) if dNum(4, v, k) == 0]
        ok = eq == pred
        print("d_%d equality set (v=4..20): %s (predicted %s) %s" %
              (k, eq, pred, "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 43
    pts = [(t, v) for t in range(4, 45) for v in range(2, 45)
           if t * v <= 44 and v >= 2]
    print("P5 degenerate region tv <= 44: %d points (predicted 55)" % len(pts))
    assert len(pts) == 55, len(pts)
    new44 = [(t, v) for (t, v) in pts if t * v == 44]
    assert new44 == [(4, 11), (11, 4), (22, 2)], new44
    print("   tv = 44 new points: %s (predicted [(4,11),(11,4),(22,2)] —"
          % (new44,))
    print("   a-2 = 44 = 2^2*11 composite, K8334 DEGEN-GROWTH; (2,22) has")
    print("   t = 2 < 4 and is OUTSIDE the t >= 4 convention (erratum")
    print("   8bab5332), THREE-point growth 52 -> 55)")
    print("   below-engine note: all tracked points have t <= %d < e(2) = 108"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 12):
        print("NumL46(4..9, %d):" % v, [NumL46(t, v) for t in range(4, 10)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 285/108 = %.4f (prev 279/105 = %.4f, turn down)" %
          (285 / 108, 279 / 105))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
