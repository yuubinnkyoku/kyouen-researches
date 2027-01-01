"""precheck_L47.py — constructor-only precheck for L(47)=(47,1), d=2 side.

Builds NumL47 via the independent constructor build_NumL_a(47) (K8303 G6
lineage) and checks the 0315z scope claim (4a9ace07,
research/log/2027-01-01-0315z-fast-lane-caps-m4-exitL47-claim.md) BEFORE
adapting the verifier. Claim-first: every target below is an assertion
that can output **REFUTED**. The a=47 predictions came from the K8385
item (Theorem EXITL46-P) "a=47 constructor predictions" section and the
0225z log next-targets section — this precheck is a fresh claim-first
re-implementation written from the published precheck_L46.py pattern
(caps-m4row-exitL46-20270101 kit), NOT an independent verification in
the strict sense (same constructor); the deeper corroboration is the
6-gate verify_exitL47_phase.py produced afterwards by adapt_exitL47.py.

  P1  e(2) = 110 (+2 — from a=40 the increments alternate +3/+2
      (40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2, 46:+3, 47:+2), EIGHT
      consecutive terms; observation law, unproven. Deterministic series
      a=39..47: 90, 93, 95, 98, 100, 103, 105, 108, 110)
      e(3) = 292 (+7 — the K8348/K8352 closed form
      e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
      r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(2) = 32 — the SEVENTH
      consecutive out-of-sample hit candidate (a=41: 253, a=42: 260,
      a=43: 266, a=44: 272, a=45: 279, a=46: 285, a=47: 292).
      Ratio 292/110 = 2.6545 turns up from 2.6389 (candidate)
  P2  m(2) = 39 (47 = 7 mod 8, OUTSIDE the L3 branch years a = 5 mod 8:
      old L3 stall law a-5-floor((a-22)/8) = 47-5-3 = 39 and K8338
      L3-PRIME a-5-floor((a-21)/8) = 47-5-3 = 39 AGREE; the a-7 straight
      line = 40 takes its SECOND CONSECUTIVE LOSS candidate —
      constructor confirmation required)
      m(3) = 44 = a-3 (TENTH year on the a-3 line, the 2010z K8352
      offset-block model [38,55] -> -1)
  P3/P4  STABLE YEAR prediction (zero front events scheduled at a=47:
      every-3/4/8 lines fire at a=49, every-5 at a=51, seed(11) = 49):
      ALL fronts KEPT: v=2 {0..11} (2nd year of the 12-level front),
      v=3 {0..7} (3rd year of the 8-level front), v=4 {0..5} (2nd year
      of the 6-point seed), v=5 {0,1,2,3} (5th year); v=6 {0,1,2}
      (5th year); v=7 {0,1} (7th year); v=8 {0,1} (2nd year of the
      two-point front); v=9 {0} (7th year); v=10 {0} (3rd year);
      v=11..13 on the POSITIVE side, d_0(4,11) > 0, seed(11) = 49 =
      4*11+5, untracked.
      Equality sets ALL KEPT: d_0 {4..10}; d_1 {4..8}; d_2 {4,5,6},
      d_3 {4,5}, d_4 {4}; d_5 {4}
  P5  degenerate region tv <= 45: 58 tracked points, THREE-POINT
      growth (a-2 = 45 = 3^2*5 composite, K8334 DEGEN-GROWTH): the new
      points are (15,3), (9,5), (5,9) — the only t >= 4, v >= 2
      factorizations of 45 ((3,15) has t = 3 < 4, outside the t >= 4
      convention); growth 55 -> 58, legacy v in {2,3,4} grows 38 -> 39
      ((15,3) only)
  P6  VSTAR-A 34th consecutive hit: A48(3) < 0 < A48(4), v*(47) = 4
      (the lead side is universally proved by VSTAR-A-LEAD-COMPLETE,
      ad7f4f1b; the b-side run extends to 34)
  P7  lead structure: A48 = 40 v^45 + ..., v^46 coeff 0; A48(v) =
      2v^3(v+1)^43 - (v+1)^46 - v^46
  P8  D^48 NumL47 = 48! * A48(v); t^1 coefficient = +47! (alternating
      rule: L(45) +45!, L(46) -46!, L(47) +47!)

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


A = 47
NUML47_TPOLY = build_NumL_a(A)
DEG = len(NUML47_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL47(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML47_TPOLY[k], v)
    return r


def A48(v):
    return 2 * v**3 * (v + 1)**43 - (v + 1)**46 - v**46


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL47(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 48)")
    assert DEG == 48

    # t^1 coefficient: alternating rule L(40) -40!, L(41) +41!,
    # L(42) -42!, L(43) +43!, L(44) -44!, L(45) +45!, L(46) -46!,
    # L(47) +47! (check
    # BEFORE any table embedding: the factorial may collide with a normal
    # coefficient — the L(37)/L(33)/L(34) trap; sign EXTRACTED from the
    # constructor, never predicted)
    F47 = 1
    for i in range(1, 48):
        F47 *= i
    assert NUML47_TPOLY[1] == [F47, 0], (NUML47_TPOLY[1][:2], F47)
    print("t^1 coefficient PASS: +47! (alternating rule), 47! =", F47)

    # P7 lead structure
    lead_cs = NUML47_TPOLY[48]
    a48_poly = [0] * 47
    # 2 v^3 (v+1)^42
    for j in range(44):
        a48_poly[j + 3] += 2 * comb(43, j)
    # -(v+1)^45
    for j in range(47):
        a48_poly[j] -= comb(46, j)
    # -v^45
    a48_poly[46] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (46 elements, v^0..v^45 with v^45 coeff 0)
    assert lead_cs == a48_poly, (lead_cs, a48_poly)
    assert a48_poly[46] == 0 and a48_poly[45] == 40, a48_poly[44:47]
    print("P7 PASS: A48 lead v^46 coeff 0, v^45 coeff 40 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A48(v), v
    print("P7b PASS: A48(v) closed form 2v^3(v+1)^43-(v+1)^46-v^46, 14 values")

    # P6 VSTAR-A
    assert A48(3) < 0 < A48(4), (A48(3), A48(4))
    print("P6 PASS: A48(3) = ", A48(3), "< 0 < A48(4) = ", A48(4),
          "-> v*(47) = 4, VSTAR-A 34th consecutive hit")
    assert A48(2) == -11 * 3**43 - 2**46
    assert A48(3) == -10 * 4**43 - 3**46
    print("P6b PASS: closed values A48(2), A48(3)")

    # P8 D^47 constant
    F48 = F47 * 48
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 48) == F48 * A48(v), v
        assert dNum(9, v, 48) == dNum(4, v, 48)
    print("P8 PASS: D^48 NumL47 = 48! * A48(v), 48! =", F48)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 110), (3, 292)):
        t = 4
        assert NumL47(4, v) == 0, (v, NumL47(4, v))
        while NumL47(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL47(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 39), (3, 44)):
        ks = [dNum(4, v, k) for k in range(49)]
        m = max(k for k in range(49) if ks[k] > 0)
        for k in range(m + 1, 49):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))
    print("P2b m(2): 47 = 7 mod 8 OUTSIDE the L3 branch years — old L3")
    print("    stall law 47-5-floor((47-22)/8) = 39 and K8338 L3-PRIME")
    print("    47-5-floor((47-21)/8) = 39 AGREE; the a-7 straight line 40")
    print("    takes its SECOND CONSECUTIVE LOSS candidate (46 was the")
    print("    first). m(3) = 44 = a-3: offset block [38,55] -> -1,")
    print("    10th year (K8352).")

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..12
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                 3: [0, 1, 2, 3, 4, 5, 6, 7], 4: [0, 1, 2, 3, 4, 5],
                 5: [0, 1, 2, 3], 6: [0, 1, 2], 7: [0, 1], 8: [0, 1],
                 9: [0], 10: [0], 11: [], 12: [], 13: []}
    for v in range(2, 14):
        front = [k for k in range(49) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))
    # v=11 positive side (seed(11) = 49, untracked)
    assert dNum(4, 11, 0) > 0, dNum(4, 11, 0)
    print("P3b PASS: v=11 on the positive side, d_0(4,11) =", dNum(4, 11, 0),
          "> 0 (seed(11) = 49 = 4*11+5)")

    # equality sets for d_0..d_4 over v >= 4 (FRONT-DEPTH structure)
    for k, pred in ((0, [4, 5, 6, 7, 8, 9, 10]), (1, [4, 5, 6, 7, 8]),
                    (2, [4, 5, 6]), (3, [4, 5]), (4, [4]), (5, [4])):
        eq = [v for v in range(4, 21) if dNum(4, v, k) == 0]
        ok = eq == pred
        print("d_%d equality set (v=4..20): %s (predicted %s) %s" %
              (k, eq, pred, "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 45
    pts = [(t, v) for t in range(4, 46) for v in range(2, 46)
           if t * v <= 45 and v >= 2]
    print("P5 degenerate region tv <= 45: %d points (predicted 58)" % len(pts))
    assert len(pts) == 58, len(pts)
    new45 = [(t, v) for (t, v) in pts if t * v == 45]
    assert new45 == [(5, 9), (9, 5), (15, 3)], new45
    print("   tv = 45 new points: %s (predicted [(15,3),(9,5),(5,9)] —"
          % (new45,))
    print("   a-2 = 45 = 3^2*5 composite, K8334 DEGEN-GROWTH; (3,15) has")
    print("   t = 3 < 4 and is OUTSIDE the t >= 4 convention,")
    print("   THREE-point growth 55 -> 58, legacy 38 -> 39 ((15,3) only)")
    print("   below-engine note: all tracked points have t <= %d < e(2) = 110"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 12):
        print("NumL47(4..9, %d):" % v, [NumL47(t, v) for t in range(4, 10)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 292/110 = %.4f (prev 285/108 = %.4f, turn up candidate)" %
          (292 / 110, 285 / 108))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
