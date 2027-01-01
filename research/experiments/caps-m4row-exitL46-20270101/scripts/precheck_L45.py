"""precheck_L45.py — constructor-only precheck for L(45)=(45,1), d=2 side.

Builds NumL45 via the independent constructor build_NumL_a(45) (K8303 G6
lineage) and checks the 0245z advance-computation predictions (83df7ebd,
research/experiments/caps-m4row-exitL45-predict-20270101/predict_L45.py)
and the 0225z claim (552db92c) BEFORE adapting the verifier. Claim-first:
every target below is an assertion that can output **REFUTED**. The 0245z
predictions came from predict_L45.py, a SAME-CONSTRUCTOR advance run —
this precheck is a fresh claim-first re-implementation written from the
published precheck_L44.py pattern (caps-m4row-exitL44-20270101 kit), NOT
an independent verification in the strict sense (same constructor); the
deeper corroboration is the 6-gate verify_exitL45_phase.py produced
afterwards by adapt_exitL45.py.

  P1  e(2) = 105 (+2 — from a=40 the increments alternate +3/+2
      (40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2), SIX consecutive terms;
      observation law, unproven. Deterministic series a=38..45:
      90, 93, 95, 98, 100, 103, 105)
      e(3) = 279 (+7 — the K8348/K8352 closed form
      e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
      r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(0) = 19 — the FIFTH
      consecutive out-of-sample hit (a=41: 253, a=42: 260, a=43: 266,
      a=44: 272, a=45: 279). Ratio 279/105 = 2.6571 turns up from 2.6408)
  P2  m(2) = 38 (45 = 5 mod 8: THE BRANCH YEAR — old L3 stall law
      a-5-floor((a-22)/8) = 45-5-2 = 38 WINS, K8338 L3-PRIME
      a-5-floor((a-21)/8) = 37 takes its FIRST COUNTEREXAMPLE, a-7
      straight line = 38 — matching the 0112z adjudication (cc747fb8);
      K8338 status is NOT changed here)
      m(3) = 42 = a-3 (EIGHTH year on the a-3 line, the 2010z K8352
      offset-block model [38,55] -> -1)
  P3/P4  DOUBLE FRONT-EVENT YEAR (the second observed double after
      a=36/37-era multiples; observation law, unproven): v=3 ADVANCES to
      the 8-LEVEL front {0..7} (k_lo=8 FIRST FIRING — the every-4 line
      29, 33, 37, 41, 45) and v=10 SOWS its seed {0} (seed(10) = 45 =
      4*10+5, SEED-T; FIRST v=10 instance year); all other fronts KEPT:
      v=2 {0..10} (k_lo=11, 3rd year; next every-3 advance a=46 = k_lo=12
      dead-branch firing year); v=4 {0,1,2,3,4} (5th year of the FIRST
      5-point seed); v=5 {0,1,2,3} (3rd year); v=6 {0,1,2} (3rd year);
      v=7 {0,1} (5th year); v=8 {0} (9th year; next advance a=46); v=9
      {0} (5th year); v=11 on the POSITIVE side, d_0(4,11) > 0,
      seed(11) = 49 = 4*11+5, untracked.
      Equality sets: d_0 EXTENDS to the SEVEN-VALUE {4..10}; d_1
      {4,5,6,7}, d_2 {4,5,6}, d_3 {4,5}, d_4 {4} all KEPT
  P5  degenerate region tv <= 43: 52 tracked points, ZERO growth — the
      a-2 = 43 PRIME year exactly as the K8334 DEGEN-GROWTH law predicts
      (growth only on composite a-2; no (t,v) with tv = 43 exists since
      43 is prime and v >= 2; 3rd prime year after a=39, a=41... i.e.
      the 3rd zero-growth year of the series)
  P6  VSTAR-A 32nd consecutive hit: A46(3) < 0 < A46(4), v*(45) = 4
      (the lead side is universally proved by VSTAR-A-LEAD-COMPLETE,
      ad7f4f1b; the b-side run extends to 32)
  P7  lead structure: A46 = 38 v^43 + ..., v^44 coeff 0; A46(v) =
      2v^3(v+1)^41 - (v+1)^44 - v^44
  P8  D^46 NumL45 = 46! * A46(v); t^1 coefficient = +45! (alternating
      rule: L(43) +43!, L(44) -44!, L(45) +45!)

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

    # t^1 coefficient: alternating rule L(38) -38!, L(39) +39!, L(40) -40!,
    # L(41) +41!, L(42) -42!, L(43) +43!, L(44) -44!, L(45) +45! (check
    # BEFORE any table embedding: the factorial may collide with a normal
    # coefficient — the L(37)/L(33)/L(34) trap; sign EXTRACTED from the
    # constructor, never predicted)
    F45 = 1
    for i in range(1, 46):
        F45 *= i
    assert NUML45_TPOLY[1] == [F45, 0], (NUML45_TPOLY[1][:2], F45)
    print("t^1 coefficient PASS: +45! (alternating rule), 45! =", F45)

    # P7 lead structure
    lead_cs = NUML45_TPOLY[46]
    a46_poly = [0] * 45
    # 2 v^3 (v+1)^41
    for j in range(42):
        a46_poly[j + 3] += 2 * comb(41, j)
    # -(v+1)^44
    for j in range(45):
        a46_poly[j] -= comb(44, j)
    # -v^44
    a46_poly[44] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (45 elements, v^0..v^44 with v^44 coeff 0)
    assert lead_cs == a46_poly, (lead_cs, a46_poly)
    assert a46_poly[44] == 0 and a46_poly[43] == 38, a46_poly[42:45]
    print("P7 PASS: A46 lead v^44 coeff 0, v^43 coeff 38 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A46(v), v
    print("P7b PASS: A46(v) closed form 2v^3(v+1)^41-(v+1)^44-v^44, 14 values")

    # P6 VSTAR-A
    assert A46(3) < 0 < A46(4), (A46(3), A46(4))
    print("P6 PASS: A46(3) = ", A46(3), "< 0 < A46(4) = ", A46(4),
          "-> v*(45) = 4, VSTAR-A 32nd consecutive hit")
    assert A46(2) == -11 * 3**41 - 2**44
    assert A46(3) == -10 * 4**41 - 3**44
    print("P6b PASS: closed values A46(2), A46(3)")

    # P8 D^46 constant
    F46 = F45 * 46
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 46) == F46 * A46(v), v
        assert dNum(9, v, 46) == dNum(4, v, 46)
    print("P8 PASS: D^46 NumL45 = 46! * A46(v), 46! =", F46)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 105), (3, 279)):
        t = 4
        assert NumL45(4, v) == 0, (v, NumL45(4, v))
        while NumL45(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL45(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 38), (3, 42)):
        ks = [dNum(4, v, k) for k in range(47)]
        m = max(k for k in range(47) if ks[k] > 0)
        for k in range(m + 1, 47):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))
    print("P2b m(2): THE BRANCH YEAR 45 = 5 mod 8 — old L3 stall law")
    print("    45-5-floor((45-22)/8) = 38 WINS, K8338 L3-PRIME")
    print("    45-5-floor((45-21)/8) = 37 takes its FIRST COUNTEREXAMPLE")
    print("    (the 0112z adjudication cc747fb8 predicted exactly this;")
    print("    K8338 status is NOT changed by this precheck). m(3) = 42 =")
    print("    a-3: offset block [38,55] -> -1, 8th year (K8352 model).")

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..12
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                 3: [0, 1, 2, 3, 4, 5, 6, 7], 4: [0, 1, 2, 3, 4],
                 5: [0, 1, 2, 3], 6: [0, 1, 2], 7: [0, 1], 8: [0], 9: [0],
                 10: [0], 11: [], 12: []}
    for v in range(2, 13):
        front = [k for k in range(47) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))
    # v=11 positive side (seed(11) = 49, untracked)
    assert dNum(4, 11, 0) > 0, dNum(4, 11, 0)
    print("P3b PASS: v=11 on the positive side, d_0(4,11) =", dNum(4, 11, 0),
          "> 0 (seed(11) = 49 = 4*11+5)")

    # equality sets for d_0..d_4 over v >= 4 (FRONT-DEPTH structure)
    for k, pred in ((0, [4, 5, 6, 7, 8, 9, 10]), (1, [4, 5, 6, 7]),
                    (2, [4, 5, 6]), (3, [4, 5]), (4, [4])):
        eq = [v for v in range(4, 21) if dNum(4, v, k) == 0]
        ok = eq == pred
        print("d_%d equality set (v=4..20): %s (predicted %s) %s" %
              (k, eq, pred, "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 43
    pts = [(t, v) for t in range(4, 44) for v in range(2, 44)
           if t * v <= 43 and v >= 2]
    print("P5 degenerate region tv <= 43: %d points (predicted 52)" % len(pts))
    assert len(pts) == 52, len(pts)
    new43 = [(t, v) for (t, v) in pts if t * v == 43]
    assert new43 == [], new43
    print("   tv = 43 new points: [] (predicted [] — a-2 = 43 PRIME,")
    print("   K8334 DEGEN-GROWTH prime-year law, zero growth, 52 kept)")
    print("   below-engine note: all tracked points have t <= %d < e(2) = 105"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 12):
        print("NumL45(4..9, %d):" % v, [NumL45(t, v) for t in range(4, 10)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 279/105 = %.4f (prev 272/103 = %.4f, turn up)" %
          (279 / 105, 272 / 103))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
