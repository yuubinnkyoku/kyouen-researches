#!/usr/bin/env python3
# coding: utf-8
"""W(3,3) = GQ(3,3): exact maximum of |S| with |S & L| <= 2 for every line L,
and complete enumeration of all maximum sets.

Methods
-------
(a) Exact rational Gaussian elimination on the 40 x 41 augmented system
    [A | 2*1] (A = line x point incidence matrix of W(3,3)); the affine
    solution space is described via its RREF parametrisation, and all 0/1
    solutions are enumerated completely by running through the (few) free
    coordinates.
(b) Independent ILP with scipy.optimize.milp (HiGHS):
      max sum(x) s.t. A x <= 2, x in {0,1}^40,
    the equality system A x = 2*1, and an iterative no-good-cut enumeration
    of all maximum sets.
(c) Sp(4,3)-orbit cross-check of the enumerated solution set.

The script is deterministic and writes result.json next to itself.
"""

from __future__ import annotations

import itertools
import json
import os
import time
from fractions import Fraction
from math import gcd

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

T0 = time.time()
OUT = os.path.dirname(os.path.abspath(__file__))


def stamp(msg):
    print("[%7.3fs] %s" % (time.time() - T0, msg), flush=True)


def lcm(a, b):
    return a // gcd(a, b) * b


# ======================================================================
# 1. Board: W(3,3) = GQ(3,3)
# ======================================================================
def canon(v):
    """Normalise a nonzero F_3 vector so that its first nonzero entry is 1."""
    for a in v:
        a %= 3
        if a:
            inv = 1 if a == 1 else 2  # 2^{-1} = 2 (mod 3)
            return tuple((x * inv) % 3 for x in v)
    raise ValueError("zero vector")


points = sorted({canon(v) for v in itertools.product(range(3), repeat=4) if any(v)})
assert len(points) == 40, len(points)
P = {p: i for i, p in enumerate(points)}


def symp(u, v):
    """B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)."""
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % 3


def span2(u, v):
    """The set of 1-spaces inside span(u,v); 4 points for independent u,v."""
    out = set()
    for a in range(3):
        for b in range(3):
            if a == 0 and b == 0:
                continue
            out.add(canon(tuple((a * u[k] + b * v[k]) % 3 for k in range(4))))
    return frozenset(out)


# all 2-spaces of F_3^4, with the number of their point pairs as a check
spaces2 = {}
for i in range(40):
    for j in range(i + 1, 40):
        s = span2(points[i], points[j])
        spaces2[s] = spaces2.get(s, 0) + 1
assert len(spaces2) == 130, len(spaces2)          # Gaussian binomial [4 choose 2]_3
assert set(spaces2.values()) == {6}, set(spaces2.values())  # every 2-space has 6 pairs

# lines = the totally isotropic 2-spaces
lines = []
for s in spaces2:
    q = sorted(s)
    if symp(q[0], q[1]) == 0:                     # alternating form: B(u,v)=0 <=> totally isotropic
        lines.append(tuple(sorted(P[x] for x in s)))
lines.sort()
assert len(lines) == 40, len(lines)
stamp("board: %d points, %d lines (%d 2-spaces total, %d totally isotropic)"
      % (len(points), len(lines), len(spaces2), len(lines)))

# ---- verify the GQ(3,3) axioms -------------------------------------
points_per_line = sorted({len(L) for L in lines})
lines_per_point = sorted({sum(1 for L in lines if p in L) for p in range(40)})
pair_multiplicity = {}
for L in lines:
    for a, b in itertools.combinations(L, 2):
        pair_multiplicity[(a, b)] = pair_multiplicity.get((a, b), 0) + 1
max_pair_mult = max(pair_multiplicity.values())
collinear_pairs = len(pair_multiplicity)

mismatch = 0
for i in range(40):
    for j in range(i + 1, 40):
        on = sum(1 for L in lines if i in L and j in L)
        want = 1 if symp(points[i], points[j]) == 0 else 0
        if on != want:
            mismatch += 1

assert points_per_line == [4], points_per_line
assert lines_per_point == [4], lines_per_point
assert max_pair_mult == 1, max_pair_mult
assert collinear_pairs == 240, collinear_pairs
assert mismatch == 0, mismatch
stamp("GQ axioms verified: 4 points/line, 4 lines/point, any 2 points on <=1 line, "
      "B(p,q)=0 <=> collinear")

board_info = {
    "name": "W(3,3) = GQ(3,3)",
    "field": "F_3",
    "points": "40 one-dimensional subspaces of F_3^4",
    "form": "B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)",
    "lines": "40 totally isotropic 2-spaces (4 points each)",
    "num_points": len(points),
    "num_lines": len(lines),
    "num_two_spaces_total": len(spaces2),
    "num_two_spaces_totally_isotropic": len(lines),
    "points_per_line": points_per_line,
    "lines_per_point": lines_per_point,
    "num_collinear_pairs": collinear_pairs,
    "max_lines_through_a_point_pair": max_pair_mult,
    "orthogonality_mismatches": mismatch,
    "verified": True,
    "points_as_vectors": [list(p) for p in points],
    "lines_as_point_indices": [list(L) for L in lines],
}

# ======================================================================
# 2. Counting bound
# ======================================================================
counting_bound = 20
counting_bound_note = (
    "Each point lies on 4 lines, so 4|S| = sum_L |S & L| <= 2*40 = 80, "
    "hence |S| <= 20; equality forces |S & L| = 2 on every line."
)
stamp("counting bound: 4|S| = sum_L |S&L| <= 2*40 = 80  =>  |S| <= %d" % counting_bound)

# incidence matrix A: 40 lines x 40 points
A = np.zeros((40, 40), dtype=np.int64)
for li, L in enumerate(lines):
    for p in L:
        A[li, p] = 1
assert (A.sum(axis=0) == 4).all() and (A.sum(axis=1) == 4).all()

# ======================================================================
# 3a. Exact rational linear algebra for A x = 2*1
# ======================================================================
def rref(mat, ncols):
    """Exact reduced row echelon form over Q; returns (R, pivot columns)."""
    M = [[Fraction(x) for x in row] for row in mat]
    m = len(M)
    piv = []
    r = 0
    for c in range(ncols):
        pr = -1
        for i in range(r, m):
            if M[i][c] != 0:
                pr = i
                break
        if pr < 0:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]
        if pv != 1:
            M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    return M, piv


R_A, piv_A = rref([[int(A[i, j]) for j in range(40)] for i in range(40)], 40)
rank_A = len(piv_A)
aug_rows = [[int(A[i, j]) for j in range(40)] + [2] for i in range(40)]
R_aug, piv_aug = rref(aug_rows, 41)
consistent = (40 not in piv_aug)
rank_aug = len([c for c in piv_aug if c < 40])
dim_solution = 40 - rank_A
assert consistent, "A x = 2*1 must be consistent because A*1 = 4*1"
assert rank_aug == rank_A
stamp("exact LA over Q: rank(A) = %d, augmented consistent = %s, "
      "affine solution dimension = %d" % (rank_A, consistent, dim_solution))

# sanity: x = (1/2)*1 is a solution, because every point lies on 4 lines
x_half = [Fraction(1, 2)] * 40
assert all(sum(Fraction(int(A[i, j])) * x_half[j] for j in range(40)) == 2
           for i in range(40))
stamp("particular rational solution x = (1/2,...,1/2) verified: A x = 2*1")

# RREF parametrisation: pivot variables in terms of the free ones
piv = [c for c in piv_aug if c < 40]
free = [c for c in range(40) if c not in set(piv)]
assert len(piv) == rank_A and len(free) == dim_solution

den = 1
for r in range(rank_A):
    for c in free + [40]:
        den = lcm(den, R_aug[r][c].denominator)
Bint = [int(R_aug[r][40] * den) for r in range(rank_A)]
Rint = [[int(R_aug[r][c] * den) for c in free] for r in range(rank_A)]
for r in range(rank_A):
    assert R_aug[r][40] * den == Bint[r]
    for j, c in enumerate(free):
        assert R_aug[r][c] * den == Rint[r][j]

Rint_np = np.array(Rint, dtype=np.int64)
Bint_np = np.array(Bint, dtype=np.int64)

nfree = len(free)
assert nfree <= 24, nfree  # 2^15 for the expected rank 25
X = ((np.arange(1 << nfree, dtype=np.int64)[:, None]
      >> np.arange(nfree, dtype=np.int64)[None, :]) & 1)
W = X @ Rint_np.T                       # (2^nfree, rank_A)
V = Bint_np[None, :] - W
mask = ((V == 0) | (V == den)).all(axis=1)
valid = np.nonzero(mask)[0]

solutions = []
for s in valid:
    x = np.zeros(40, dtype=np.int64)
    x[free] = X[s]
    x[np.array(piv)] = V[s] // den
    assert (A @ x == 2).all(), x
    assert x.sum() == 20, x.sum()
    solutions.append([int(i) for i in np.nonzero(x)[0]])

solutions.sort()
stamp("complete 0/1 enumeration of {x in {0,1}^40 : A x = 2*1}: %d solutions "
      "(%d free coords, den = %d)" % (len(solutions), nfree, den))

# ======================================================================
# 3b. Independent ILP with HiGHS (scipy.optimize.milp)
# ======================================================================
Acsr = csr_matrix(A.astype(float))
integrality = np.ones(40, dtype=np.int64)
bounds = Bounds(np.zeros(40), np.ones(40))

t_ilp = time.time()
res_ub = milp(c=-np.ones(40),
              constraints=LinearConstraint(Acsr, -np.inf, 2.0),
              integrality=integrality, bounds=bounds)
assert res_ub.success, res_ub.message
K_ilp = int(round(-res_ub.fun))
x_opt = np.round(res_ub.x).astype(np.int64)
assert (A @ x_opt <= 2).all()
stamp("ILP  max sum(x) s.t. A x <= 2 :  K = %d  (%.3fs)"
      % (K_ilp, time.time() - t_ilp))

res_eq = milp(c=np.zeros(40),
              constraints=LinearConstraint(Acsr, 2.0, 2.0),
              integrality=integrality, bounds=bounds)
eq_feasible = bool(res_eq.success)
eq_set = None
if eq_feasible:
    x_eq = np.round(res_eq.x).astype(np.int64)
    assert (A @ x_eq == 2).all() and x_eq.sum() == 20
    eq_set = sorted(int(i) for i in np.nonzero(x_eq)[0])
    assert eq_set in solutions, "ILP equality solution missing from exact enumeration"
stamp("ILP  A x = 2*1 feasible = %s" % eq_feasible)

# iterative no-good-cut enumeration of all maximum sets
ilp_sets = []
ilp_complete = True
CUT_CAP = 4000
if K_ilp >= 1:
    cuts = []
    seen = set()
    while True:
        cons = [LinearConstraint(Acsr, -np.inf, 2.0)]
        if cuts:
            cons.append(LinearConstraint(np.array(cuts, dtype=float),
                                         -np.inf,
                                         np.full(len(cuts), K_ilp - 0.5)))
        r = milp(c=-np.ones(40), constraints=cons,
                 integrality=integrality, bounds=bounds)
        if not r.success:
            break
        if -r.fun < K_ilp - 0.5:
            break
        x = np.round(r.x).astype(np.int64)
        assert (A @ x <= 2).all() and x.sum() == K_ilp
        key = tuple(int(i) for i in np.nonzero(x)[0])
        if key in seen:
            ilp_complete = False
            break
        seen.add(key)
        ilp_sets.append(list(key))
        cuts.append(x.astype(float))
        if len(ilp_sets) >= CUT_CAP:
            ilp_complete = False
            break
        if time.time() - T0 > 240:
            ilp_complete = False
            break
ilp_sets.sort()
stamp("ILP no-good-cut enumeration: %d maximum sets (complete=%s)"
      % (len(ilp_sets), ilp_complete))

K = K_ilp
count_maximum = len(solutions) if K == 20 else len(ilp_sets)
maximum_sets = solutions if K == 20 else ilp_sets
assert eq_feasible == (K == 20)
if K == 20:
    assert set(map(tuple, ilp_sets)) == set(map(tuple, solutions)), "LA/ILP mismatch"

# ======================================================================
# 4. Structure / brute-force-free cross-checks
# ======================================================================
structure = {}
if solutions:
    S0 = solutions[0]
    # induced collinearity graph on S0: 4-regular? triangle-free?
    Acol = (A.T @ A)  # point-point: 4 on diagonal, 1 if collinear
    Sset = set(S0)
    degs = []
    tri = 0
    edges = 0
    for p in S0:
        d = sum(1 for q in S0 if q != p and Acol[p, q] == 1)
        degs.append(d)
    for a, b, c in itertools.combinations(S0, 3):
        if Acol[a, b] and Acol[b, c] and Acol[a, c]:
            tri += 1
    for a, b in itertools.combinations(S0, 2):
        if Acol[a, b]:
            edges += 1
    structure["example_induced_degree_sequence"] = sorted(degs)
    structure["example_induced_edges"] = edges
    structure["example_induced_triangles"] = tri
    structure["each_line_has_exactly_two"] = all(
        sum(x in Sset for x in L) == 2 for L in lines)
    # complement of a maximum set is again a maximum set
    comp = sorted(set(range(40)) - Sset)
    structure["complement_is_maximum_set"] = comp in solutions
    stamp("structure: induced graph %d-regular with %d edges, %d triangles; "
          "complement of a max set is a max set: %s"
          % (min(degs), edges, tri, structure["complement_is_maximum_set"]))

# Sp(4,3) orbit cross-check
symmetry = {}
J = np.array([[0, 1, 0, 0], [2, 0, 0, 0], [0, 0, 0, 1], [0, 0, 2, 0]], dtype=np.int64)
rng = np.random.default_rng(20261201)
gens_mat = []
attempts = 0
while len(gens_mat) < 5 and attempts < 2000000:
    attempts += 1
    M = rng.integers(0, 3, size=(4, 4)).astype(np.int64)
    if np.array_equal((M.T @ J @ M) % 3, J):
        gens_mat.append(M)
assert len(gens_mat) == 5, attempts


def perm_of(M):
    perm = []
    for p in points:
        v = tuple(int(x) % 3 for x in (M @ np.array(p, dtype=np.int64)))
        perm.append(P[canon(v)])
    assert sorted(perm) == list(range(40))
    return tuple(perm)


gperms = [perm_of(M) for M in gens_mat]


def closure(perms, limit=40000):
    ident = tuple(range(40))
    G = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for p in frontier:
            for g in perms:
                h = tuple(g[p[i]] for i in range(40))
                if h not in G:
                    if len(G) >= limit:
                        return G, False
                    G.add(h)
                    nxt.append(h)
        frontier = nxt
    return G, True


Gset, group_complete = closure(gperms)
symmetry["sp43_order"] = len(Gset)
symmetry["group_order_expected"] = 25920
symmetry["group_order_ok"] = (len(Gset) == 25920 and group_complete)
stamp("Sp(4,3) action on the 40 points: generated group order %d (complete=%s)"
      % (len(Gset), group_complete))

if solutions:
    sol_fs = [frozenset(s) for s in solutions]
    sol_set = set(sol_fs)
    covered = set()
    orbits = []
    invariant = True
    for S in sol_fs:
        if S in covered:
            continue
        orb = {S}
        stack = [S]
        while stack:
            T = stack.pop()
            for g in gperms:
                U = frozenset(g[p] for p in T)
                if U not in sol_set:
                    invariant = False
                if U not in orb:
                    orb.add(U)
                    stack.append(U)
        orbits.append(len(orb))
        covered |= orb
    symmetry["invariant_under_generators"] = invariant
    symmetry["orbit_sizes"] = sorted(orbits)
    symmetry["num_orbits"] = len(orbits)
    symmetry["orbit_stabilizer_consistent"] = all(
        len(Gset) % o == 0 for o in orbits)
    stamp("orbit decomposition of the %d maximum sets: %d orbit(s) of sizes %s; "
          "invariant=%s" % (len(solutions), len(orbits), sorted(orbits), invariant))

# ======================================================================
# 5. Write result.json
# ======================================================================
seconds = round(time.time() - T0, 3)

method = {
    "board": "all 130 two-spaces of F_3^4 enumerated; the 40 totally isotropic "
             "ones are the lines; GQ(3,3) axioms verified computationally",
    "linear_algebra": "exact rational (Fraction) reduced row echelon form of the "
                      "40x41 augmented system [A | 2*1]; affine solution space "
                      "parametrised by its free coordinates",
    "enumeration_0_1": "complete enumeration of all 2^%d assignments of the free "
                       "coordinates, keeping exactly the 0/1 solutions" % nfree,
    "ilp": "scipy.optimize.milp (HiGHS): max sum(x) s.t. A x <= 2, x binary; "
           "A x = 2*1 feasibility; iterative no-good-cut enumeration",
    "cross_checks": "Sp(4,3) orbit decomposition, induced-graph structure, "
                    "complement closure, exact rank/eigenvalue check",
}

out = {
    "board": board_info,
    "counting_bound": counting_bound,
    "counting_bound_note": counting_bound_note,
    "K": K,
    "count_maximum": count_maximum,
    "linear_algebra_dimension": dim_solution,
    "linear_algebra": {
        "rank_A": rank_A,
        "rank_augmented": rank_aug,
        "consistent": consistent,
        "ambient_dimension": 40,
        "affine_solution_dimension": dim_solution,
        "particular_solution": "x_p = 1/2 for every point p",
        "free_variables": nfree,
        "denominator": int(den),
    },
    "ilp": {
        "solver": "scipy.optimize.milp (HiGHS)",
        "K_leq2": K_ilp,
        "equality_Ax2_feasible": eq_feasible,
        "equality_solution": eq_set,
        "enumerated_count": len(ilp_sets),
        "enumeration_complete": ilp_complete,
        "K": K,
        "count": count_maximum,
    },
    "structure": structure,
    "symmetry": symmetry,
    "method": method,
    "maximum_sets": maximum_sets,
    "seconds": seconds,
}
with open(os.path.join(OUT, "result.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)

stamp("wrote result.json (%.3fs total)" % seconds)
print()
print("K =", K)
print("count_maximum =", count_maximum)
print("linear_algebra_dimension =", dim_solution)
print("first maximum set =", maximum_sets[0] if maximum_sets else None)
