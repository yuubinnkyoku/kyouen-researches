#!/usr/bin/env python3
"""Independent construction/verification of a hemisystem of W(3,5) = GQ(5,5).

Board:
  points = 1-dimensional subspaces of F_5^4 with B(x,y) = x0*y1 - x1*y0
           + x2*y3 - x3*y2 (mod 5), 156 of them;
  lines  = totally isotropic 2-spaces, each with 6 points; 156 of them.

A hemisystem is a set S of 78 points meeting every line in exactly 3 points.

Method (exact, two stages):
  1. symmetry reduction: pick a random element h in Sp(4,5) of order 13.
     h has no fixed point/line, so it splits the 156 points into 12 orbits
     of size 13 and the 156 lines into 12 orbits of size 13.  A union of
     6 point orbits (78 points) satisfies the hemisystem condition iff for
     one representative line of every line orbit the intersection is 3;
     exhaust over all C(12,6) = 924 orbit selections.
  2. if stage 1 finds nothing, fall back to an exact mixed-integer program
     (SciPy/HiGHS) on the full 156x156 incidence matrix: A x = 3, x in {0,1}^156.
  The candidate is then verified by direct counting on all 156 lines.
"""

import itertools
import json
import random
import time
from pathlib import Path

import numpy as np

P = 5
J = np.array([[0, 1, 0, 0],
              [-1, 0, 0, 0],
              [0, 0, 0, 1],
              [0, 0, -1, 0]], dtype=np.int64)
I4 = np.eye(4, dtype=np.int64)

t_start = time.time()
OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------- basic board
def norm(v):
    """Canonical representative of a nonzero 1-space: first nonzero entry = 1."""
    v = tuple(int(x) % P for x in v)
    for i in range(4):
        if v[i]:
            inv = pow(v[i], -1, P)
            return tuple((x * inv) % P for x in v)
    raise ValueError("zero vector")


def B(x, y):
    x = [int(t) for t in x]
    y = [int(t) for t in y]
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


all_vecs = [v for v in itertools.product(range(P), repeat=4) if any(v)]
points = sorted({norm(v) for v in all_vecs})
assert len(points) == 156, len(points)
pidx = {v: i for i, v in enumerate(points)}
PY = np.array(points, dtype=np.int64)


def build_lines():
    lineset = set()
    for i in range(156):
        ui = PY[i]
        for j in range(i + 1, 156):
            uj = PY[j]
            if B(ui, uj) != 0:
                continue
            span = set()
            for a in range(P):
                for b in range(P):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * int(ui[k]) + b * int(uj[k])) % P for k in range(4))
                    span.add(pidx[norm(w)])
            assert len(span) == 6, len(span)
            lineset.add(frozenset(span))
    lines = [tuple(sorted(s)) for s in lineset]
    lines.sort()
    return lines


lines = build_lines()
line_idx = {frozenset(L): i for i, L in enumerate(lines)}
assert len(lines) == 156, len(lines)

Ainc = np.zeros((156, 156), dtype=np.int64)
for li, L in enumerate(lines):
    for p in L:
        Ainc[li, p] = 1

# ---------------------------------------------------------------- board check
pts_per_line = Ainc.sum(axis=1)
lines_per_pt = Ainc.sum(axis=0)
G = Ainc.T @ Ainc                # G[p,q] = # common lines (6 on diagonal)

pair_count = {}
for L in lines:
    for a, b in itertools.combinations(L, 2):
        pair_count[(a, b)] = pair_count.get((a, b), 0) + 1
max_common = max(pair_count.values())
collinear_pairs = len(pair_count)
adj = G - 6 * np.eye(156, dtype=np.int64)
neighbours = adj.sum(axis=1)

G2 = adj @ adj                  # (G^2)[i,j] = # common neighbourhood members
lam = {int(G2[i, j]) for i in range(156) for j in range(156)
       if i != j and adj[i, j]}
mu = {int(G2[i, j]) for i in range(156) for j in range(156)
      if i != j and not adj[i, j]}

board = {
    "definition": ("W(3,5)=GQ(5,5); points = 1D subspaces of F_5^4, "
                   "B(x,y)=x0y1-x1y0+x2y3-x3y2 mod 5; "
                   "lines = totally isotropic 2-spaces"),
    "points": int(len(points)),
    "lines": int(len(lines)),
    "points_per_line_min": int(pts_per_line.min()),
    "points_per_line_max": int(pts_per_line.max()),
    "lines_per_point_min": int(lines_per_pt.min()),
    "lines_per_point_max": int(lines_per_pt.max()),
    "max_lines_through_point_pair": int(max_common),
    "collinear_pairs": int(collinear_pairs),
    "point_pairs_total": int(156 * 155 // 2),
    "collinear_points_per_point": int(neighbours[0]),
    "srg_parameters": [156, int(neighbours[0]), int(list(lam)[0]), int(list(mu)[0])],
    "point_order": ("points sorted lexicographically as normalized 4-tuples "
                    "(first nonzero coordinate = 1)"),
}

print("=" * 74)
print("BOARD VERIFICATION TABLE  --  W(3,5) = GQ(5,5)")
print("=" * 74)
rows = [
    ("points (1D subspaces of F_5^4)", 156),
    ("lines (totally isotropic 2-spaces)", 156),
    ("points per line (min,max)", (int(pts_per_line.min()), int(pts_per_line.max()))),
    ("lines per point (min,max)", (int(lines_per_pt.min()), int(lines_per_pt.max()))),
    ("max #lines through a pair of distinct points", int(max_common)),
    ("collinear point pairs", int(collinear_pairs)),
    ("total point pairs C(156,2)", 156 * 155 // 2),
    ("points collinear with a given point", int(neighbours[0])),
    ("point graph lambda (collinear pairs)", int(list(lam)[0])),
    ("point graph mu (non-collinear pairs)", int(list(mu)[0])),
    ("SRG parameters (v,k,lambda,mu)", board["srg_parameters"]),
]
for name, val in rows:
    print(f"  {name:<48s} {val}")
print("  (each point is on 6 lines x 5 other points per line = 30 collinear points;")
print("   156*30/2 = 2340 collinear pairs = 156 lines * C(6,2) = 2340)")
print("=" * 74)


# ------------------------------------------------------- symplectic symmetries
def rank5(rows_):
    rows_ = [[int(x) % P for x in r] for r in rows_]
    r = 0
    for c in range(4):
        piv = None
        for i in range(r, len(rows_)):
            if rows_[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows_[r], rows_[piv] = rows_[piv], rows_[r]
        inv = pow(rows_[r][c], -1, P)
        rows_[r] = [(x * inv) % P for x in rows_[r]]
        for i in range(len(rows_)):
            if i != r and rows_[i][c]:
                f = rows_[i][c]
                rows_[i] = [(rows_[i][k] - f * rows_[r][k]) % P for k in range(4)]
        r += 1
    return r


def rand_symplectic(rng):
    """Random matrix H with H^T J H = J (H in Sp(4,5)), via a symplectic basis."""
    while True:
        u = tuple(rng.randrange(P) for _ in range(4))
        if any(u):
            break
    cand = [v for v in all_vecs if B(u, v)]
    v = cand[rng.randrange(len(cand))]
    s = pow(B(u, v), -1, P)
    v = tuple((s * x) % P for x in v)
    cand_w = [w for w in all_vecs
              if rank5([u, v, w]) == 3 and B(u, w) == 0 and B(v, w) == 0]
    w = cand_w[rng.randrange(len(cand_w))]
    cand_z = [z for z in all_vecs
              if B(u, z) == 0 and B(v, z) == 0 and B(w, z) == 1]
    z = cand_z[rng.randrange(len(cand_z))]
    H = np.array([u, v, w, z], dtype=np.int64).T % P
    assert np.array_equal((H.T @ J @ H) % P, J % P)
    return H


def mat_pow_mod(M, e):
    R = I4.copy()
    M = M % P
    while e:
        if e & 1:
            R = (R @ M) % P
        M = (M @ M) % P
        e >>= 1
    return R


def point_perm(H):
    img = (PY @ H.T) % P
    return [pidx[norm(img[i])] for i in range(156)]


def line_perm(H):
    pp = point_perm(H)
    return [line_idx[frozenset(pp[p] for p in L)] for L in lines]


def cycles(perm):
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if seen[i]:
            continue
        c = []
        j = i
        while not seen[j]:
            seen[j] = True
            c.append(j)
            j = perm[j]
        out.append(c)
    return out


def find_order13(rng, limit=2000):
    for _ in range(limit):
        H = rand_symplectic(rng)
        if np.array_equal(mat_pow_mod(H, 13), I4) and \
           not np.array_equal(H % P, I4):
            return H
    return None


# ------------------------------------------------- stage 1: order-13 reduction
def orbit_search(H):
    pp = point_perm(H)
    lp = line_perm(H)
    pc = cycles(pp)
    lc = cycles(lp)
    if len(pc) != 12 or len(lc) != 12:
        return None
    if any(len(c) != 13 for c in pc + lc):
        return None
    pof = {}
    for oi, c in enumerate(pc):
        for p in c:
            pof[p] = oi
    reps = [c[0] for c in lc]
    # M[j][i] = #points of representative line j lying in point orbit i
    M = [[0] * 12 for _ in range(12)]
    for j, l in enumerate(reps):
        for p in lines[l]:
            M[j][pof[p]] += 1
    sols = []
    for T in itertools.combinations(range(12), 6):
        if all(sum(M[j][i] for i in T) == 3 for j in range(12)):
            sols.append(sorted(p for i in T for p in pc[i]))
            if len(sols) >= 2:
                break
    return sols


def verify(S):
    Sset = set(S)
    hist = {}
    for L in lines:
        k = sum(1 for p in L if p in Sset)
        hist[k] = hist.get(k, 0) + 1
    return hist


sols = []
method = ""
h_used = None
t_solve0 = time.time()
tried = 0
rng = random.Random(20261201)
while tried < 24 and not sols:
    H = find_order13(rng)
    if H is None:
        break
    tried += 1
    got = orbit_search(H)
    if got:
        sols = got
        h_used = H
        break

if sols:
    method = ("exact symmetry reduction: random order-13 element h in Sp(4,5) "
              "splits the 156 points and the 156 lines into 12 orbits of size 13; "
              "exhaustive search over all C(12,6)=924 unions of 6 point orbits "
              "against the 12 line-orbit representatives; candidate verified by "
              "direct counting on every line")
else:
    from scipy.optimize import milp, LinearConstraint, Bounds
    rng2 = np.random.default_rng(20261201)
    c = rng2.normal(size=156) * 1e-3
    res = milp(c,
               constraints=LinearConstraint(Ainc, 3, 3),
               integrality=np.ones(156),
               bounds=Bounds(0, 1),
               options={"time_limit": 240.0, "mip_rel_gap": 0.0, "presolve": True})
    method = ("exact mixed-integer program (SciPy/HiGHS): 156 binary variables, "
              "156 incidence equalities A x = 3, x in {0,1}^156; stage-1 "
              "order-13 symmetry reduction over random order-13 elements of "
              "Sp(4,5) found no invariant solution; the MILP solution was then "
              "verified by direct counting on all 156 lines")
    if res.success and res.x is not None:
        S = [i for i in range(156) if round(float(res.x[i])) == 1]
        if len(S) == 78:
            sols = [sorted(S)]

t_solve = time.time() - t_solve0

found = bool(sols) and verify(sols[0]) == {3: 156}
S = sols[0] if sols else None
hist = verify(S) if S else {}

if found:
    print(f"\nFOUND hemisystem (tried {tried} order-13 element(s)).")
    print(f"  size = {len(S)}")
    print(f"  line-intersection histogram: {hist}")
    print(f"  indices = {S}")
    print(f"  method = {method}")
    print(f"  solve time = {t_solve:.3f}s, total = {time.time()-t_start:.3f}s")
else:
    print("\nNo hemisystem found by the exact search.")
    print(f"  candidate histogram: {hist}")

elapsed = time.time() - t_start

result = {
    "board": board,
    "found": found,
    "size": (len(S) if S is not None else 0),
    "hemisystem": (sorted(S) if S is not None else []),
    "line_intersection_check": {str(k): int(v) for k, v in sorted(hist.items())},
    "method": method,
    "seconds": round(elapsed, 3),
    "solve_seconds": round(t_solve, 3),
    "point_order": board["point_order"],
    "order13_elements_tried": tried,
    "verification": {
        "all_lines_have_3": (hist == {3: 156}),
        "lines_checked": 156,
    },
}
if h_used is not None:
    result["symmetry_element"] = [[int(x) for x in row] for row in h_used.tolist()]

(OUT_DIR / "result.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
print(f"\nwrote {OUT_DIR / 'result.json'}")
