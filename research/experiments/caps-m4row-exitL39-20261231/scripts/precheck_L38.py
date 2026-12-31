"""precheck_L38.py — constructor-only precheck for L(38)=(38,1), d=2 side.

Builds NumL38 via the independent constructor build_NumL_a(38) (K8303 G6
lineage) and evaluates the 2005z claim predictions (constructor-confirmed
values) BEFORE adapting the phase verifier:

  P1  e(2) = 88 (+2 — GLITCH YEAR, the K8325 L5 even-chain 28..38 ENDPOINT),
      e(3) = 234 (+7 — the K8348 L6-PAIR transition-band alternation, the
      even +7 as claimed; note 38 = 3 mod 5 so the periodic-5 regime (+6)
      would DISAGREE inside the transition band a=38..42, resolving only
      from a=43)
  P2  m(2) = 31 (BOTH L3 stall laws agree at a=38: old a-5-floor((a-22)/8)
      = 38-5-2 = 31 and the K8338 L3-PRIME a-5-floor((a-21)/8) = 31 —
      the laws branch only at a = 5 mod 8 and 38 = 6 mod 8);
      m(3) = 35 — **THE 1915z HANDOFF PREDICTION m(3) = 36 = a-2 IS
      REFUTED BY THE CONSTRUCTOR**: the a-2 rule STALLS at a=38 after 18
      consecutive instances (m(3) stays 35, one below a-2 = 36). First
      stall of the m(3) a-2 rule in the series.
  P3  STABLE YEAR (no front events): v=2 KEEPS the 9-level front {0..8}
      (k_lo = 9 fires for the SECOND time; next every-3 advance a=40),
      v=3 KEEPS the 6-level front {0..5} (k_lo = 6 second firing; next
      every-4 advance a=41)
  P4  all other fronts KEPT: v=4 KEEPS {0,1,2,3} (3rd year; next every-5
      advance a=41), v=5 KEEPS {0,1,2} (2nd year), v=6 KEEPS {0,1}
      (3rd year), v=7 KEEPS {0} (6th year), v=8 KEEPS {0} (2nd year —
      only the SECOND v=8 instance year), v=9 stays EMPTY (seeding at
      a=41 = 4*9+5, SEED-T); d_0 equality set KEEPS the five-value
      {4,5,6,7,8}, d_0 positivity from v = 9
  P5  degenerate region tv <= 36 grows by FIVE points
      (4,9),(6,6),(9,4),(12,3),(18,2) (a-2 = 36 = 2^2*3^2) => 41 tracked
      points (36 at a=37)
  P6  VSTAR-A 25th consecutive hit: A39(3) < 0 < A39(4), v*(38) = 4
  P7  lead structure: A39 = 31 v^36 + ..., v^37 coeff 0; A39(2) closed
      form; A39(v) = 2v^3(v+1)^34 - (v+1)^37 - v^37
  P8  D^39 NumL38 = 39! * A39(v)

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
    (Same constructor as K8303 G6 / K8305-K8350 G2.)"""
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


A = 38
NUML38_TPOLY = build_NumL_a(A)
DEG = len(NUML38_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL38(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML38_TPOLY[k], v)
    return r


def A39(v):
    return 2 * v**3 * (v + 1)**34 - (v + 1)**37 - v**37


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL38(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 39)")
    assert DEG == 39

    # P7 lead structure
    lead_cs = NUML38_TPOLY[39]
    a39_poly = [0] * 38
    # 2 v^3 (v+1)^34
    for j in range(35):
        a39_poly[j + 3] += 2 * comb(34, j)
    # -(v+1)^37
    for j in range(38):
        a39_poly[j] -= comb(37, j)
    # -v^37
    a39_poly[37] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (38 elements, v^0..v^37 with v^37 coeff 0)
    assert lead_cs == a39_poly, (lead_cs, a39_poly)
    assert a39_poly[37] == 0 and a39_poly[36] == 31, a39_poly[35:38]
    print("P7 PASS: A39 lead v^37 coeff 0, v^36 coeff 31 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A39(v), v
    print("P7b PASS: A39(v) closed form 2v^3(v+1)^34-(v+1)^37-v^37, 14 values")

    # P6 VSTAR-A
    assert A39(3) < 0 < A39(4), (A39(3), A39(4))
    print("P6 PASS: A39(3) =", A39(3), "< 0 < A39(4) =", A39(4),
          "-> v*(38) = 4, VSTAR-A 25th consecutive hit")
    assert A39(2) == -11 * 3**34 - 2**37
    assert A39(3) == -10 * 4**34 - 3**37
    print("P6b PASS: closed values A39(2), A39(3)")

    # P8 D^39 constant
    F39 = 1
    for i in range(1, 40):
        F39 *= i
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 39) == F39 * A39(v), v
        assert dNum(9, v, 39) == dNum(4, v, 39)
    print("P8 PASS: D^39 NumL38 = 39! * A39(v), 39! =", F39)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 88), (3, 234)):
        t = 4
        assert NumL38(4, v) == 0, (v, NumL38(4, v))
        while NumL38(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL38(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 31), (3, 35)):
        ks = [dNum(4, v, k) for k in range(40)]
        m = max(k for k in range(40) if ks[k] > 0)
        for k in range(m + 1, 40):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))
    print("P2b m(3) a-2 rule: a-2 = 36 but m(3) = 35 — the 1915z handoff")
    print("    prediction m(3)=36 is REFUTED; FIRST STALL of the a-2 rule")
    print("    after 18 consecutive instances (m(3) sequence stalls at 35)")

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..9
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8], 3: [0, 1, 2, 3, 4, 5],
                 4: [0, 1, 2, 3], 5: [0, 1, 2], 6: [0, 1], 7: [0], 8: [0],
                 9: []}
    for v in range(2, 10):
        front = [k for k in range(40) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 36
    pts = [(t, v) for t in range(4, 37) for v in range(2, 37)
           if t * v <= 36 and v >= 2]
    print("P5 degenerate region tv <= 36: %d points (predicted 41)" % len(pts))
    new36 = [(t, v) for (t, v) in pts if t * v == 36]
    print("   tv = 36 new points:", new36,
          "(predicted [(4,9),(6,6),(9,4),(12,3),(18,2)] — a-2 = 36 = 2^2*3^2)")

    # ASC start structure for v >= 4: Num(4,v)..Num(7,v)
    for v in range(4, 11):
        print("NumL38(4..7, %d):" % v, [NumL38(t, v) for t in range(4, 8)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 234/88 = %.4f (prev 227/86 = %.4f)" %
          (234 / 88, 227 / 86))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
