#!/usr/bin/env python3
"""PRODUCT-ACH verification kit.

Theorem under test (proved by hand in the accompanying knowledge item):
for lattices L1, L2 and their orthogonal direct sum L = L1 (+) L2,

    ach(L) = { r1*r2 : ri in ach(Li) union {1} } \\ {1}

where ach(L) is the set of sizes r >= 2 of on-sets of empty spheres in L,
and the value 1 accounts for trivial spheres whose on-set is a single
(nearest) lattice point.

Both directions are verified mechanically on explicit instances:

  (>=) product witnesses: for factor witnesses (ci, Ri^2, Si) the sphere
       ((c1,c2), R1^2+R2^2) is checked to be empty with on-set exactly
       S1 x S2, by exhaustive enumeration over a certified coefficient box.
       Certification: any lattice point p with |p-c|^2 <= R^2 satisfies
       |p|^2 <= 2|c|^2 + 2R^2 (AM-GM on (|c|+R)^2) and
       |alpha_i| = |b*_i . p| <= |b*_i| |p|, so
       |alpha_i|^2 <= G^{-1}_ii * 2(|c|^2+R^2); the finite box is a
       complete certificate (no lattice point outside it is on or inside
       the sphere).

  (<=) factorization: for deterministic pseudo-random rational centers
       (c1,c2) the on-set of the product min-distance sphere is checked to
       equal S1 x S2, where Si is the argmin set of the factor (computed
       exactly over a certified box based on the covering-radius bound
       rho^2 <= n * sum_i G_ii / 4).

Also checked:
  - mod-2L distinctness of witness on-sets (parity bound consistency),
  - NONNEG-PAIRS on witness on-sets (full for r <= 20; for larger on-sets
    only the first 12 points are used as the apex p, over all pairs
    (q1,q2); disclosed limitation, NONNEG is a published theorem being
    cross-checked, not re-proved here),
  - set-arithmetic consistency of the theorem with published exhaustive
    censuses: PYR(1,1,1)(+)Z = {2,3,4,5,6,8,10} and hex2xZ = {2,3,4,6}
    are predicted exactly by the theorem from the rank-2/rank-3 censuses.

Lattices are represented by Gram matrices G (basis b_1..b_n, G_ij =
<b_i,b_j>); lattice points are integer coefficient vectors alpha, squared
norm = alpha^T G alpha. All arithmetic is exact (Fraction), no floats.

stdlib only. Deterministic: single fixed-seed 64-bit LCG, no other
randomness, no time dependence.
"""

import itertools
import json
import math
import sys
from fractions import Fraction

F = Fraction

CHECKS = 0


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        raise AssertionError(msg)


# ---------------------------------------------------------------- RNG

_LCG_STATE = 1234567890123456789


def rng_next():
    global _LCG_STATE
    _LCG_STATE = (_LCG_STATE * 6364136223846793005
                  + 1442695040888963407) % (1 << 64)
    return _LCG_STATE >> 33


def rand_int(lo, hi):
    return lo + rng_next() % (hi - lo + 1)


# ------------------------------------------------- exact linear algebra

def mat_inv(G):
    n = len(G)
    A = [[F(G[i][j]) for j in range(n)] + [F(int(i == j)) for j in range(n)]
         for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("singular Gram matrix")
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    return [row[n:] for row in A]


def floor_sqrt_frac(x):
    x = F(x)
    assert x >= 0
    p, q = x.numerator, x.denominator
    return math.isqrt(p * q) // q


def qf(G, u, v):
    n = len(G)
    s = F(0)
    for i in range(n):
        ui = u[i]
        if ui == 0:
            continue
        for j in range(n):
            vj = v[j]
            if vj == 0:
                continue
            gij = G[i][j]
            if gij == 0:
                continue
            s += F(ui) * F(gij) * F(vj)
    return s


class Lat:
    def __init__(self, name, G):
        self.name = name
        self.G = [[F(x) for x in row] for row in G]
        self.n = len(self.G)
        self.Ginv = mat_inv(self.G)
        # positive definiteness sanity via leading pivots
        A = [row[:] for row in self.G]
        for col in range(self.n):
            piv = A[col][col]
            assert piv > 0, "Gram not positive definite"
            for r in range(col + 1, self.n):
                if A[r][col] != 0:
                    f = A[r][col] / piv
                    A[r] = [a - f * b for a, b in zip(A[r], A[col])]

    def dist2(self, alpha, c):
        d = [F(alpha[i]) - c[i] for i in range(self.n)]
        return qf(self.G, d, d)

    def norm2_c(self, c):
        return qf(self.G, c, c)

    def certified_box(self, c, r2bound):
        tot = 2 * (self.norm2_c(c) + F(r2bound))
        ranges = []
        for i in range(self.n):
            K = floor_sqrt_frac(self.Ginv[i][i] * tot)
            ranges.append((-K, K))
        return ranges

    def rho2_upper(self):
        s = sum(self.G[i][i] for i in range(self.n))
        return F(self.n) * F(s) / 4

    def argmin_set(self, c):
        box = self.certified_box(c, self.rho2_upper())
        best = None
        S = []
        cnt = 0
        for alpha in itertools.product(*(range(lo, hi + 1)
                                        for lo, hi in box)):
            d2 = self.dist2(alpha, c)
            cnt += 1
            if best is None or d2 < best:
                best = d2
                S = [alpha]
            elif d2 == best:
                S.append(alpha)
        assert best is not None
        return best, S, cnt


def product_lat(l1, l2):
    n1, n2 = l1.n, l2.n
    G = []
    for i in range(n1):
        G.append(l1.G[i] + [F(0)] * n2)
    for i in range(n2):
        G.append([F(0)] * n1 + l2.G[i])
    return Lat(l1.name + "(+)" + l2.name, G)


# ------------------------------------------------------------ witnesses

def verify_witness(lat, c, R2, onset, r_expected):
    c = [F(x) for x in c]
    R2 = F(R2)
    check(len(onset) == r_expected, "on-set size mismatch for " + lat.name)
    check(len(set(onset)) == r_expected, "on-set distinctness")
    onset_set = set(onset)
    box = lat.certified_box(c, R2)
    box_points = 1
    for lo, hi in box:
        box_points *= (hi - lo + 1)
    for s in onset:
        check(lat.dist2(s, c) == R2, "on-set point not on sphere")
        check(all(lo <= s[i] <= hi
                  for i, (lo, hi) in enumerate(box)), "on-set outside box")
    for alpha in itertools.product(*(range(lo, hi + 1)
                                     for lo, hi in box)):
        d2 = lat.dist2(alpha, c)
        check(d2 >= R2, "emptiness violated at %r" % (alpha,))
        if d2 == R2:
            check(alpha in onset_set,
                  "unexpected on-set point %r" % (alpha,))
    # mod-2L distinctness (parity bound consistency)
    for p, q in itertools.combinations(onset, 2):
        d = [p[i] - q[i] for i in range(lat.n)]
        check(any(x % 2 != 0 for x in d), "mod-2L collision")
    # NONNEG-PAIRS cross-check (published theorem; apex subset for r > 20)
    apexes = onset if r_expected <= 20 else onset[:12]
    for p in apexes:
        for q1 in onset:
            if q1 == p:
                continue
            u = [q1[i] - p[i] for i in range(lat.n)]
            for q2 in onset:
                if q2 == p:
                    continue
                v = [q2[i] - p[i] for i in range(lat.n)]
                check(qf(lat.G, u, v) >= 0, "NONNEG violated")
    return box_points


# -------------------------------------------------------- factor lattices

Z1 = Lat("Z", [[1]])
A2 = Lat("A2", [[2, 1], [1, 2]])
LE = Lat("Le", [[4, 0], [0, 1]])
Z3 = Lat("Z3", [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
FCC = Lat("FCC", [[2, 1, 1], [1, 2, 1], [1, 1, 2]])
PYR = Lat("PYR111", [[1, 0, F(1, 2)],
                     [0, 1, F(1, 2)],
                     [F(1, 2), F(1, 2), F(3, 2)]])

# factor witnesses: (lattice, center, R^2, on-set, r)
FACTOR_WITNESSES = [
    (Z1, [F(1, 2)], F(1, 4), [(0,), (1,)], 2),
    (A2, [F(1, 3), F(1, 3)], F(2, 3),
     [(0, 0), (1, 0), (0, 1)], 3),
    (LE, [F(1, 2), F(1, 2)], F(5, 4),
     [(0, 0), (1, 0), (0, 1), (1, 1)], 4),
    (Z3, [F(1, 2), F(1, 2), F(1, 2)], F(3, 4),
     list(itertools.product((0, 1), repeat=3)), 8),
    (FCC, [F(1, 2), F(1, 2), F(-1, 2)], F(1),
     [(0, 0, 0), (1, 1, -1), (1, 0, 0), (0, 1, -1),
      (0, 1, 0), (1, 0, -1)], 6),
    (PYR, [F(3, 8), F(3, 8), F(1, 4)], F(9, 16),
     [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)], 5),
]


def cross(onset1, onset2):
    return [tuple(list(s1) + list(s2)) for s1 in onset1 for s2 in onset2]


def build_product_witnesses():
    # (label, lat1, wit1, lat2, wit2, expected_r)
    fw = {}
    for lat, c, R2, onset, r in FACTOR_WITNESSES:
        fw[lat.name] = (c, R2, onset)
    out = []
    # A2(+)A2 product witness, reused as a factor of the triple below
    a2c, a2R2, a2S = fw[A2.name]
    a2a2 = product_lat(A2, A2)
    fw[a2a2.name] = (list(a2c) + list(a2c), a2R2 + a2R2, cross(a2S, a2S))
    specs = [
        ("Z(+)Z -> 4", Z1, Z1, 4),
        ("A2(+)Z -> 6", A2, Z1, 6),
        ("A2(+)A2 -> 9 (rank4)", A2, A2, 9),
        ("FCC(+)Z -> 12 (rank4, 6*2)", FCC, Z1, 12),
        ("A2(+)Le -> 12 (rank4, 3*4)", A2, LE, 12),
        ("PYR111(+)Z -> 10 (rank4, 5*2)", PYR, Z1, 10),
        ("Z3(+)Z -> 16 (rank4, 8*2)", Z3, Z1, 16),
        ("A2(+)PYR111 -> 15 (rank5, 3*5)", A2, PYR, 15),
        ("A2(+)FCC -> 18 (rank5, 3*6)", A2, FCC, 18),
        ("Le(+)PYR111 -> 20 (rank5, 4*5)", LE, PYR, 20),
        ("A2(+)Z3 -> 24 (rank5, 3*8)", A2, Z3, 24),
        ("A2(+)A2(+)Z -> 18 (rank5, 9*2)",
         a2a2, Z1, 18),
        ("PYR111(+)PYR111 -> 25 (rank6, 5*5)", PYR, PYR, 25),
        ("PYR111(+)FCC -> 30 (rank6, 5*6)", PYR, FCC, 30),
        ("PYR111(+)Z3 -> 40 (rank6, 5*8)", PYR, Z3, 40),
        ("FCC(+)Z3 -> 48 (rank6, 6*8)", FCC, Z3, 48),
        ("FCC(+)FCC -> 36 (rank6, 6*6)", FCC, FCC, 36),
        ("Z3(+)Z3 -> 64 (rank6, 8*8)", Z3, Z3, 64),
    ]
    for label, l1, l2, r in specs:
        c1, R12, S1 = fw[l1.name]
        c2, R22, S2 = fw[l2.name]
        out.append((label, l1, c1, R12, S1, l2, c2, R22, S2, r))
    # trivial-factor (MONOTONE-style) witnesses: on-set = Si x {0}
    out.append(("PYR111(+)Z -> 5 (5*1, quarter-shift)",
                PYR, fw[PYR.name][0], fw[PYR.name][1], fw[PYR.name][2],
                Z1, [F(1, 4)], F(1, 16), [(0,)], 5))
    out.append(("A2(+)Z -> 3 (3*1, quarter-shift)",
                A2, fw[A2.name][0], fw[A2.name][1], fw[A2.name][2],
                Z1, [F(1, 4)], F(1, 16), [(0,)], 3))
    out.append(("FCC(+)Z -> 6 (6*1, quarter-shift)",
                FCC, fw[FCC.name][0], fw[FCC.name][1], fw[FCC.name][2],
                Z1, [F(1, 4)], F(1, 16), [(0,)], 6))
    return out


# ------------------------------------------------------ factorization (<=)

def verify_factorization(l1, l2, trials, fixed_centers):
    lp = product_lat(l1, l2)
    r_observed = {}
    center_list = [([F(x) for x in c1], [F(x) for x in c2])
                   for c1, c2 in fixed_centers]
    for _ in range(trials):
        c1 = [F(rand_int(-3, 3), 7) for _ in range(l1.n)]
        c2 = [F(rand_int(-3, 3), 7) for _ in range(l2.n)]
        center_list.append((c1, c2))
    for c1, c2 in center_list:
        R12, S1, _ = l1.argmin_set(c1)
        R22, S2, _ = l2.argmin_set(c2)
        c = c1 + c2
        R2 = R12 + R22
        box = lp.certified_box(c, R2)
        expected = set(cross(S1, S2))
        found = []
        for alpha in itertools.product(*(range(lo, hi + 1)
                                         for lo, hi in box)):
            d2 = lp.dist2(alpha, c)
            check(d2 >= R2, "product sphere not empty")
            if d2 == R2:
                found.append(alpha)
        check(set(found) == expected, "on-set != S1 x S2")
        check(len(found) == len(S1) * len(S2), "on-set size != r1*r2")
        r = len(found)
        if r >= 2:
            r_observed[r] = r_observed.get(r, 0) + 1
    return r_observed


# ------------------------------------------------- census consistency

def prod_ach(a1, a2):
    return sorted(set(x * y for x in set(a1) | {1}
                       for y in set(a2) | {1}) - {1})


def census_consistency():
    # published exhaustive censuses (see accompanying knowledge item for
    # citations): rank-2 and rank-3 values used as theorem inputs
    pub = {
        "Z": {2},
        "A2class_rank2_nonrect": {2, 3},
        "rank2_rect": {2, 4},
        "PYR111": {2, 3, 4, 5},
        "FCC": {2, 3, 4, 6},
        "Z3": {2, 4, 8},
        "PYR111+Z": {2, 3, 4, 5, 6, 8, 10},
        "hex2+Z": {2, 3, 4, 6},
    }
    res = {}
    # theorem prediction == published census (exact, no excess values)
    res["PYR111+Z predicted == published"] = (
        set(prod_ach(pub["PYR111"], pub["Z"])) == pub["PYR111+Z"])
    res["hex2+Z predicted == published"] = (
        set(prod_ach(pub["A2class_rank2_nonrect"], pub["Z"]))
        == pub["hex2+Z"])
    # new exact values for decomposable lattices
    res["A2(+)A2 == {2,3,4,6,9}"] = (
        set(prod_ach(pub["A2class_rank2_nonrect"],
                     pub["A2class_rank2_nonrect"])) == {2, 3, 4, 6, 9})
    res["FCC(+)Z == {2,3,4,6,8,12}"] = (
        set(prod_ach(pub["FCC"], pub["Z"])) == {2, 3, 4, 6, 8, 12})
    res["A2(+)PYR111 == {2,3,4,5,6,8,9,10,12,15}"] = (
        set(prod_ach(pub["A2class_rank2_nonrect"],
                     pub["PYR111"])) == {2, 3, 4, 5, 6, 8, 9, 10, 12, 15})
    # rank-4 frontier from products + monotone embedding of rank-3
    known3 = {2, 3, 4, 5, 6, 8}   # published ach(3) values (7 open)
    rank2 = {2, 3, 4}
    frontier = set(prod_ach(known3, pub["Z"])) \
        | set(prod_ach(rank2, rank2)) | known3 | {16}
    res["rank4 frontier == {2,3,4,5,6,8,9,10,12,16}"] = (
        frontier == {2, 3, 4, 5, 6, 8, 9, 10, 12, 16})
    res["rank4 remaining <=16 == {7,11,13,14,15}"] = (
        set(range(2, 17)) - frontier == {7, 11, 13, 14, 15})
    for k, v in res.items():
        check(v, "census consistency: " + k)
    return res


# ------------------------------------------------------------------ main

def main():
    report = {
        "kit": "product-ach",
        "date": "2026-12-15",
        "arithmetic": "Fraction-only, no floats",
        "determinism": "single fixed-seed 64-bit LCG",
        "witnesses": [],
        "factorization": [],
        "census_consistency": {},
    }

    # (>=) direction: factor witnesses
    for lat, c, R2, onset, r in FACTOR_WITNESSES:
        bp = verify_witness(lat, c, R2, onset, r)
        report["witnesses"].append({
            "label": lat.name + " r=" + str(r),
            "rank": lat.n, "r": r,
            "certified_box_points": bp})
    # (>=) direction: product witnesses
    for (label, l1, c1, R12, S1, l2, c2, R22, S2,
         r) in build_product_witnesses():
        lp = product_lat(l1, l2)
        c = list(c1) + list(c2)
        R2 = R12 + R22
        onset = cross(S1, S2)
        bp = verify_witness(lp, c, R2, onset, r)
        report["witnesses"].append({
            "label": label, "rank": lp.n, "r": r,
            "certified_box_points": bp})

    # (<=) direction: fixed deep-hole/near-hole centers + random centers
    H = F(1, 21)
    holes = {
        Z1.name: [[F(1, 2)], [F(1, 2) + H], [F(1, 4)]],
        A2.name: [[F(1, 3), F(1, 3)], [F(1, 3) + H, F(1, 3)],
                  [F(1, 2), F(1, 2)], [F(1, 3), F(1, 3) + H]],
        LE.name: [[F(1, 2), F(1, 2)], [F(1, 2) + H, F(1, 2)],
                  [F(1, 2), F(1, 3)]],
        Z3.name: [[F(1, 2), F(1, 2), F(1, 2)],
                  [F(1, 2) + H, F(1, 2), F(1, 2)],
                  [F(1, 2), F(1, 2), F(1, 3)]],
        FCC.name: [[F(1, 2), F(1, 2), F(-1, 2)],
                  [F(1, 2) + H, F(1, 2), F(-1, 2)],
                  [F(1, 2), F(1, 2), F(-1, 2) + H],
                  [F(1, 2), F(1, 3), F(-1, 3)]],
        PYR.name: [[F(3, 8), F(3, 8), F(1, 4)],
                   [F(3, 8) + H, F(3, 8), F(1, 4)],
                   [F(3, 8), F(3, 8), F(1, 4) + H],
                   [F(1, 2), F(1, 2), F(1, 4)]],
    }
    pairs = [(A2, Z1), (A2, A2), (FCC, Z1), (PYR, Z1), (LE, A2), (Z3, Z1)]
    for l1, l2 in pairs:
        fixed = [(c1, c2) for c1 in holes[l1.name]
                 for c2 in holes[l2.name]]
        obs = verify_factorization(l1, l2, 120, fixed)
        report["factorization"].append({
            "pair": l1.name + "(+)" + l2.name,
            "trials": 120 + len(fixed),
            "r_observed_counts": {str(k): v
                                  for k, v in sorted(obs.items())}})

    report["census_consistency"] = census_consistency()
    report["totals"] = {"checks": CHECKS, "failures": 0}

    print("PRODUCTACH_OK checks=%d failures=0" % CHECKS)
    print(json.dumps(report, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
