"""precheck_L44.py — constructor-only precheck for L(44)=(44,1), d=2 side.

Builds NumL44 via the independent constructor build_NumL_a(44) (K8303 G6
lineage) and checks the 0130z advance-computation predictions (76587260,
research/log/2027-01-01-0130z-fast-lane-caps-m4-exitL44-predict.md) BEFORE
adapting the verifier. Claim-first: every target below is an assertion that
can output **REFUTED**. The 0130z predictions came from predict_L44.py,
a SAME-CONSTRUCTOR advance run — this precheck is a fresh claim-first
re-implementation written from the published precheck_L43.py pattern
(caps-m4row-exitL43-20270101 kit), NOT an independent verification in the
strict sense (same constructor); the deeper corroboration is the 6-gate
verify_exitL44_phase.py produced afterwards by adapt_exitL44.py.

  P1  e(2) = 103 (+3 — from a=40 the increments alternate +3/+2
      (40:+3, 41:+2, 42:+3, 43:+2, 44:+3), FIVE consecutive terms;
      observation law, unproven. Deterministic series a=37..44:
      86, 88, 90, 93, 95, 98, 100, 103)
      e(3) = 272 (+6 — the K8348/K8352 closed form
      e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
      r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(4) = 12 — the FOURTH
      consecutive out-of-sample hit (a=41: 253, a=42: 260, a=43: 266,
      a=44: 272). Ratio 272/103 = 2.6408 turns down from 2.6600)
  P2  m(2) = 37 (44 = 4 mod 8: ALL THREE laws agree — old L3 stall law
      a-5-floor((a-22)/8) = 44-5-2 = 37, K8338 L3-PRIME
      a-5-floor((a-21)/8) = 37, a-7 straight line = 37 — matching the
      0112z adjudication (cc747fb8); the m(2) law branch is at a=45)
      m(3) = 41 = a-3 (SEVENTH year on the a-3 line, the 2010z K8352
      offset-block model [38,55] -> -1)
  P3/P4  ALL FRONTS MAINTAINED = SECOND STABLE YEAR (the event/stable
      alternation E,S,E,S at a=41..44 completes two cycles — observation
      law, unproven): v=2 KEEPS the 11-level front {0..10} (k_lo=11,
      2nd year; next every-3 advance is a=46 = k_lo=12 dead-branch firing
      year); v=3 KEEPS {0..6} (next every-4 advance is a=45); v=4 KEEPS
      {0,1,2,3,4}; v=5 KEEPS {0,1,2,3} (2nd year); v=6 KEEPS {0,1,2}
      (2nd year); v=7 KEEPS {0,1}; v=8 KEEPS {0} (8th year; next advance
      a=46); v=9 KEEPS {0} (4th year); v=10 KEEPS the EMPTY front
      (seed(10) = 45 = 4*10+5, SEED-T; sowing due at a=45); v=11 on the
      POSITIVE side, d_0(4,11) > 0, seed(11) = 49 = 4*11+5, untracked.
      Equality sets ALL KEPT: d_0 {4..9}, d_1 {4,5,6,7}, d_2 {4,5,6},
      d_3 {4,5}, d_4 {4}
  P5  degenerate region tv <= 42: 52 tracked points, +4 growth over the
      48 of a=43 — the new points (21,2),(14,3),(7,6),(6,7) exactly as
      the K8334 DEGEN-GROWTH law predicts for the composite a-2 = 42 =
      2*3*7 (growth only on composite a-2; zero growth on prime years)
  P6  VSTAR-A 31st consecutive hit: A45(3) < 0 < A45(4), v*(44) = 4
      (the lead side is universally proved by VSTAR-A-LEAD-COMPLETE,
      ad7f4f1b; the b-side run extends to 31)
  P7  lead structure: A45 = 37 v^42 + ..., v^43 coeff 0; A45(v) =
      2v^3(v+1)^40 - (v+1)^43 - v^43
  P8  D^45 NumL44 = 45! * A45(v); t^1 coefficient = -44! (alternating
      rule: L(42) -42!, L(43) +43!, L(44) -44!)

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
    (Same constructor as K8303 G6 / K8305-K8369 G2.)"""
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

    # t^1 coefficient: alternating rule L(38) -38!, L(39) +39!, L(40) -40!,
    # L(41) +41!, L(42) -42!, L(43) +43!, L(44) -44! (check BEFORE any table
    # embedding: the factorial may collide with a normal coefficient — the
    # L(37)/L(33)/L(34) trap; sign EXTRACTED from the constructor, never
    # predicted)
    F44 = 1
    for i in range(1, 45):
        F44 *= i
    assert NUML44_TPOLY[1] == [-F44, 0], (NUML44_TPOLY[1][:2], F44)
    print("t^1 coefficient PASS: -44! (alternating rule), 44! =", F44)

    # P7 lead structure
    lead_cs = NUML44_TPOLY[45]
    a45_poly = [0] * 44
    # 2 v^3 (v+1)^40
    for j in range(41):
        a45_poly[j + 3] += 2 * comb(40, j)
    # -(v+1)^43
    for j in range(44):
        a45_poly[j] -= comb(43, j)
    # -v^43
    a45_poly[43] -= 1
    # published convention: keep the v^{a-1} zero coefficient at the tail
    # (44 elements, v^0..v^43 with v^43 coeff 0)
    assert lead_cs == a45_poly, (lead_cs, a45_poly)
    assert a45_poly[43] == 0 and a45_poly[42] == 37, a45_poly[41:44]
    print("P7 PASS: A45 lead v^43 coeff 0, v^42 coeff 37 (= a-7)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A45(v), v
    print("P7b PASS: A45(v) closed form 2v^3(v+1)^40-(v+1)^43-v^43, 14 values")

    # P6 VSTAR-A
    assert A45(3) < 0 < A45(4), (A45(3), A45(4))
    print("P6 PASS: A45(3) = ", A45(3), "< 0 < A45(4) = ", A45(4),
          "-> v*(44) = 4, VSTAR-A 31st consecutive hit")
    assert A45(2) == -11 * 3**40 - 2**43
    assert A45(3) == -10 * 4**40 - 3**43
    print("P6b PASS: closed values A45(2), A45(3)")

    # P8 D^45 constant
    F45 = F44 * 45
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 45) == F45 * A45(v), v
        assert dNum(9, v, 45) == dNum(4, v, 45)
    print("P8 PASS: D^45 NumL44 = 45! * A45(v), 45! =", F45)

    # P1 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, pred in ((2, 103), (3, 272)):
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
        print("P1 v=%d: e = %d (predicted %d) %s" %
              (v, e, pred, "PASS" if e == pred else "**REFUTED**"))

    # P2 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 37), (3, 41)):
        ks = [dNum(4, v, k) for k in range(46)]
        m = max(k for k in range(46) if ks[k] > 0)
        for k in range(m + 1, 46):
            assert ks[k] < 0, (v, k)
        print("P2 v=%d: m = %d (predicted %d) %s" %
              (v, m, pred, "PASS" if m == pred else "**REFUTED**"))
    print("P2b m(2): ALL THREE laws agree at a=44 = 4 mod 8 (old L3 stall")
    print("    a-5-floor((a-22)/8) = K8338 L3-PRIME = a-7 straight line = 37;")
    print("    the branch is at a=45 — the 0112z adjudication (cc747fb8)")
    print("    says the OLD law wins there. m(3) = 41 = a-3: offset block")
    print("    [38,55] -> -1, 7th year (K8352 model).")

    # P3/P4 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..11
    predicted = {2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                 3: [0, 1, 2, 3, 4, 5, 6], 4: [0, 1, 2, 3, 4],
                 5: [0, 1, 2, 3], 6: [0, 1, 2], 7: [0, 1], 8: [0], 9: [0],
                 10: [], 11: []}
    for v in range(2, 12):
        front = [k for k in range(46) if dNum(4, v, k) == 0]
        ok = front == predicted[v]
        print("zero front v=%d: %s (predicted %s) %s" %
              (v, front, predicted[v], "PASS" if ok else "**REFUTED**"))
    # v=11 positive side (seed(11) = 49, untracked)
    assert dNum(4, 11, 0) > 0, dNum(4, 11, 0)
    print("P3b PASS: v=11 on the positive side, d_0(4,11) =", dNum(4, 11, 0),
          "> 0 (seed(11) = 49 = 4*11+5)")

    # equality sets for d_0..d_4 over v >= 4 (FRONT-DEPTH structure)
    for k, pred in ((0, [4, 5, 6, 7, 8, 9]), (1, [4, 5, 6, 7]),
                    (2, [4, 5, 6]), (3, [4, 5]), (4, [4])):
        eq = [v for v in range(4, 20) if dNum(4, v, k) == 0]
        ok = eq == pred
        print("d_%d equality set (v=4..19): %s (predicted %s) %s" %
              (k, eq, pred, "PASS" if ok else "**REFUTED**"))

    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 42
    pts = [(t, v) for t in range(4, 43) for v in range(2, 43)
           if t * v <= 42 and v >= 2]
    print("P5 degenerate region tv <= 42: %d points (predicted 52)" % len(pts))
    assert len(pts) == 52, len(pts)
    new42 = [(t, v) for (t, v) in pts if t * v == 42]
    assert set(new42) == {(21, 2), (14, 3), (7, 6), (6, 7)}, new42
    print("   tv = 42 new points:", sorted(new42, reverse=True),
          "(predicted [(21,2),(14,3),(7,6),(6,7)] — composite a-2 = 42 =")
    print("   2*3*7, 4-point growth exactly as K8334 DEGEN-GROWTH predicts)")
    print("   below-engine note: all tracked points have t <= %d < e(2) = 103"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 11):
        print("NumL44(4..9, %d):" % v, [NumL44(t, v) for t in range(4, 10)])

    # e(2)/e(3) ratio
    print("e(3)/e(2) ratio: 272/103 = %.4f (prev 266/100 = %.4f, turn down)" %
          (272 / 103, 266 / 100))
    print("ALL PRECHECKS DONE")


if __name__ == "__main__":
    main()
