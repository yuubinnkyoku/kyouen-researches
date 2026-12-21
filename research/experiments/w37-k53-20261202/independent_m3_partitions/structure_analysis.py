"""Structural analysis of a hypothetical 3-ovoid S of W(3,7) against the
verified 4-part 2-ovoid partition P1..P4.  Fast version (vectorised).
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify import load_board

np_, nl_, lines = load_board(os.path.join(HERE, "board_w37.txt"))
part = json.load(open(os.path.join(HERE, "partition_2ovoids.json")))["parts"]
P = {int(k): v for k, v in part.items()}
out = {}

# ---------- incidence / collinearity linear algebra ----------
A = np.zeros((nl_, np_), dtype=np.float64)
for li, L in enumerate(lines):
    A[li, L] = 1.0
out["A_row_sums"] = sorted(set(A.sum(axis=1).astype(int).tolist()))
out["rank_A_over_Q"] = int(np.linalg.matrix_rank(A))
out["nullity_A_over_Q"] = int(np_ - out["rank_A_over_Q"])
C = A.T @ A                      # point-collinearity: 8 on diagonal, 1 if collinear
C0 = C.copy()
np.fill_diagonal(C0, 0)
out["collinearity_degree"] = sorted(set(C0.sum(axis=1).astype(int).tolist()))
w = np.linalg.eigvalsh(C)
vals, mult = np.unique(np.round(w, 6), return_counts=True)
out["collinearity_eigenvalues"] = {str(v): int(m) for v, m in zip(vals, mult)}

# ---------- coset theorem check:  A x = m*1  <=>  x - (m/8)1 in ker A ----------
one = np.ones(np_)
for i in P:
    y = np.zeros(np_); y[P[i]] = 1.0
    out[f"|A(P{i} - 1/4 * 1)|_inf"] = float(np.abs(A @ (y - 0.25 * one)).max())
out["|A * 1|_inf (all-ones is NOT in ker A)"] = float(np.abs(A @ one).max())
# a genuine 3-ovoid, if it existed, would satisfy |A x - 3*1| = 0 and hence
# x - 3/8 * 1 in ker A.  We record the dimension of that affine space.
out["affine_space_dim_for_any_m"] = out["nullity_A_over_Q"]

# ---------- per-line type classification (PROVED) ----------
import itertools
t21 = sorted(set(itertools.permutations([2, 1, 0, 0])))
t111 = sorted(set(itertools.permutations([1, 1, 1, 0])))
out["line_types"] = {"(2,1,0,0)": t21, "(1,1,1,0)": t111,
                     "total": len(t21) + len(t111)}

# ---------- exact counting identities (PROVED) ----------
# t_i = |S n P_i| (sum = 150); f_i = #{L: a_i=2} (sum = F);
# h_i = #{L: a_i=1} (sum = 1200-2F);  2 f_i + h_i = 8 t_i;  f_i + h_i <= 400
# f_i <= min(4 t_i, t_i^2/4)   [t_i^2/4: Mantel, G_i is triangle-free]
G_i_triangle_free = True   # verified in make_partition.py (triangles = 0)
out["part_graph_triangle_free"] = G_i_triangle_free


def feasible_fs(t):
    fs = []
    for f in range(0, min(400, 4 * t) + 1):
        if f > t * t / 4.0:
            break
        h = 8 * t - 2 * f
        if h < 0 or f + h > 400:
            continue
        fs.append(f)
    return fs


tab = {t: feasible_fs(t) for t in range(0, 101)}
empty = [t for t in range(0, 101) if not tab[t]]
out["t_with_no_feasible_f"] = empty
out["t_f_range"] = {str(t): [min(tab[t]), max(tab[t])] for t in (0, 25, 50, 75, 90, 95, 99, 100) if tab[t]}
# t = 100 forces f = 400, h = 0  => S superset of P_i => S \ P_i is a 50-point
# 1-ovoid (ovoid) of W(3,7); W(3,q) q odd has no ovoid (Thas) => t_i <= 99.
out["t100_reason"] = ("f_i=400,h_i=0 => S >= P_i => S\\P_i has 50 points meeting every "
                      "line exactly once = an ovoid; W(3,7) has no ovoid (Thas) => t_i<=99")

# enumerate the feasible t-vectors with sum 150 and each t_i <= 99
ok = np.array([bool(tab[t]) for t in range(101)])
cnt = 0
vecs = []
rng = range(0, 100)
for t1 in rng:
    if not ok[t1]:
        continue
    for t2 in range(0, min(99, 150 - t1) + 1):
        if not ok[t2]:
            continue
        lo = max(0, 150 - t1 - t2 - 99)
        hi = min(99, 150 - t1 - t2)
        for t3 in range(lo, hi + 1):
            t4 = 150 - t1 - t2 - t3
            if 0 <= t4 <= 99 and ok[t3] and ok[t4]:
                cnt += 1
                if len(vecs) < 8:
                    vecs.append((t1, t2, t3, t4))
out["n_feasible_t_vectors_(sum 150, each<=99)"] = cnt
out["examples"] = vecs
out["balanced_t_vectors"] = [v for v in vecs if len(set(v)) == 1]

json.dump(out, open(os.path.join(HERE, "structure_analysis.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
