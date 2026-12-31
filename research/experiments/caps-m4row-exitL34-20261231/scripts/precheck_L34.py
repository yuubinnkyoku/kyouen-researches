"""precheck_L34.py — constructor-only precheck for L(34)=(34,1), d=2 side.

Builds NumL34 via the independent constructor build_NumL_a(34) (K8303 G6
lineage) and evaluates the K8335 handoff predictions BEFORE adapting the
phase verifier:

  P1  e(2) = 78 (+2 GLITCH year — 34 is the FOURTH point of the K8325 L5
      even chain 28..38), e(3) = 208 (+6, L6 alternation continues)
  P2  m(2) = 28 (L3 stall law a-5-floor((a-22)/8) = 28), m(3) = 32 = a-2
  P3  v=2 ADVANCES to the 8-LEVEL FRONT {0..7} (FIRST 8-level instance;
      the every-3 advance rule fires at a=34: 16, 19, 22, 25, 28, 31,
      34); v=3 KEEPS the 5-level front {0,1,2,3,4} (next a=37)
  P4  v=4 KEEPS the three-point t-deepened seed {0,1,2} (next a=36);
      v=5 KEEPS {0,1} (next a=37); v=6 KEEPS {0} (next a=36);
      v=7 KEEPS {0} (next a=37); d_0 equality set KEEPS {4,5,6,7}
      (SEED-T {2..floor((a-5)/4)} = {2..7}), d_0 positivity from v = 8
  P5  degenerate region tv <= 32 grows by THREE points (16,2),(8,4),
      (4,8) (a-2 = 32 = 2^5) => 32 tracked points (29 at a=33)
  P6  VSTAR-A 21st consecutive hit: A35(3) < 0 < A35(4), v*(34) = 4
  P7  lead structure: A35 = 27 v^32 + ..., v^33 coeff 0; A35(2) closed form
  P8  D^35 NumL34 = 35! * A35(v)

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
    (Same constructor as K8303 G6 / K8305-K8335 G2.)"""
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


A = 34
NUML34_TPOLY = build_NumL_a(A)
DEG = len(NUML34_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL34(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML34_TPOLY[k], v)
    return r


def A35(v):
    return 2 * v**3 * (v + 1)**30 - (v + 1)**33 - v**33


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL34(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 35)")
    assert DEG == 35

    # P7 lead structure
    lead_cs = NUML34_TPOLY[35]
    # A35 as v-poly
    a35_poly = [0] * 34
    # 2 v^3 (v+1)^30
    for j in range(31):
        a35_poly[j + 3] += 2 * comb(30, j)
    # -(v+1)^33
    for j in range(34):
        a35_poly[j] -= comb(33, j)
    # -v^33
    a35_poly[33] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (34 elements, v^0..v^33 with v^33 coeff 0)
    assert lead_cs == a35_poly, (lead_cs, a35_poly)
    assert a35_poly[33] == 0 and a35_poly[32] == 27, a35_poly[32:34]
    print("P7 PASS: A35 lead v^33 coeff 0, v^32 coeff 27 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A35(v), v
    print("P7b PASS: A35(v) closed form 2v^3(v+1)^30-(v+1)^33-v^33, 14 values")

    # P6 VSTAR-A
    assert A35(3) < 0 < A35(4), (A35(3), A35(4))
    print("P6 PASS: A35(3) =", A35(3), "< 0 < A35(4) =", A35(4),
          "-> v*(34) = 4, VSTAR-A 21st consecutive hit")
    assert A35(2) == -11 * 3**30 - 2**33
    assert A35(3) == -10 * 4**30 - 3**33
    print("P6b PASS: closed values A35(2), A35(3)")

    # P8 D^35 constant
    F35 = 1
    for i in range(1, 36):
        F35 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 35) == F35 * A35(v), v
        assert dNum(9, v, 35) == dNum(4, v, 35)
    print("P8 PASS: D^35 NumL34 = 35! * A35(v), 35! =", F35)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 78), (3, 208)):
        # find crossing
        t = 4
        assert NumL34(4, v) == 0, (v, NumL34(4, v))
        while NumL34(t, v) >= 0:
            t += 1
        e = t - 1
        # verify single crossing up to a dominance bound
        nb = 400000
        states = [1 if NumL34(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 28), (3, 32)):
        ks = [dNum(4, v, k) for k in range(36)]
        m = max(k for k in range(36) if ks[k] > 0)
        for k in range(m + 1, 36):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..8
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7], 3: [0, 1, 2, 3, 4],
                 4: [0, 1, 2], 5: [0, 1], 6: [0], 7: [0], 8: []}
    for v in range(2, 9):
        front = [k for k in range(36) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 32
    pts = [(t, v) for t in range(4, 33) for v in range(2, 33)
           if t * v <= 32 and v >= 2]
    print("P5 degenerate region tv <= 32: %d points (predicted 32)" % len(pts))
    new32 = [(t, v) for (t, v) in pts if t * v == 32]
    print("   tv = 32 new points:", new32,
          "(predicted [(16, 2), (8, 4), (4, 8)] — a-2 = 32 = 2^5)")

    # ASC start structure for v >= 4: Num(4,v)..Num(7,v)
    for v in range(4, 10):
        print("NumL34(4..7, %d):" % v, [NumL34(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 208/78 = %.4f (prev 202/76 = %.4f)" %
          (208 / 78, 202 / 76))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
