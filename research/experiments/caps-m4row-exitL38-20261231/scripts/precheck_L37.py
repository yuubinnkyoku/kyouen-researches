"""precheck_L37.py — constructor-only precheck for L(37)=(37,1), d=2 side.

Builds NumL37 via the independent constructor build_NumL_a(37) (K8303 G6
lineage) and evaluates the 1915z claim predictions (constructor-confirmed
values) BEFORE adapting the phase verifier:

  P1  e(2) = 86 (+3), e(3) = 227 (+6 — the FIRST BREAK of the K8325 L6
      +6/+7 alternation: two consecutive +6 years at a=36/37; the K8348
      L6-PAIR law's isolated double-+6 pair (36,37), a transition-band
      data point outside the a=43..185 periodic window)
  P2  m(2) = 31 (old L3 stall law a-5-floor((a-22)/8) = 31, holds
      a=22..84; the K8338 L3-PRIME a-5-floor((a-21)/8) gives 30 and
      DISAGREES at a=37 (a == 5 mod 8) — a=37 confirms the OLD law),
      m(3) = 35 = a-2
  P3  v=2 ADVANCES to the 9-level front {0..8} (FIRST 9-level instance;
      every-3 rule 28, 31, 34, 37); v=3 ADVANCES to the 6-level front
      {0..5} (FIRST 6-level instance; every-4 rule 29, 33, 37)
  P4  QUADRUPLE-ADVANCE YEAR (4 simultaneous front events): v=5 ADVANCES
      to the 3-point seed {0,1,2} (FIRST v=5 three-point year); v=8
      NEWLY SEEDED {0} (SEED-T 4*8+5 = 37); v=4 KEEPS {0,1,2,3} (next
      advance a=41); v=6 KEEPS {0,1}; v=7 KEEPS {0}; d_0 equality set
      EXTENDS to {4,5,6,7,8}, d_0 positivity from v = 9
  P5  degenerate region tv <= 35 grows by TWO points
      (5,7),(7,5) (a-2 = 35 = 5*7) => 36 tracked points (34 at a=36)
  P6  VSTAR-A 24th consecutive hit: A38(3) < 0 < A38(4), v*(37) = 4
  P7  lead structure: A38 = 30 v^35 + ..., v^36 coeff 0; A38(2) closed form
  P8  D^38 NumL37 = 38! * A38(v)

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
    (Same constructor as K8303 G6 / K8305-K8345 G2.)"""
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


A = 37
NUML37_TPOLY = build_NumL_a(A)
DEG = len(NUML37_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL37(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML37_TPOLY[k], v)
    return r


def A38(v):
    return 2 * v**3 * (v + 1)**33 - (v + 1)**36 - v**36


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL37(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 38)")
    assert DEG == 38

    # P7 lead structure
    lead_cs = NUML37_TPOLY[38]
    a38_poly = [0] * 37
    # 2 v^3 (v+1)^33
    for j in range(34):
        a38_poly[j + 3] += 2 * comb(33, j)
    # -(v+1)^36
    for j in range(37):
        a38_poly[j] -= comb(36, j)
    # -v^36
    a38_poly[36] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (37 elements, v^0..v^36 with v^36 coeff 0)
    assert lead_cs == a38_poly, (lead_cs, a38_poly)
    assert a38_poly[36] == 0 and a38_poly[35] == 30, a38_poly[34:37]
    print("P7 PASS: A38 lead v^36 coeff 0, v^35 coeff 30 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A38(v), v
    print("P7b PASS: A38(v) closed form 2v^3(v+1)^33-(v+1)^36-v^36, 14 values")

    # P6 VSTAR-A
    assert A38(3) < 0 < A38(4), (A38(3), A38(4))
    print("P6 PASS: A38(3) =", A38(3), "< 0 < A38(4) =", A38(4),
          "-> v*(37) = 4, VSTAR-A 24th consecutive hit")
    assert A38(2) == -11 * 3**33 - 2**36
    assert A38(3) == -10 * 4**33 - 3**36
    print("P6b PASS: closed values A38(2), A38(3)")

    # P8 D^38 constant
    F38 = 1
    for i in range(1, 39):
        F38 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 38) == F38 * A38(v), v
        assert dNum(9, v, 38) == dNum(4, v, 38)
    print("P8 PASS: D^38 NumL37 = 38! * A38(v), 38! =", F38)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 86), (3, 227)):
        t = 4
        assert NumL37(4, v) == 0, (v, NumL37(4, v))
        while NumL37(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL37(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 31), (3, 35)):
        ks = [dNum(4, v, k) for k in range(39)]
        m = max(k for k in range(39) if ks[k] > 0)
        for k in range(m + 1, 39):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..9
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8], 3: [0, 1, 2, 3, 4, 5],
                 4: [0, 1, 2, 3], 5: [0, 1, 2], 6: [0, 1], 7: [0], 8: [0],
                 9: []}
    for v in range(2, 10):
        front = [k for k in range(39) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 35
    pts = [(t, v) for t in range(4, 36) for v in range(2, 36)
           if t * v <= 35 and v >= 2]
    print("P5 degenerate region tv <= 35: %d points (predicted 36)" % len(pts))
    new35 = [(t, v) for (t, v) in pts if t * v == 35]
    print("   tv = 35 new points:", new35,
          "(predicted [(5,7),(7,5)] — a-2 = 35 = 5*7)")

    # ASC start structure for v >= 4: Num(4,v)..Num(7,v)
    for v in range(4, 11):
        print("NumL37(4..7, %d):" % v, [NumL37(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 227/86 = %.4f (prev 221/83 = %.4f)" %
          (227 / 86, 221 / 83))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
