"""precheck_L43.py — constructor-only precheck for L(43)=(43,1), d=2 side.

Builds NumL43 via the independent constructor build_NumL_a(43) (K8303 G6
lineage) and checks the 0111z advance-computation predictions (dec71945,
research/log/2027-01-01-0111z-fast-lane-caps-m4-exitL43-predict.md) BEFORE
adapting the verifier. Claim-first: every target below is an assertion that
can output **REFUTED**. The 0111z predictions came from predict_L43.py,
a SAME-CONSTRUCTOR advance run — this precheck is a fresh claim-first
re-implementation written from the published precheck_L42.py pattern
(fc84fbaa kit), NOT an independent verification in the strict sense
(same constructor); the deeper corroboration is the 6-gate
verify_exitL43_phase.py produced afterwards by adapt_exitL43.py.

  P1  e(2) = 100 (+2 — the +2/+3 uncertainty resolves to +2; the
      deterministic e(2) series a=8..43 ends ..., 88, 90, 93, 95, 98, 100;
      from a=40 the increments alternate +3/+2 (40:+3, 41:+2, 42:+3,
      43:+2) -> a=44 predicted +3 = 103, observation law, unproven)
  P2  e(3) = 266 (+6 — the K8348/K8352 closed form
      e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
      r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(3) = 6 — the THIRD
      consecutive out-of-sample hit (a=41: 253, a=42: 260, a=43: 266))
      m(2) = 36 (BOTH L3 stall laws agree at a=43: old
      a-5-floor((a-22)/8) = 43-5-2 = 36 and the K8338 L3-PRIME
      a-5-floor((a-21)/8) = 36 — the laws branch only at a = 5 mod 8
      and 43 = 3 mod 8; next branch a=45, where the 0112z adjudication
      (cc747fb8) says the OLD law wins and L3-PRIME fails);
      m(3) = 40 = a-3 (SIXTH year on the a-3 line, the 2010z K8352
      offset-block model [38,55] -> -1)
  P3/P4  TRIPLE FRONT-EVENT YEAR (second-ever multi front-event year
      after the a=41 quadruple): v=2 ADVANCES to the 11-level front
      {0..10} (k_lo=11 FOURTH firing of the every-3 line 34, 37, 40, 43;
      the THIRD structural nest extension in the verify adapt — the
      k_lo=12 dead branch is created for the a=46 advance); v=3 KEEPS
      {0..6} (3rd year); v=4 KEEPS the 5-point deepened seed
      {0,1,2,3,4} (3rd year of the FIRST 5-point seed; d_4 equality
      THIRD year); v=5 ADVANCES to the 4-point front {0,1,2,3} (FIRST
      v=5 four-point year — d_3(5) = 0 is the d_3 equality EXTENSION
      {4,5}); v=6 ADVANCES to the 3-point front {0,1,2} (FIRST v=6
      three-point year — d_2(6) = 0 is the d_2 equality EXTENSION
      {4,5,6}); v=7 KEEPS {0,1} (3rd year); v=8 KEEPS {0} (7th year;
      next advance a=46); v=9 KEEPS {0} (3rd year); v=10 KEEPS the
      EMPTY front (seed(10) = 45 = 4*10+5, SEED-T). Equality sets:
      d_0 {4..9} KEPT, d_1 {4,5,6,7} KEPT, d_2 {4,5,6} EXTENDED (+6),
      d_3 {4,5} EXTENDED (+5), d_4 {4} KEPT
  P5  degenerate region tv <= 41: KEPT at 48 tracked points, ZERO new
      (a-2 = 41 is PRIME — the K8334 DEGEN-GROWTH law says growth only
      on composite a-2; 42 = 2*3*7 at a=44 predicts growth)
  P6  VSTAR-A 30th consecutive hit: A44(3) < 0 < A44(4), v*(43) = 4
  P7  lead structure: A44 = 36 v^41 + ..., v^42 coeff 0; A44(v) =
      2v^3(v+1)^39 - (v+1)^42 - v^42
  P8  D^44 NumL43 = 44! * A44(v); t^1 coefficient = +43! (alternating
      rule: L(41) +41!, L(42) -42!, L(43) +43!)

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
    (Same constructor as K8303 G6 / K8305-K8369 G2.)"""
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


A = 43
NUML43_TPOLY = build_NumL_a(A)
DEG = len(NUML43_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL43(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML43_TPOLY[k], v)
    return r


def A44(v):
    return 2 * v**3 * (v + 1)**39 - (v + 1)**42 - v**42


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL43(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 44)")
    assert DEG == 44

    # t^1 coefficient: alternating rule L(38) -38!, L(39) +39!, L(40) -40!,
    # L(41) +41!, L(42) -42!, L(43) +43! (check BEFORE any table embedding:
    # the factorial may collide with a normal coefficient — the L(37)/L(33)/
    # L(34) trap; sign EXTRACTED from the constructor, never predicted)
    F43 = 1
    for i in range(1, 44):
        F43 *= i
    assert NUML43_TPOLY[1] == [F43, 0], (NUML43_TPOLY[1][:2], F43)
    print("t^1 coefficient PASS: +43! (alternating rule), 43! =", F43)

    # P7 lead structure
    lead_cs = NUML43_TPOLY[44]
    a44_poly = [0] * 43
    # 2 v^3 (v+1)^39
    for j in range(40):
        a44_poly[j + 3] += 2 * comb(39, j)
    # -(v+1)^42
    for j in range(43):
        a44_poly[j] -= comb(42, j)
    # -v^42
    a44_poly[42] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (43 elements, v^0..v^42 with v^42 coeff 0)
    assert lead_cs == a44_poly, (lead_cs, a44_poly)
    assert a44_poly[42] == 0 and a44_poly[41] == 36, a44_poly[40:43]
    print("P7 PASS: A44 lead v^42 coeff 0, v^41 coeff 36 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A44(v), v
    print("P7b PASS: A44(v) closed form 2v^3(v+1)^39-(v+1)^42-v^42, 14 values")

    # P6 VSTAR-A
    assert A44(3) < 0 < A44(4), (A44(3), A44(4))
    print("P6 PASS: A44(3) =", A44(3), "< 0 < A44(4) =", A44(4),
          "-> v*(43) = 4, VSTAR-A 30th consecutive hit")
    assert A44(2) == -11 * 3**39 - 2**42
    assert A44(3) == -10 * 4**39 - 3**42
    print("P6b PASS: closed values A44(2), A44(3)")

    # P8 D^44 constant
    F44 = F43 * 44
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 44) == F44 * A44(v), v
        assert dNum(9, v, 44) == dNum(4, v, 44)
    print("P8 PASS: D^44 NumL43 = 44! * A44(v), 44! =", F44)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 100), (3, 266)):
        t = 4
        assert NumL43(4, v) == 0, (v, NumL43(4, v))
        while NumL43(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL43(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 36), (3, 40)):
        ks = [dNum(4, v, k) for k in range(45)]
        m = max(k for k in range(45) if ks[k] > 0)
        for k in range(m + 1, 45):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))
    print("P2b m(2): BOTH L3 stall laws agree at a=43 (branch only at a=5")
    print("    mod 8, 43 = 3 mod 8; next branch a=45 — the 0112z adjudication")
    print("    (cc747fb8) says the OLD law wins there). m(3) = 40 = a-3:")
    print("    offset block [38,55] -> -1, 6th year (K8352 model).")

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..10
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                 3: [0, 1, 2, 3, 4, 5, 6], 4: [0, 1, 2, 3, 4],
                 5: [0, 1, 2, 3], 6: [0, 1, 2], 7: [0, 1], 8: [0], 9: [0],
                 10: []}
    for v in range(2, 11):
        front = [k for k in range(45) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # equality sets for d_0..d_4 over v >= 4 (FRONT-DEPTH structure)
    for k, pred in ((0, [4, 5, 6, 7, 8, 9]), (1, [4, 5, 6, 7]),
                    (2, [4, 5, 6]), (3, [4, 5]), (4, [4])):
        eq = [v for v in range(4, 20) if dNum(4, v, k) == 0]
        ok = eq == pred
        print("d_%d equality set (v=4..19): %s (predicted %s) %s" %
              (k, eq, pred, "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 41
    pts = [(t, v) for t in range(4, 42) for v in range(2, 42)
           if t * v <= 41 and v >= 2]
    print("P5 degenerate region tv <= 41: %d points (predicted 48)" % len(pts))
    new41 = [(t, v) for (t, v) in pts if t * v == 41]
    print("   tv = 41 new points:", new41,
          "(predicted [] — a-2 = 41 is PRIME, zero growth, K8334 DEGEN-GROWTH)")
    print("   below-engine note: all tracked points have t <= %d < e(2) = 100"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 11):
        print("NumL43(4..9, %d):" % v, [NumL43(t, v) for t in range(4, 10)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 266/100 = %.4f (prev 260/98 = %.4f)" %
          (266 / 100, 260 / 98))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
