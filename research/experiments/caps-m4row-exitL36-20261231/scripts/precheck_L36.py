"""precheck_L36.py — constructor-only precheck for L(36)=(36,1), d=2 side.

Builds NumL36 via the independent constructor build_NumL_a(36) (K8303 G6
lineage) and evaluates the K8339 handoff predictions (constructor-confirmed
values) BEFORE adapting the phase verifier:

  P1  e(2) = 83 (+2 GLITCH year — 36 is the FIFTH point of the K8325 L5
      even chain 28..38), e(3) = 221 (+6 — the K8325 L6 alternation
      HOLDS at a=36 (the +6 after a=35's +7, as predicted); the first
      break comes at a=37, K8339 new finding 2)
  P2  m(2) = 30 (both old L3 stall law a-5-floor((a-22)/8) and new
      L3-PRIME a-5-floor((a-21)/8) give 30), m(3) = 34 = a-2
  P3  v=2 KEEPS the 8-level front {0..7} (third 8-level instance; next
      advance a=37); v=3 KEEPS the 5-level front {0..4} (fourth
      instance; next a=37)
  P4  DOUBLE-ADVANCE YEAR (4-fold event): v=4 ADVANCES to the FIRST
      4-point t-deepened seed {0,1,2,3} (M = floor(35/5) = 7); v=6
      ADVANCES to {0,1} (M = floor(35/7) = 5); v=5 KEEPS {0,1} (next
      a=37); v=7 KEEPS {0} (next advance a=41, K8339 correction);
      d_0 equality set KEEPS {4,5,6,7} (SEED-T {2..floor((a-5)/4)} =
      {2..7}), d_0 positivity from v = 8
  P5  degenerate region tv <= 34 grows by ONE point (17,2) (a-2 = 34 =
      2*17) => 34 tracked points (33 at a=35)
  P6  VSTAR-A 23rd consecutive hit: A37(3) < 0 < A37(4), v*(36) = 4
  P7  lead structure: A37 = 29 v^34 + ..., v^35 coeff 0; A37(2) closed form
  P8  D^37 NumL36 = 37! * A37(v)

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
    (Same constructor as K8303 G6 / K8305-K8339 G2.)"""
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


A = 36
NUML36_TPOLY = build_NumL_a(A)
DEG = len(NUML36_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL36(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML36_TPOLY[k], v)
    return r


def A37(v):
    return 2 * v**3 * (v + 1)**32 - (v + 1)**35 - v**35


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL36(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 37)")
    assert DEG == 37

    # P7 lead structure
    lead_cs = NUML36_TPOLY[37]
    # A37 as v-poly
    a37_poly = [0] * 36
    # 2 v^3 (v+1)^32
    for j in range(33):
        a37_poly[j + 3] += 2 * comb(32, j)
    # -(v+1)^35
    for j in range(36):
        a37_poly[j] -= comb(35, j)
    # -v^35
    a37_poly[35] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (36 elements, v^0..v^35 with v^35 coeff 0)
    assert lead_cs == a37_poly, (lead_cs, a37_poly)
    assert a37_poly[35] == 0 and a37_poly[34] == 29, a37_poly[34:36]
    print("P7 PASS: A37 lead v^35 coeff 0, v^34 coeff 29 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A37(v), v
    print("P7b PASS: A37(v) closed form 2v^3(v+1)^32-(v+1)^35-v^35, 14 values")

    # P6 VSTAR-A
    assert A37(3) < 0 < A37(4), (A37(3), A37(4))
    print("P6 PASS: A37(3) =", A37(3), "< 0 < A37(4) =", A37(4),
          "-> v*(36) = 4, VSTAR-A 23rd consecutive hit")
    assert A37(2) == -11 * 3**32 - 2**35
    assert A37(3) == -10 * 4**32 - 3**35
    print("P6b PASS: closed values A37(2), A37(3)")

    # P8 D^37 constant
    F37 = 1
    for i in range(1, 38):
        F37 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 37) == F37 * A37(v), v
        assert dNum(9, v, 37) == dNum(4, v, 37)
    print("P8 PASS: D^37 NumL36 = 37! * A37(v), 37! =", F37)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 83), (3, 221)):
        # find crossing
        t = 4
        assert NumL36(4, v) == 0, (v, NumL36(4, v))
        while NumL36(t, v) >= 0:
            t += 1
        e = t - 1
        # verify single crossing up to a dominance bound
        nb = 400000
        states = [1 if NumL36(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 30), (3, 34)):
        ks = [dNum(4, v, k) for k in range(38)]
        m = max(k for k in range(38) if ks[k] > 0)
        for k in range(m + 1, 38):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..8
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7], 3: [0, 1, 2, 3, 4],
                 4: [0, 1, 2, 3], 5: [0, 1], 6: [0, 1], 7: [0], 8: []}
    for v in range(2, 9):
        front = [k for k in range(38) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 34
    pts = [(t, v) for t in range(4, 35) for v in range(2, 35)
           if t * v <= 34 and v >= 2]
    print("P5 degenerate region tv <= 34: %d points (predicted 34)" % len(pts))
    new34 = [(t, v) for (t, v) in pts if t * v == 34]
    print("   tv = 34 new points:", new34,
          "(predicted [(17, 2)] — a-2 = 34 = 2*17)")

    # ASC start structure for v >= 4: Num(4,v)..Num(7,v)
    for v in range(4, 10):
        print("NumL36(4..7, %d):" % v, [NumL36(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 221/83 = %.4f (prev 215/81 = %.4f)" %
          (221 / 83, 215 / 81))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
