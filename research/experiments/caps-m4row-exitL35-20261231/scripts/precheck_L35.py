"""precheck_L35.py — constructor-only precheck for L(35)=(35,1), d=2 side.

Builds NumL35 via the independent constructor build_NumL_a(35) (K8303 G6
lineage) and evaluates the K8336 handoff predictions BEFORE adapting the
phase verifier:

  P1  e(2) = 81 (+3 non-glitch year — back to the usual +3 increment
      after the a=34 glitch +2), e(3) = 215 (+7, L6 alternation
      continues: a=34 was +6)
  P2  m(2) = 29 (L3 stall law a-5-floor((a-22)/8) = 29), m(3) = 33 = a-2
  P3  v=2 KEEPS the 8-LEVEL FRONT {0..7} (2nd instance; next advance
      a=37 by the every-3 rule); v=3 KEEPS the 5-level front
      {0,1,2,3,4} (3rd instance; next a=37)
  P4  v=4 KEEPS the three-point t-deepened seed {0,1,2} (5th instance;
      next a=36); v=5 KEEPS {0,1} (5th; next a=37); v=6 KEEPS {0}
      (7th; next a=36); v=7 KEEPS {0} (3rd; next a=41 — the K8336
      README's "next a=37" was WRONG, corrected by direct constructor
      sweep a=36..41; v=7 keeps {0} at a=37 and v=8 seeds {0} at
      a=37); d_0 equality
      set KEEPS {4,5,6,7} (3rd year; SEED-T {2..floor((a-5)/4)} =
      {2..7}), d_0 positivity from v = 8
  P5  degenerate region tv <= 33 grows by ONE point (11,3)
      (a-2 = 33 = 3*11) => 33 tracked points (32 at a=34)
  P6  VSTAR-A 22nd consecutive hit: A36(3) < 0 < A36(4), v*(35) = 4
  P7  lead structure: A36 = 28 v^33 + ..., v^34 coeff 0; A36(2) closed
      form
  P8  D^36 NumL35 = 36! * A36(v)

FRONT-STABILITY YEAR: no structural changes to G3/G4 expected (all
fronts kept, d_0 equality {4,5,6,7} kept, positivity grid from v=8).

Standard library only. Exact integer arithmetic.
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
    (Same constructor as K8303 G6 / K8305-K8336 G2.)"""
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


A = 35
NUML35_TPOLY = build_NumL_a(A)
DEG = len(NUML35_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL35(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML35_TPOLY[k], v)
    return r


def A36(v):
    return 2 * v**3 * (v + 1)**31 - (v + 1)**34 - v**34


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL35(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 36)")
    assert DEG == 36

    # P7 lead structure
    lead_cs = NUML35_TPOLY[36]
    # A36 as v-poly
    a36_poly = [0] * 35
    # 2 v^3 (v+1)^31
    for j in range(32):
        a36_poly[j + 3] += 2 * comb(31, j)
    # -(v+1)^34
    for j in range(35):
        a36_poly[j] -= comb(34, j)
    # -v^34
    a36_poly[34] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (35 elements, v^0..v^34 with v^34 coeff 0)
    assert lead_cs == a36_poly, (lead_cs, a36_poly)
    assert a36_poly[34] == 0 and a36_poly[33] == 28, a36_poly[33:35]
    print("P7 PASS: A36 lead v^34 coeff 0, v^33 coeff 28 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A36(v), v
    print("P7b PASS: A36(v) closed form 2v^3(v+1)^31-(v+1)^34-v^34, 14 values")

    # P6 VSTAR-A
    assert A36(3) < 0 < A36(4), (A36(3), A36(4))
    print("P6 PASS: A36(3) =", A36(3), "< 0 < A36(4) =", A36(4),
          "-> v*(35) = 4, VSTAR-A 22nd consecutive hit")
    assert A36(2) == -11 * 3**31 - 2**34
    assert A36(3) == -10 * 4**31 - 3**34
    print("P6b PASS: closed values A36(2), A36(3)")

    # P8 D^36 constant
    F36 = 1
    for i in range(1, 37):
        F36 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 36) == F36 * A36(v), v
        assert dNum(9, v, 36) == dNum(4, v, 36)
    print("P8 PASS: D^36 NumL35 = 36! * A36(v), 36! =", F36)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 81), (3, 215)):
        # find crossing
        t = 4
        assert NumL35(4, v) == 0, (v, NumL35(4, v))
        while NumL35(t, v) >= 0:
            t += 1
        e = t - 1
        # verify single crossing up to a dominance bound
        nb = 400000
        states = [1 if NumL35(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 29), (3, 33)):
        ks = [dNum(4, v, k) for k in range(37)]
        m = max(k for k in range(37) if ks[k] > 0)
        for k in range(m + 1, 37):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..8
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7], 3: [0, 1, 2, 3, 4],
                 4: [0, 1, 2], 5: [0, 1], 6: [0], 7: [0], 8: []}
    for v in range(2, 9):
        front = [k for k in range(37) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 33
    pts = [(t, v) for t in range(4, 34) for v in range(2, 34)
           if t * v <= 33 and v >= 2]
    print("P5 degenerate region tv <= 33: %d points (predicted 33)" % len(pts))
    new33 = [(t, v) for (t, v) in pts if t * v == 33]
    print("   tv = 33 new points:", new33,
          "(predicted [(11, 3)] — a-2 = 33 = 3*11)")

    # ASC start structure for v >= 4: Num(4,v)..Num(7,v)
    for v in range(4, 10):
        print("NumL35(4..7, %d):" % v, [NumL35(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 215/81 = %.4f (prev 208/78 = %.4f)" %
          (215 / 81, 208 / 78))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
