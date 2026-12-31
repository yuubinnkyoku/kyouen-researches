"""verify_m2_flip_structure.py — CAPS cross-divisor m=4 row, M2-FLIP
structure lemmas (2010z claim, provisional K8354). The v=2 analog of
K8353 (M3-FLIP): the mechanism behind the m(2) column.

  THREE-PHASE SIGN MATRIX (G1): for every year a, the sign vector
  (dNum(4,2,k), k = 0..DEG(a) = a+1) is exactly
      [0] x (z(a)+1) + [+] x (m(a)-z(a)) + [-] x (DEG-m(a)),
  with zero-triangle prefix z(a) = max(-1, floor((a-1)/3) - 4)
  (the v=2 instance of the FRONT-DEPTH (K8331) zero triangle on this
  computation route; for v=3 the denominator is 4, K8353), a
  CONTIGUOUS positive band (z(a), m(a)] (no holes), all k > m
  strictly negative, and no accidental zeros above the prefix.

  PER-LEVEL SINGLE CROSSING (G2): for each level k, over a = 6..130,
  the sign sequence has AT MOST ONE - -> + transition and NEVER a
  + -> - transition. Transitions into 0 happen exactly when the zero
  triangle catches up: the death year of level k is EXACTLY
  d(k) = 3k + 13 (verified for all k with 3k+13 <= 130), and after
  it the level stays 0.

  FLIP-YEAR FUNCTION (G3): a(k) := min{a: dNum(4,2,k)(a) > 0} for
  levels k = 2..112 (levels 0,1 are already positive at a=6).
  a(k) is non-decreasing with increments in {0, 1, 2}:
    - increment 0 (two levels flip the same year) happens EXACTLY
      ONCE: a=7 with levels (2,3) — the single +2 jump of the m(2)
      column (m(2)(6)=1 -> m(2)(7)=3);
    - increment 2 (a one-year delay) skips EXACTLY the K8352 m(2)
      stall list {22, 30, 38, 46, 54, 62, 70, 78, 85, 93, 101,
      109, 116, 124} (14 stalls, gap pattern 8,8,8,8,8,8,8,7,8,8,8,
      7,8 within the window);
    - every other year in 7..130 has exactly one flip.
  Per-year flip counts reconstruct the column:
  m(2)(a) = 1 + sum of flip counts over years 7..a.

  OFFSET-MODEL EQUIVALENCE (G4): for every k >= 2,
  a(k) = min{a >= 7: a - 4 - #stalls<=a >= k}
  (level k is positive iff k <= m(2)(a), by band contiguity), i.e.
  m(2)(a) = a - 4 - #stalls<=a for all a = 7..130 (the constant is
  4, vs 1 for m(3); at a=6 the pre-regime gives m(2)(6)=1). K8352's
  m(2) stall cross-check list is a re-phrasing of the flip
  structure.

  MECHANISM SPOT VALUES (G5): the a=7 double flip is the
  simultaneous - -> + crossing of levels 2 and 3 between a=6 and a=7
  (dNum(4,2,2): -426336 -> +46505664, dNum(4,2,3): -4311600 ->
  +33031296); the a=22 stall is the one-year delay of level 18
  (negative at a=21 and a=22, positive from a=23); level 30 flips
  at a=36, rises monotonically to a=47, stays positive straight to
  a=102 and enters the triangle at a=103 = 3*30+13 (no
  re-crossing).

Gates: G1 three-phase matrix a=6..130; G2 per-level single crossing
+ exact triangle death years; G3 flip-year function + per-year flip
counts + column reconstruction; G4 offset-model equivalence; G5
mechanism spot values.

Standard library only. Exact integer arithmetic throughout. Fail-closed.
Constructor: build_NumL_a (K8303 G6 lineage, same as K8305-K8353),
evaluated at v=2.
"""

import json
import sys
import time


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
    a >= 6. (Same constructor as K8303 G6 / K8305-K8353.)"""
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


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


A_LO, A_HI = 6, 130

# Pascal triangle for the binomial transforms (levels up to DEG(130)+1).
MAXK = A_HI + 3
PASCAL = [[1]]
for n in range(1, MAXK + 1):
    PASCAL.append([1] + [PASCAL[n - 1][j] + PASCAL[n - 1][j + 1]
                         for j in range(n - 1)] + [1])


def year_matrix(a):
    """Full dNum(4,2,k) row for year a, k = 0..DEG."""
    TP = build_NumL_a(a)
    DEG = len(TP) - 1
    csv = [pval(TP[k], 2) for k in range(DEG + 1)]

    def Num(t):
        r = 0
        for k in range(DEG, -1, -1):
            r = r * t + csv[k]
        return r

    vals = [Num(4 + j) for j in range(DEG + 2)]

    def dNum(k):
        s = 0
        for j in range(k + 1):
            term = PASCAL[k][j] * vals[j]
            s += term if (k - j) % 2 == 0 else -term
        return s

    return [dNum(k) for k in range(DEG + 1)], DEG


CHECKS = [0]
BOUNDS = {}


GATES = []


def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


# Shared state, computed once in G1.
ROW = {}        # a -> list of dNum values
DEGS = {}       # a -> DEG
SIGNS = {}      # a -> list of signs (-1/0/+1)
Z = {}          # a -> zero-prefix length
M = {}          # a -> m(2)(a)
STALLS = [22, 30, 38, 46, 54, 62, 70, 78, 85, 93, 101, 109, 116, 124]
                # K8352 m(2) stall list (constructor-extracted, a <= 130)


@gate("G1_three_phase_matrix_a6_130")
def g1():
    for a in range(A_LO, A_HI + 1):
        row, DEG = year_matrix(a)
        ROW[a] = row
        DEGS[a] = DEG
        signs = [1 if x > 0 else (-1 if x < 0 else 0) for x in row]
        SIGNS[a] = signs
        # zero prefix
        z = -1
        while z + 1 <= DEG and signs[z + 1] == 0:
            z += 1
        Z[a] = z
        # m = top of the positive band (max positive k)
        m = max(k for k in range(DEG + 1) if signs[k] > 0)
        M[a] = m
        # (i) zero-triangle prefix formula (v=2 FRONT-DEPTH instance)
        zf = max(-1, (a - 1) // 3 - 4)
        assert z == zf, (a, z, zf)
        CHECKS[0] += 1
        # (ii) prefix is exactly zeros
        for k in range(z + 1):
            assert signs[k] == 0, (a, k)
            CHECKS[0] += 1
        # (iii) band (z, m] contiguous positive
        for k in range(z + 1, m + 1):
            assert signs[k] > 0, (a, k)
            CHECKS[0] += 1
        # (iv) above m strictly negative
        for k in range(m + 1, DEG + 1):
            assert signs[k] < 0, (a, k)
            CHECKS[0] += 1
        # (v) no accidental zeros above the prefix
        for k in range(z + 1, DEG + 1):
            assert row[k] != 0, (a, k)
            CHECKS[0] += 1
    BOUNDS["z_formula"] = "max(-1, floor((a-1)/3) - 4)"
    BOUNDS["m2_column_a6_130"] = [M[a] for a in range(A_LO, A_HI + 1)]


@gate("G2_per_level_single_crossing_and_death_years")
def g2():
    kmax = M[A_HI]
    # z is non-decreasing (triangle boundary rises)
    for a in range(A_LO + 1, A_HI + 1):
        assert Z[a] >= Z[a - 1], (a, Z[a - 1], Z[a])
        CHECKS[0] += 1
    for k in range(0, kmax + 1):
        seq = []
        for a in range(A_LO, A_HI + 1):
            if k <= DEGS[a]:
                seq.append((a, SIGNS[a][k]))
        trans = []
        for i in range(1, len(seq)):
            if seq[i][1] != seq[i - 1][1]:
                trans.append((seq[i - 1][1], seq[i][1], seq[i][0]))
        # at most one - -> + transition
        nm = sum(1 for t in trans if t[0] == -1 and t[1] == 1)
        assert nm <= 1, (k, trans)
        CHECKS[0] += 1
        # never + -> -
        assert all(not (t[0] == 1 and t[1] == -1) for t in trans), (k, trans)
        CHECKS[0] += 1
        # transitions into 0 only via the triangle (z(a) >= k)
        for t in trans:
            if t[1] == 0:
                a_tr = t[2]
                assert Z[a_tr] >= k, (k, t)
                CHECKS[0] += 1
        # exact triangle death year d(k) = 3k+13 (when inside the window)
        d = 3 * k + 13
        if d <= A_HI:
            first_zero = next((a for a, s in seq if s == 0), None)
            assert first_zero == d, (k, first_zero, d)
            CHECKS[0] += 1
            # after death the level stays 0
            for a, s in seq:
                if a >= d:
                    assert s == 0, (k, a, s)
                    CHECKS[0] += 1


@gate("G3_flip_year_function_and_counts")
def g3():
    kmax = M[A_HI]
    flip = {}
    for k in range(2, kmax + 1):
        ak = next((a for a in range(A_LO, A_HI + 1)
                   if k <= DEGS[a] and SIGNS[a][k] > 0), None)
        assert ak is not None, k
        flip[k] = ak
        CHECKS[0] += 1
    BOUNDS["flip_years"] = {str(k): flip[k] for k in sorted(flip)}
    ks = sorted(flip)
    # non-decreasing with increments in {0, 1, 2}
    for i in range(1, len(ks)):
        d = flip[ks[i]] - flip[ks[i - 1]]
        assert 0 <= d <= 2, (ks[i], d)
        CHECKS[0] += 1
    # ties (double flips): exactly a=7 (2,3) — the single +2 jump
    ties = {}
    for i in range(1, len(ks)):
        if flip[ks[i]] == flip[ks[i - 1]]:
            ties.setdefault(flip[ks[i]], []).append((ks[i - 1], ks[i]))
    assert ties == {7: [(2, 3)]}, ties
    CHECKS[0] += 1
    # skips (one-year delays): skipped years == the K8352 m(2) stall list
    skips = sorted(flip[ks[i]] - 1 for i in range(1, len(ks))
                   if flip[ks[i]] - flip[ks[i - 1]] == 2)
    assert skips == STALLS, (skips, STALLS)
    CHECKS[0] += 1
    # per-year flip counts: 0 iff stall, 2 iff a=7, else 1 (years 7..130)
    counts = {y: 0 for y in range(7, A_HI + 1)}
    for k, ak in flip.items():
        counts[ak] += 1
    for y in range(7, A_HI + 1):
        if y in STALLS:
            assert counts[y] == 0, (y, counts[y])
        elif y == 7:
            assert counts[y] == 2, (y, counts[y])
        else:
            assert counts[y] == 1, (y, counts[y])
        CHECKS[0] += 1
    BOUNDS["flip_counts_nonunit"] = {"7": counts[7]}
    # column reconstruction: m(2)(a) = 1 + sum of flip counts 7..a
    run = 1
    for a in range(A_LO, A_HI + 1):
        if a >= 7:
            run += counts[a]
        assert M[a] == run, (a, M[a], run)
        CHECKS[0] += 1


@gate("G4_offset_model_equivalence")
def g4():
    flip = {int(k): v for k, v in BOUNDS["flip_years"].items()}
    # for k >= 2: a(k) = min{a >= 7: a - 4 - #stalls<=a >= k}
    for k in sorted(flip):
        expect = next(a for a in range(7, A_HI + 1)
                      if a - 4 - len([s for s in STALLS if s <= a]) >= k)
        assert flip[k] == expect, (k, flip[k], expect)
        CHECKS[0] += 1
    # head levels 0,1 positive at a=6, level 2 negative there (pre-regime)
    assert ROW[6][0] > 0 and ROW[6][1] > 0 and ROW[6][2] < 0, \
        (ROW[6][0], ROW[6][1], ROW[6][2])
    CHECKS[0] += 1
    # the offset model itself: m(2)(a) = a - 4 - #stalls<=a for a=7..130
    for a in range(7, A_HI + 1):
        assert M[a] == a - 4 - len([s for s in STALLS if s <= a]), a
        CHECKS[0] += 1


@gate("G5_mechanism_spot_values")
def g5():
    # a=7 double flip: levels 2, 3 both - at a=6 and + at a=7
    assert ROW[6][2] < 0 and ROW[7][2] > 0, (ROW[6][2], ROW[7][2])
    assert ROW[6][3] < 0 and ROW[7][3] > 0, (ROW[6][3], ROW[7][3])
    assert ROW[6][2] == -426336, ROW[6][2]
    assert ROW[7][2] == 46505664, ROW[7][2]
    assert ROW[6][3] == -4311600, ROW[6][3]
    assert ROW[7][3] == 33031296, ROW[7][3]
    CHECKS[0] += 6
    # a=22 stall: level 18 negative at 21 and 22, positive from 23
    assert ROW[21][18] < 0 and ROW[22][18] < 0 and ROW[23][18] > 0, \
        (ROW[21][18], ROW[22][18], ROW[23][18])
    CHECKS[0] += 1
    # inside-band rise without re-crossing (level 30): flips at 36,
    # rises monotonically to a=47, positive straight to a=102,
    # triangle at 103 = 3*30+13
    assert ROW[35][30] < 0 and ROW[36][30] > 0, (ROW[35][30], ROW[36][30])
    CHECKS[0] += 1
    for a in range(36, 47):
        assert ROW[a + 1][30] > ROW[a][30] > 0, (a, ROW[a][30], ROW[a + 1][30])
        CHECKS[0] += 1
    for a in range(47, 103):
        assert ROW[a][30] > 0, (a, ROW[a][30])
        CHECKS[0] += 1
    assert ROW[103][30] == 0, ROW[103][30]
    CHECKS[0] += 1
    # FRONT-DEPTH v=2 instance cross-check values
    assert Z[37] == 8 and Z[130] == 39, (Z[37], Z[130])
    CHECKS[0] += 1


def main():
    t0 = time.time()
    report = {"gates": {}, "status": None}
    for name, fn in GATES:
        g0 = CHECKS[0]
        t1 = time.time()
        try:
            fn()
        except AssertionError as e:
            report["gates"][name] = {"pass": False, "checks": CHECKS[0] - g0,
                                     "error": str(e)[:300]}
            report["status"] = "FAIL"
            print(json.dumps(report, indent=1))
            sys.exit(1)
        report["gates"][name] = {"pass": True, "checks": CHECKS[0] - g0,
                                "seconds": round(time.time() - t1, 2)}
    report["status"] = "ALL GATES PASS"
    report["bounds"] = dict(sorted(BOUNDS.items()))
    report["total_checks"] = CHECKS[0]
    report["seconds"] = round(time.time() - t0, 2)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
