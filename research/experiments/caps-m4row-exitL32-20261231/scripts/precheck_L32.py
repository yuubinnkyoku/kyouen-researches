"""precheck_L32.py — constructor-only precheck for L(32)=(32,1), d=2 side.

Builds NumL32 via the independent constructor build_NumL_a(32) (K8303 G6
lineage) and evaluates the K8329 handoff predictions BEFORE adapting the
phase verifier:

  P1  e(2) = 73 (+2 glitch year, even chain 28..38), e(3) = 195 (+6)
  P2  m(2) = 26 (L3 stall law a-5-floor((a-22)/8) = 26), m(3) = 30 = a-2
  P3  v=2 KEEPS the 7-level front {0..6} (next advance a=34);
      v=3 KEEPS {0,1,2,3} (next advance a=33)
  P4  v=4 KEEPS the three-point t-deepened seed {0,1,2} (next a=36);
      v=5 KEEPS {0,1} (next a=37); v=6 KEEPS {0} (next a=36);
      v=7 has NO seed yet (seed(7) = 33)
  P5  degenerate region tv <= 30 grows by FOUR points (15,2),(10,3),(6,5),
      (5,6) => 29 tracked points (25 at a=31)
  P6  VSTAR-A 19th consecutive hit: A33(3) < 0 < A33(4), v*(32) = 4
  P7  lead structure: A33 = 25 v^30 + ..., v^31 coeff 0; A33(2) closed form
  P8  D^33 NumL32 = 33! * A33(v)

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
    (Same constructor as K8303 G6 / K8305-K8329 G2.)"""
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


A = 32
NUML32_TPOLY = build_NumL_a(A)
DEG = len(NUML32_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL32(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML32_TPOLY[k], v)
    return r


def A33(v):
    return 2 * v**3 * (v + 1)**28 - (v + 1)**31 - v**31


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL32(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 33)")
    assert DEG == 33

    # cross-check 1: build_NumL_a(31) == published NUML31_TPOLY is done in the
    # L(31) kit; here we only self-check the a=32 lead structure.

    # P7 lead structure
    lead_cs = NUML32_TPOLY[33]
    # A33 as v-poly
    a33_poly = [0] * 32
    # 2 v^3 (v+1)^28
    for j in range(29):
        a33_poly[j + 3] += 2 * comb(28, j)
    # -(v+1)^31
    for j in range(32):
        a33_poly[j] -= comb(31, j)
    # -v^31
    a33_poly[31] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (32 elements, v^0..v^31 with v^31 coeff 0)
    assert lead_cs == a33_poly, (lead_cs, a33_poly)
    assert a33_poly[31] == 0 and a33_poly[30] == 25, a33_poly[30:32]
    print("P7 PASS: A33 lead v^31 coeff 0, v^30 coeff 25 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A33(v), v
    print("P7b PASS: A33(v) closed form 2v^3(v+1)^28-(v+1)^31-v^31, 14 values")

    # P6 VSTAR-A
    assert A33(3) < 0 < A33(4), (A33(3), A33(4))
    print("P6 PASS: A33(3) =", A33(3), "< 0 < A33(4) =", A33(4),
          "-> v*(32) = 4, VSTAR-A 19th consecutive hit")
    assert A33(2) == -11 * 3**28 - 2**31
    assert A33(3) == -10 * 4**28 - 3**31
    print("P6b PASS: closed values A33(2), A33(3)")

    # P8 D^33 constant
    F33 = 1
    for i in range(1, 34):
        F33 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 33) == F33 * A33(v), v
        assert dNum(9, v, 33) == dNum(4, v, 33)
    print("P8 PASS: D^33 NumL32 = 33! * A33(v), 33! =", F33)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 73), (3, 195)):
        # find crossing
        t = 4
        assert NumL32(4, v) == 0, (v, NumL32(4, v))
        while NumL32(t, v) >= 0:
            t += 1
        e = t - 1
        # verify single crossing up to a dominance bound
        nb = 400000
        states = [1 if NumL32(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 26), (3, 30)):
        ks = [dNum(4, v, k) for k in range(34)]
        m = max(k for k in range(34) if ks[k] > 0)
        for k in range(m + 1, 34):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..7
    for v in range(2, 8):
        front = [k for k in range(34) if dNum(4, v, k) == 0]
        print("zero front v=%d: %s" % (v, front))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 30
    pts = [(t, v) for t in range(4, 31) for v in range(2, 31)
           if t * v <= 30 and v >= 2]
    print("P5 degenerate region tv <= 30: %d points (predicted 29)" % len(pts))
    new30 = [(t, v) for (t, v) in pts if t * v == 30]
    print("   tv = 30 new points:", new30)

    # ASC start structure for v >= 4: Num(4,v), Num(5,v), Num(6,v)
    for v in range(4, 9):
        print("NumL32(4..7, %d):" % v, [NumL32(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 195/73 = %.4f (prev 189/71 = %.4f)" %
          (195 / 73, 189 / 71))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
