"""predict_L45.py — advance computation for L(45)=(45,1), d=2 side.

NO claim exists yet for L(45). This script builds NumL45 via the
independent constructor build_NumL_a(45) (K8303 G6 lineage) and CONFIRMS
or CORRECTS the predictions recorded in the K8375 item (0245z fast lane,
"next a=45" section) and the 0112z m(2) adjudication (cc747fb8), so the
next hourly lane run gets exact targets:

  Y1  a=45 is a DOUBLE FRONT-EVENT YEAR candidate (E of cycle 3 of the
      event/stable alternation): v=3 ADVANCES to the 8-level front
      {0..7} (k_lo = 8 FIRST FIRING — the every-4 line 29, 33, 37, 41,
      45) and v=10 SOWS its seed (seed(10) = 45 = 4*10+5, SEED-T; the
      d_0 equality set would extend {4..9} -> {4..10}, seven values).
      All other fronts kept: v=2 {0..10} (k_lo=11, 3rd year; next
      every-3 advance a=46 = k_lo=12 dead-branch firing), v=4 {0..4}
      (5-point, 5th year; next every-5 advance a=46), v=5 {0,1,2,3},
      v=6 {0,1,2}, v=7 {0,1}, v=8/v=9 {0}; v=11 stays positive-side
      untracked (seed(11) = 49)
  Y2  e(3) = 279 (pair-law 260 + 32*floor(2/5) + r(45 mod 5) = 260 + 0 +
      19, r(0) = 19; would be the 5th consecutive out-of-sample hit)
  Y3  e(2) = 105 (+2 — the +3/+2 alternation from a=40 would hold SIX
      consecutive terms: 40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2;
      observation law UNPROVEN, so a mismatch here is informative)
  Y4  m(2): THE BRANCH YEAR (45 = 5 mod 8). Old L3 stall law
      45-5-floor((45-22)/8) = 38, K8338 L3-PRIME
      45-5-floor((45-21)/8) = 37, a-7 straight line = 38. The 0112z
      adjudication (cc747fb8) predicts the OLD law wins and L3-PRIME
      takes its FIRST COUNTEREXAMPLE m(2)(45) = 38 != 37. The
      constructor decides. m(3) = 42 = a-3 (8th year on the a-3 line,
      offset block [38,55] -> -1)
  Y5  degenerate region tv <= 43: ZERO GROWTH predicted (a-2 = 43 is
      PRIME; K8334 DEGEN-GROWTH prime-year law; 52 points kept — no
      (t,v) with tv = 43 exists since 43 is prime and v >= 2)
  Y6  v_A(45) = 4 (A46(3) < 0 < A46(4), 32nd VSTAR-A consecutive; lead
      side UNIVERSALLY PROVED for all a >= 18 by the 0115z lane
      VSTAR-A-LEAD-COMPLETE, ad7f4f1b/4fe15413), A46(v) =
      2 v^3 (v+1)^41 - (v+1)^44 - v^44, v^44 coeff 0, v^43 coeff 38
      (= a-7)
  Y7  t^1 coefficient = +45! (alternating rule: L(44) -44! -> L(45)
      +45!), D^46 NumL45 = 46! * A46(v)
  Y8  equality sets: d_0 {4..10} (SEVEN values if v=10 sows), d_1
      {4,5,6,7}, d_2 {4,5,6}, d_3 {4,5}, d_4 {4} (v=7 joins d_2 only at
      its a=49 advance, v=6 joins d_3 at its a=50 advance)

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
    (Same constructor as K8303 G6 / K8305-K8357 G2.)"""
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


A = 45
NUML45_TPOLY = build_NumL_a(A)
DEG = len(NUML45_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL45(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML45_TPOLY[k], v)
    return r


def coeffs_at(v):
    """Pre-evaluate the v-polynomials once (fast deep-tail scans)."""
    return [pval(NUML45_TPOLY[k], v) for k in range(DEG + 1)]


def Num_from_cs(cs, t):
    r = 0
    for c in reversed(cs):
        r = r * t + c
    return r


def A46(v):
    return 2 * v**3 * (v + 1)**41 - (v + 1)**44 - v**44


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL45(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 46)")
    assert DEG == 46

    # Y7 t^1 coefficient: +45! (alternating rule)
    F44 = 1
    for i in range(1, 45):
        F44 *= i
    F45 = F44 * 45
    t1cs = NUML45_TPOLY[1]
    ok_t1 = t1cs == [F45, 0]
    print("Y7 t^1 coefficient: %s (+45! expected, alternating rule "
          "L(44) -44! -> L(45) +45!)" % ("CONFIRMED" if ok_t1 else
          "**MISMATCH** " + str(t1cs[:2])))

    # Y6 lead structure: A46(v) = 2 v^3 (v+1)^41 - (v+1)^44 - v^44
    lead_cs = NUML45_TPOLY[46]
    a46_poly = [0] * 45
    for j in range(42):
        a46_poly[j + 3] += 2 * comb(41, j)
    for j in range(45):
        a46_poly[j] -= comb(44, j)
    a46_poly[44] -= 1
    ok_lead = lead_cs == a46_poly
    print("Y6b lead == 2v^3(v+1)^41-(v+1)^44-v^44:",
          "CONFIRMED" if ok_lead else "**MISMATCH**")
    print("    v^44 coeff =", a46_poly[44], "(expect 0), v^43 coeff =",
          a46_poly[43], "(a-7 = 38)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A46(v), v
    print("    A46(v) closed form matches lead, v = 1..14")
    print("    A46(2) =", A46(2))
    print("    A46(3) =", A46(3))
    print("    A46(4) =", A46(4))
    ok_va = A46(3) < 0 < A46(4)
    print("Y6 v_A(45):", "4 CONFIRMED (A46(3) < 0 < A46(4)) — 32nd VSTAR-A"
          " (lead side universally proved, 0115z VSTAR-A-LEAD-COMPLETE)"
          if ok_va else "**v_A(45) != 4**")
    assert A46(2) == -11 * 3**41 - 2**44, A46(2)
    assert A46(3) == -10 * 4**41 - 3**44, A46(3)
    print("    closed values A46(2) = -11*3^41-2^44, A46(3) = -10*4^41-3^44 OK")

    # Y7b D^46 constant
    F46 = F45 * 46
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 46) == F46 * A46(v), v
        assert dNum(9, v, 46) == dNum(4, v, 46)
    print("Y7b D^46 NumL45 = 46! * A46(v) CONFIRMED, 46! =", F46)

    # Y3/Y2 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, preds in ((2, (105,)), (3, (279,))):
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
    for v, pred in ((2, 38), (3, 42)):
        ks = [dNum(4, v, k) for k in range(47)]
        m = max(k for k in range(47) if ks[k] > 0)
        for k in range(m + 1, 47):
            assert ks[k] < 0, (v, k)
        laws = {"old": 45 - 5 - (45 - 22) // 8, "L3-PRIME": 45 - 5 - (45 - 21) // 8,
                "a-7": 45 - 7}
        verdict = ("OLD LAW WINS, L3-PRIME takes its FIRST COUNTEREXAMPLE"
                   if m == laws["old"] else
                   ("L3-PRIME SURVIVES the branch year" if m == laws["L3-PRIME"]
                    else "**NEITHER LAW**"))
        print("Y4 m(%d) = %d (predicted %d) %s | laws: %s" %
              (v, m, pred, "CONFIRMED" if m == pred else "**MISMATCH**",
               str(laws)))
        if v == 2:
            print("    0112z adjudication (cc747fb8) verdict:", verdict)

    # Y1 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..12
    for v in range(2, 13):
        front = [k for k in range(47) if dNum(4, v, k) == 0]
        print("zero front v=%d: %s" % (v, front))
    print("Y1 double-front-event-year candidate (v=3 8-level advance + "
          "v=10 sowing): check the lines above")

    # Y8 equality sets for d_0..d_4 over v >= 4
    for k in range(5):
        eq = [v for v in range(4, 21) if dNum(4, v, k) == 0]
        print("d_%d equality set (v=4..20): %s" % (k, eq))

    # Y5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 43
    pts = [(t, v) for t in range(4, 44) for v in range(2, 44)
           if t * v <= 43 and v >= 2]
    new43 = [(t, v) for (t, v) in pts if t * v == 43]
    print("Y5 degenerate region tv <= 43: %d points (predicted 52 KEPT — "
          "a-2 = 43 PRIME, zero growth)" % len(pts))
    print("   tv = 43 new points:", new43,
          "(predict [] — 43 prime, K8334 DEGEN-GROWTH prime-year law)")
    print("   below-engine note: all tracked points have t <= %d < e(2)"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 13):
        print("NumL45(4..9, %d):" % v, [NumL45(t, v) for t in range(4, 10)])

    print("ALL PREDICT RUNS DONE")


if __name__ == "__main__":
    main()
