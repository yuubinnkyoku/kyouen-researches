"""precheck_L33.py — constructor-only precheck for L(33)=(33,1), d=2 side.

Builds NumL33 via the independent constructor build_NumL_a(33) (K8303 G6
lineage) and evaluates the K8330 handoff predictions BEFORE adapting the
phase verifier:

  P1  e(2) = 76 (+3, non-glitch year, 33 outside the even chain 28..38),
      e(3) = 202 (+7, L6 alternation continues after the a=32 +6)
  P2  m(2) = 27 (L3 stall law a-5-floor((a-22)/8) = 27), m(3) = 31 = a-2
  P3  v=2 KEEPS the 7-level front {0..6} (next advance a=34);
      v=3 ADVANCES to the 5-level front {0,1,2,3,4} (every-4 rule fires
      at a=33; FRONT law M=8)
  P4  v=4 KEEPS the three-point t-deepened seed {0,1,2} (next a=36);
      v=5 KEEPS {0,1} (next a=37); v=6 KEEPS {0} (next a=36);
      v=7 SEEDS {0} for the first time (seed(7) = 33, FRONT law M=4)
  P5  degenerate region tv <= 31 grows by ZERO points (a-2 = 31 prime)
      => 29 tracked points (unchanged from a=32)
  P6  VSTAR-A 20th consecutive hit: A34(3) < 0 < A34(4), v*(33) = 4
  P7  lead structure: A34 = 26 v^31 + ..., v^32 coeff 0; A34(2) closed form
  P8  D^34 NumL33 = 34! * A34(v)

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
    (Same constructor as K8303 G6 / K8305-K8330 G2.)"""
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


A = 33
NUML33_TPOLY = build_NumL_a(A)
DEG = len(NUML33_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL33(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML33_TPOLY[k], v)
    return r


def A34(v):
    return 2 * v**3 * (v + 1)**29 - (v + 1)**32 - v**32


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL33(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 34)")
    assert DEG == 34

    # cross-check 1: build_NumL_a(32) == published NUML32_TPOLY (K8330 kit)
    # is done in the L(32) kit; here we only self-check the a=33 lead
    # structure.

    # P7 lead structure
    lead_cs = NUML33_TPOLY[34]
    # A34 as v-poly
    a34_poly = [0] * 33
    # 2 v^3 (v+1)^29
    for j in range(30):
        a34_poly[j + 3] += 2 * comb(29, j)
    # -(v+1)^32
    for j in range(33):
        a34_poly[j] -= comb(32, j)
    # -v^32
    a34_poly[32] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (33 elements, v^0..v^32 with v^32 coeff 0)
    assert lead_cs == a34_poly, (lead_cs, a34_poly)
    assert a34_poly[32] == 0 and a34_poly[31] == 26, a34_poly[31:33]
    print("P7 PASS: A34 lead v^32 coeff 0, v^31 coeff 26 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A34(v), v
    print("P7b PASS: A34(v) closed form 2v^3(v+1)^29-(v+1)^32-v^32, 14 values")

    # P6 VSTAR-A
    assert A34(3) < 0 < A34(4), (A34(3), A34(4))
    print("P6 PASS: A34(3) =", A34(3), "< 0 < A34(4) =", A34(4),
          "-> v*(33) = 4, VSTAR-A 20th consecutive hit")
    assert A34(2) == -11 * 3**29 - 2**32
    assert A34(3) == -10 * 4**29 - 3**32
    print("P6b PASS: closed values A34(2), A34(3)")

    # P8 D^34 constant
    F34 = 1
    for i in range(1, 35):
        F34 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 34) == F34 * A34(v), v
        assert dNum(9, v, 34) == dNum(4, v, 34)
    print("P8 PASS: D^34 NumL33 = 34! * A34(v), 34! =", F34)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 76), (3, 202)):
        # find crossing
        t = 4
        assert NumL33(4, v) == 0, (v, NumL33(4, v))
        while NumL33(t, v) >= 0:
            t += 1
        e = t - 1
        # verify single crossing up to a dominance bound
        nb = 400000
        states = [1 if NumL33(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 27), (3, 31)):
        ks = [dNum(4, v, k) for k in range(35)]
        m = max(k for k in range(35) if ks[k] > 0)
        for k in range(m + 1, 35):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..8
    predicted = {2: [0, 1, 2, 3, 4, 5, 6], 3: [0, 1, 2, 3, 4],
                 4: [0, 1, 2], 5: [0, 1], 6: [0], 7: [0], 8: []}
    for v in range(2, 9):
        front = [k for k in range(35) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 31
    pts = [(t, v) for t in range(4, 32) for v in range(2, 32)
           if t * v <= 31 and v >= 2]
    print("P5 degenerate region tv <= 31: %d points (predicted 29)" % len(pts))
    new31 = [(t, v) for (t, v) in pts if t * v == 31]
    print("   tv = 31 new points:", new31, "(predicted [] — a-2 = 31 prime)")

    # ASC start structure for v >= 4: Num(4,v), Num(5,v), Num(6,v), Num(7,v)
    for v in range(4, 10):
        print("NumL33(4..7, %d):" % v, [NumL33(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 202/76 = %.4f (prev 195/73 = %.4f)" %
          (202 / 76, 195 / 73))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
