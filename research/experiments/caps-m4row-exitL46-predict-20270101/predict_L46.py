"""predict_L46.py — advance computation for L(46)=(46,1), d=2 side.

NO claim exists yet for L(46). This script builds NumL46 via the
independent constructor build_NumL_a(46) (K8303 G6 lineage) and CONFIRMS
or CORRECTS the predictions recorded in the K8376 item (0225z fast lane,
"next a=46" section), so the next hourly lane run gets exact targets:

  Y1  a=46 is a TRIPLE FRONT-EVENT YEAR candidate (would be the most
      eventful year observed): v=2 ADVANCES to the 12-level front
      {0..11} (k_lo = 12 FIRST FIRING — the every-3 line 34, 37, 40,
      43, 46), v=4 DEEPENS to the 6-point seed {0..5} (every-5 line),
      and v=8 ADVANCES to the two-point seed {0,1} (seed(8) = 37; the
      front-depth closed form depth(v,46) = max(0, 1+floor((41-4v)/(v+1)))
      gives 12, 8, 6, 4, 3, 2, 2, 1, 1, 0 for v = 2..11). All other
      fronts kept: v=3 {0..7} (2nd year), v=5 {0,1,2,3} (4th),
      v=6 {0,1,2} (4th), v=7 {0,1} (6th), v=9 {0} (6th), v=10 {0}
      (2nd), v=11 positive-side untracked (seed(11) = 49)
  Y2  e(3) = 285 (pair-law 260 + 32*floor(3/5) + r(46 mod 5) = 260 + 0 +
      25, r(1) = 25; would be the 6th consecutive out-of-sample hit)
  Y3  e(2) = 108 (+3 — the +3/+2 alternation from a=40 would hold SEVEN
      consecutive terms: 40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2,
      46:+3; observation law UNPROVEN, so a mismatch here is informative)
  Y4  m(2): 46 = 6 mod 8 (outside the L3 branch years a = 5 mod 8).
      Old L3 stall law 46-5-floor((46-22)/8) = 38, K8338 L3-PRIME
      46-5-floor((46-21)/8) = 38 (both L3 laws AGREE), a-7 straight
      line = 39 — the FIRST candidate year where the winning law may
      diverge from the a-7 line. The constructor decides. m(3) = 43 =
      a-3 (9th year on the a-3 line, offset block [38,55] -> -1)
  Y5  degenerate region tv <= 44: THREE-POINT GROWTH predicted
      (a-2 = 44 = 2^2*11 composite, K8334 DEGEN-GROWTH): the new
      points are (22,2), (11,4), (4,11) — 55 total. NOTE (erratum to
      the K8376 "next a=46" text): (2,22) has t = 2 < 4 and is OUTSIDE
      the t >= 4 convention, so the growth is THREE points, not four
  Y6  v_A(46) = 4 (A47(3) < 0 < A47(4), 33rd VSTAR-A consecutive; lead
      side UNIVERSALLY PROVED for all a >= 18 by the 0115z lane
      VSTAR-A-LEAD-COMPLETE, ad7f4f1b/4fe15413), A47(v) =
      2 v^3 (v+1)^42 - (v+1)^45 - v^45, v^45 coeff 0, v^44 coeff 39
      (= a-7)
  Y7  t^1 coefficient = -46! (alternating rule: L(45) +45! -> L(46)
      -46!), D^47 NumL46 = 47! * A47(v)
  Y8  equality sets: d_0 {4..10} KEPT (positivity from v = 11), d_1
      {4,5,6,7} KEPT unless v=8 advances (then {4..8}, positivity from
      v = 9), d_2 {4,5,6} KEPT, d_3 {4,5} KEPT, d_4 {4} KEPT, d_5 {4}
      NEW (v=4 6-point deepening)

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
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def vscale(a, c):
    return [x * c for x in a]


def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8376 G2.)"""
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


def coeffs_at(v):
    """Pre-evaluate the v-polynomials once (fast deep-tail scans)."""
    return [pval(NUML46_TPOLY[k], v) for k in range(DEG + 1)]


def Num_from_cs(cs, t):
    r = 0
    for c in reversed(cs):
        r = r * t + c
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

    # Y7 t^1 coefficient: -46! (alternating rule)
    F45 = 1
    for i in range(1, 46):
        F45 *= i
    F46 = F45 * 46
    t1cs = NUML46_TPOLY[1]
    ok_t1 = t1cs == [-F46, 0]
    print("Y7 t^1 coefficient: %s (-46! expected, alternating rule "
          "L(45) +45! -> L(46) -46!)" % ("CONFIRMED" if ok_t1 else
          "**MISMATCH** " + str(t1cs[:2])))

    # Y6 lead structure: A47(v) = 2 v^3 (v+1)^42 - (v+1)^45 - v^45
    lead_cs = NUML46_TPOLY[47]
    a47_poly = [0] * 46
    for j in range(43):
        a47_poly[j + 3] += 2 * comb(42, j)
    for j in range(46):
        a47_poly[j] -= comb(45, j)
    a47_poly[45] -= 1
    ok_lead = lead_cs == a47_poly
    print("Y6b lead == 2v^3(v+1)^42-(v+1)^45-v^45:",
          "CONFIRMED" if ok_lead else "**MISMATCH**")
    print("    v^45 coeff =", a47_poly[45], "(expect 0), v^44 coeff =",
          a47_poly[44], "(a-7 = 39)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A47(v), v
    print("    A47(v) closed form matches lead, v = 1..14")
    print("    A47(2) =", A47(2))
    print("    A47(3) =", A47(3))
    print("    A47(4) =", A47(4))
    ok_va = A47(3) < 0 < A47(4)
    print("Y6 v_A(46):", "4 CONFIRMED (A47(3) < 0 < A47(4)) — 33rd VSTAR-A"
          " (lead side universally proved, 0115z VSTAR-A-LEAD-COMPLETE)"
          if ok_va else "**v_A(46) != 4**")
    assert A47(2) == -11 * 3**42 - 2**45, A47(2)
    assert A47(3) == -10 * 4**42 - 3**45, A47(3)
    print("    closed values A47(2) = -11*3^42-2^45, A47(3) = -10*4^42-3^45 OK")

    # Y7b D^47 constant
    F47 = F46 * 47
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 47) == F47 * A47(v), v
        assert dNum(9, v, 47) == dNum(4, v, 47)
    print("Y7b D^47 NumL46 = 47! * A47(v) CONFIRMED, 47! =", F47)

    # Y3/Y2 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, preds in ((2, (108,)), (3, (285,))):
        cs = coeffs_at(v)
        t = 4
        assert Num_from_cs(cs, 4) == 0, (v, Num_from_cs(cs, 4))
        while Num_from_cs(cs, t) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if Num_from_cs(cs, s) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        ok = e in preds
        print("Y%d e(%d) = %d (predicted %s) %s" %
              (3 if v == 2 else 2, v, e, str(preds),
               "CONFIRMED" if ok else "**MISMATCH**"))

    # Y4 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 38), (3, 43)):
        ks = [dNum(4, v, k) for k in range(48)]
        m = max(k for k in range(48) if ks[k] > 0)
        for k in range(m + 1, 48):
            assert ks[k] < 0, (v, k)
        laws = {"old": 46 - 5 - (46 - 22) // 8,
                "L3-PRIME": 46 - 5 - (46 - 21) // 8,
                "a-7": 46 - 7}
        verdict = ("BOTH L3 LAWS AGREE at %d — the a-7 straight line (%d) %s"
                   % (laws["old"], laws["a-7"],
                      "LOSES (first divergence from the winning law)"
                      if m == laws["old"] else "WINS"))
        print("Y4 m(%d) = %d (predicted %d) %s | laws: %s" %
              (v, m, pred, "CONFIRMED" if m == pred else "**MISMATCH**",
               str(laws)))
        if v == 2:
            print("    old-law vs a-7-line divergence verdict:", verdict)

    # Y1 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..13
    for v in range(2, 14):
        front = [k for k in range(48) if dNum(4, v, k) == 0]
        print("zero front v=%d: %s" % (v, front))
    print("Y1 triple-front-event-year candidate (v=2 12-level k_lo=12 + "
          "v=4 6-point deepening + v=8 two-point advance): check the "
          "lines above")
    # front-depth closed form check: depth(v,46) = max(0, 1+floor((41-4v)/(v+1)))
    for v in range(2, 14):
        depth_cf = max(0, 1 + (41 - 4 * v) // (v + 1))
        front = [k for k in range(48) if dNum(4, v, k) == 0]
        print("    depth(v=%d): constructor %d vs closed form %d %s" %
              (v, len(front), depth_cf,
               "OK" if len(front) == depth_cf else "**MISMATCH**"))

    # Y8 equality sets for d_0..d_5 over v >= 4
    for k in range(6):
        eq = [v for v in range(4, 22) if dNum(4, v, k) == 0]
        print("d_%d equality set (v=4..21): %s" % (k, eq))

    # Y5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 44
    pts = [(t, v) for t in range(4, 45) for v in range(2, 45)
           if t * v <= 44 and v >= 2]
    new44 = [(t, v) for (t, v) in pts if t * v == 44]
    print("Y5 degenerate region tv <= 44: %d points (predicted 55 = 52 + 3)"
          % len(pts))
    print("   tv = 44 new points:", new44,
          "(predict [(4,11),(11,4),(22,2)] — THREE points; (2,22) has "
          "t=2 < 4 and is OUTSIDE the t >= 4 convention, K8334 "
          "DEGEN-GROWTH with the t >= 4 bound)")
    print("   below-engine note: all tracked points have t <= %d < e(2)"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(10,v)
    for v in range(4, 14):
        print("NumL46(4..10, %d):" % v, [NumL46(t, v) for t in range(4, 11)])

    print("ALL PREDICT RUNS DONE")


if __name__ == "__main__":
    main()
