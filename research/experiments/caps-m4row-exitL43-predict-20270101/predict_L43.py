"""predict_L43.py — advance computation for L(43)=(43,1), d=2 side.

NO claim exists yet for L(43). This script builds NumL43 via the
independent constructor build_NumL_a(43) (K8303 G6 lineage) and CONFIRMS
or CORRECTS the predictions recorded in the K8371 log (0052z fast lane,
"next a=43" section), so the next hourly lane run gets exact targets:

  Y1  v=2 zero front extends to {0..10} (k_lo = 11 FIRES — every-3 rule
      34,37,40,43; would be the FIRST structural adapt for k_lo)
  Y2  e(3) = 266 (pair-law 260 + 0 + r(43 mod 5) = 260 + 6, r(3) = 6)
  Y3  e(2) = 100 or 101 (+2 or +3, previously undetermined)
  Y4  m(2) = 36 (43 = 3 mod 8 keeps both L3 stall laws agreeing),
      m(3) = 40 = a-3 (offset block [38,55] -> -1, 6th year)
  Y5  degenerate region tv <= 41: ZERO growth predicted (a-2 = 41
      prime; 48 tracked points kept)
  Y6  v_A(43) = 4 (A44(3) < 0 < A44(4), 30th VSTAR-A consecutive hit),
      A44(v) = 2 v^3 (v+1)^39 - (v+1)^42 - v^42
  Y7  t^1 coefficient = +43! (alternating rule: L(42) -42!, L(43) +43!)
      D^44 NumL43 = 44! * A44(v)
  Y8  v=5 / v=6 front advance candidates at a=43 (previously unverified)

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


A = 43
NUML43_TPOLY = build_NumL_a(A)
DEG = len(NUML43_TPOLY) - 1


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def NumL43(t, v):
    r = 0
    for k in range(DEG, -1, -1):
        r = r * t + pval(NUML43_TPOLY[k], v)
    return r


def A44(v):
    return 2 * v**3 * (v + 1)**39 - (v + 1)**42 - v**42


def dNum(t, v, k):
    s = 0
    for j in range(k + 1):
        term = comb(k, j) * NumL43(t + j, v)
        s += term if (k - j) % 2 == 0 else -term
    return s


def main():
    print("degree in t:", DEG, "(expect 44)")
    assert DEG == 44

    # Y7 t^1 coefficient: +43! (alternating rule)
    F43 = 1
    for i in range(1, 44):
        F43 *= i
    t1cs = NUML43_TPOLY[1]
    ok_t1 = t1cs == [F43, 0]
    print("Y7 t^1 coefficient: %s (+43! expected, alternating rule "
          "L(42) -42! -> L(43) +43!)" % ("CONFIRMED" if ok_t1 else
          "**MISMATCH** " + str(t1cs[:2])))

    # Y6 lead structure: A44(v) = 2 v^3 (v+1)^39 - (v+1)^42 - v^42
    lead_cs = NUML43_TPOLY[44]
    a44_poly = [0] * 43
    for j in range(40):
        a44_poly[j + 3] += 2 * comb(39, j)
    for j in range(43):
        a44_poly[j] -= comb(42, j)
    a44_poly[42] -= 1
    ok_lead = lead_cs == a44_poly
    print("Y6b lead == 2v^3(v+1)^39-(v+1)^42-v^42:",
          "CONFIRMED" if ok_lead else "**MISMATCH**")
    print("    v^42 coeff =", a44_poly[42], "(expect 0), v^41 coeff =",
          a44_poly[41], "(a-2 = 41)")
    for v in range(1, 15):
        assert pval(lead_cs, v) == A44(v), v
    print("    A44(v) closed form matches lead, v = 1..14")
    print("    A44(2) =", A44(2))
    print("    A44(3) =", A44(3))
    print("    A44(4) =", A44(4))
    ok_va = A44(3) < 0 < A44(4)
    print("Y6 v_A(43):", "4 CONFIRMED (A44(3) < 0 < A44(4)) — 30th VSTAR-A"
          if ok_va else "**v_A(43) != 4**")
    assert A44(2) == -11 * 3**39 - 2**42, A44(2)
    assert A44(3) == -10 * 4**39 - 3**42, A44(3)
    print("    closed values A44(2) = -11*3^39-2^42, A44(3) = -10*4^39-3^42 OK")

    # Y7b D^44 constant
    F44 = F43 * 44
    for v in (2, 3, 4, 5):
        assert dNum(4, v, 44) == F44 * A44(v), v
        assert dNum(9, v, 44) == dNum(4, v, 44)
    print("Y7b D^44 NumL43 = 44! * A44(v) CONFIRMED, 44! =", F44)

    # Y3/Y2 e(v): single crossing Num >= 0 exactly on [4, e]
    for v, preds in ((2, (100, 101)), (3, (266,))):
        t = 4
        assert NumL43(4, v) == 0, (v, NumL43(4, v))
        while NumL43(t, v) >= 0:
            t += 1
        e = t - 1
        nb = 400000
        states = [1 if NumL43(s, v) >= 0 else 0 for s in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        ok = e in preds
        print("Y%d e(%d) = %d (predicted %s) %s" %
              (3 if v == 2 else 2, v, e, str(preds),
               "CONFIRMED" if ok else "**MISMATCH**"))

    # Y4 m(v): dNum(4,v,k) > 0 for k <= m, < 0 for k > m
    for v, pred in ((2, 36), (3, 40)):
        ks = [dNum(4, v, k) for k in range(45)]
        m = max(k for k in range(45) if ks[k] > 0)
        for k in range(m + 1, 45):
            assert ks[k] < 0, (v, k)
        print("Y4 m(%d) = %d (predicted %d) %s" %
              (v, m, pred, "CONFIRMED" if m == pred else "**MISMATCH**"))

    # Y1/Y8 zero fronts: {k : dNum(4,v,k) = 0} for v = 2..10
    for v in range(2, 11):
        front = [k for k in range(45) if dNum(4, v, k) == 0]
        print("zero front v=%d: %s" % (v, front))
    print("Y1 v=2 front extension to {0..10} (k_lo=11 every-3 rule):",
          "check the line above")
    print("Y8 v=5/v=6 front advance candidates: check the lines above")

    # equality sets for d_0..d_4 over v >= 4
    for k in range(5):
        eq = [v for v in range(4, 20) if dNum(4, v, k) == 0]
        print("d_%d equality set (v=4..19): %s" % (k, eq))

    # Y5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 41
    pts = [(t, v) for t in range(4, 42) for v in range(2, 42)
           if t * v <= 41 and v >= 2]
    new41 = [(t, v) for (t, v) in pts if t * v == 41]
    print("Y5 degenerate region tv <= 41: %d points (predicted 48 kept, "
          "zero growth at a-2=41 prime)" % len(pts))
    print("   tv = 41 new points:", new41,
          "(predict [] — 41 prime; empty means zero growth CONFIRMED)")
    print("   below-engine note: all tracked points have t <= %d < e(2)"
          % max(t for (t, v) in pts))

    # ASC start structure for v >= 4: Num(4,v)..Num(9,v)
    for v in range(4, 11):
        print("NumL43(4..9, %d):" % v, [NumL43(t, v) for t in range(4, 10)])

    print("e(3)/e(2) ratio check and pair-law audit:")
    # recomputed after e known — printed for the log
    print("ALL PREDICT RUNS DONE")


if __name__ == "__main__":
    main()
