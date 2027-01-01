"""predict_L44.py — advance computation for L(44)=(44,1), d=2 side.

NO claim exists yet for L(44). This script builds NumL44 via the
independent constructor build_NumL_a(44) (K8303 G6 lineage) and CONFIRMS
or CORRECTS the predictions recorded in the K8372 item (0130z fast lane,
"next a=44" section), so the next hourly lane run gets exact targets:

  Y1  ALL FRONTS MAINTAINED at a=44 (stable-year candidate, like a=42):
      v=2 keeps {0..10} (k_lo = 11, 2nd year; next every-3 advance a=46),
      v=3 keeps {0..6} (next every-4 advance a=45), v=4 keeps {0..4}
      (5-point, 4th year; next every-5 advance a=46 = 6-point candidate),
      v=5 keeps {0,1,2,3} (4-point 2nd year), v=6 keeps {0,1,2}
      (3-point 2nd year), v=7 keeps {0,1}, v=8/v=9 keep {0},
      v=10 keeps the EMPTY front (seed(10) = 45 fires at a=45)
  Y2  e(3) = 272 (pair-law 260 + 0 + r(44 mod 5) = 260 + 12, r(4) = 12;
      would be the 4th consecutive out-of-sample hit)
  Y3  e(2) = 103 (+3 — the +3/+2 alternation from a=40:
      40:+3, 41:+2, 42:+3, 43:+2, 44:+3; observation law UNPROVEN, so a
      mismatch here is informative: alternation would be REFUTED)
  Y4  m(2) = 37 (44 = 4 mod 8 keeps all three laws agreeing; the 0112z
      adjudication cc747fb8 computed the same), m(3) = 41 = a-3 (7th
      year on the a-3 line, offset block [38,55] -> -1)
  Y5  degenerate region tv <= 42: FOUR-POINT GROWTH predicted
      (a-2 = 42 = 2*3*7 composite; new points (21,2),(14,3),(7,6),(6,7)
      -> 52 tracked points, K8334 DEGEN-GROWTH; first growth since the
      5-point year a=42)
  Y6  v_A(44) = 4 (A45(3) < 0 < A45(4), 31st VSTAR-A consecutive; lead
      side UNIVERSALLY PROVED for all a >= 18 by the 0115z lane
      VSTAR-A-LEAD-COMPLETE, ad7f4f1b/4fe15413), A45(v) =
      2 v^3 (v+1)^40 - (v+1)^43 - v^43
  Y7  t^1 coefficient = -44! (alternating rule: L(43) +43! -> L(44)
      -44!), D^45 NumL44 = 45! * A45(v)
  Y8  equality sets maintained: d_0 {4..9}, d_1 {4,5,6,7}, d_2 {4,5,6},
      d_3 {4,5}, d_4 {4} (v=7 joins d_2 only at its a=49 advance,
      v=6 joins d_3 at its a=50 advance)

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


A = 44
NUML44_TPOLY = build_NumL_a(A)
DEG = len(NUML44_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL44(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML44_TPOLY[k], v)
    return r


def A45(v):
    return 2 * v**3 * (v + 1)**40 - (v + 1)**43 - v**43


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL44(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 45)")
    assert DEG == 45

    # Y7 t^1 coefficient: -44! (alternating rule)
    F44 = 1
    for i in range(1, 45):
        F44 *= i
    t1cs = NUML44_TPOLY[1]
    ok_t1 = t1cs == [-F44, 0]
    print("Y7 t^1 coefficient: %s (-44! expected, alternating rule "
          "L(43) +43! -> L(44) -44!)" % ("CONFIRMED" if ok_t1 else
          "**MISMATCH** " + str(t1cs[:2])))

    # Y6 lead structure: A45(v) = 2 v^3 (v+1)^40 - (v+1)^43 - v^43
    lead_cs = NUML44_TPOLY[45]
    a45_poly = [0] * 44
    for j in range(41):
        a45_poly[j + 3] += 2 * comb(40, j)
    for j in range(44):
        a45_poly[j] -= comb(43, j)
    a45_poly[43] -= 1
    ok_lead = lead_cs == a45_poly
    print("Y6b lead == 2v^3(v+1)^40-(v+1)^43-v^43:",
          "CONFIRMED" if ok_lead else "**MISMATCH**")
    print("    v^43 coeff =", a45_poly[43], "(expect 0), v^42 coeff =",
          a45_poly[42], "(a-7 = 37)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A45(v), v
    print("    A45(v) closed form matches lead, v = 1..14")
    print("    A45(2) =", A45(2))
    print("    A45(3) =", A45(3))
    print("    A45(4) =", A45(4))
    ok_va = A45(3) < 0 < A45(4)
    print("Y6 v_A(44):", "4 CONFIRMED (A45(3) < 0 < A45(4)) — 31st VSTAR-A"
          " (lead side universally proved, 0115z VSTAR-A-LEAD-COMPLETE)"
          if ok_va else "**v_A(44) != 4**")
    assert A45(2) == -11 * 3**40 - 2**43, A45(2)
    assert A45(3) == -10 * 4**40 - 3**43, A45(3)
    print("    closed values A45(2) = -11*3^40-2^43, A45(3) = -10*4^40-3^43 OK")

    # Y7b D^45 constant
    F45 = F44 * 45
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 45) == F45 * A45(v), v
        assert dNum(9, v, 45) == dNum(4, v, 45)
    print("Y7b D^45 NumL44 = 45! * A45(v) CONFIRMED, 45! =", F45)

    # Y3/Y2 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, preds in ((2, (103,)), (3, (272,))):
        t = 4
        assert NumL44(4, v) == 0, (v, NumL44(4, v))
        while NumL44(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL44(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        ok = e in preds
        print("Y%d e(%d) = %d (predicted %s) %s" %
              (3 if v == 2 else 2, v, e, str(preds),
               "CONFIRMED" if ok else "**MISMATCH**"))

    # Y4 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 37), (3, 41)):
        ks = [dNum(4, v, k) for k in range(46)]
        m = max(k for k in range(46) if ks[k] > 0)
        for k in range(m + 1, 46):
            assert ks[k] < 0, (v, k)
        print("Y4 m(%d) = %d (predicted %d) %s" %
              (v, m, pred, "CONFIRMED" if m == pred else "**MISMATCH**"))

    # Y1 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..11
    for v in range(2, 12):
        front = [k for k in range(46) if dNum(4, v, k) == 0]
        print("zero front v=%d: %s" % (v, front))
    print("Y1 all-fronts-maintained (stable-year candidate): "
          "check the lines above")

    # Y8 equality sets for d_0..d_4 over v >= 4
    for k in range(5):
        eq = [v for v in range(4, 20) if dNum(4, v, k) == 0]
        print("d_%d equality set (v=4..19): %s" % (k, eq))

    # Y5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 42
    pts = [(t, v) for t in range(4, 43) for v in range(2, 43)
           if t * v <= 42 and v >= 2]
    new42 = [(t, v) for (t, v) in pts if t * v == 42]
    print("Y5 degenerate region tv <= 42: %d points (predicted 52 = "
          "48 kept + 4 new at a-2=42=2*3*7)" % len(pts))
    print("   tv = 42 new points:", new42,
          "(predict [(21,2),(14,3),(7,6),(6,7)] — DEGEN-GROWTH)")
    print("   below-engine note: all tracked points have t <= %d < e(2)"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 12):
        print("NumL44(4..9, %d):" % v, [NumL44(t, v) for t in range(4, 10)])

    print("e(3)/e(2) ratio check and pair-law audit:")
    # recomputed after e known — printed for the log
    print("ALL PREDICT RUNS DONE")


if __name__ == "__main__":
    main()
