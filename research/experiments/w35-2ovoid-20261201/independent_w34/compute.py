"""Production run: W(3,4) constant-intersection spectrum.

Builds the board, verifies it, computes exact ranks / spectrum, enumerates
constant-m sets for m=0..5 by DFS with unit propagation, and writes result.json.
"""
import sys
import json
import time
from collections import Counter, deque

sys.path.insert(0, ".")
import w34lib as W
import numpy as np
import sympy

OUT = "result.json"
t_start = time.time()
stage = {}


def one(x):
    return x[0] if isinstance(x, list) and len(x) == 1 else x


# ------------------------------------------------------------------ board
t = time.time()
bd = W.build_board()
ver = W.verify_board(bd)
stage["board_build_and_verify"] = round(time.time() - t, 4)

n = len(bd["points"])
NL = len(bd["lines"])
A = bd["adj"]
N = W.incidence_matrix(bd)

# ------------------------------------------------------------ exact ranks
t = time.time()
rank_N = W.rank_q_bareiss(N)
rank_A3 = W.rank_q_bareiss(W.mat_sub_scalar(A, 3))
rank_A5 = W.rank_q_bareiss(W.mat_add_scalar(A, 5))
rank_A20 = W.rank_q_bareiss(W.mat_sub_scalar(A, 20))
stage["exact_ranks_bareiss"] = round(time.time() - t, 4)

# ------------------------------------------------------ modular cross-checks
t = time.time()
mod_ranks = {}
for p in (1000000007, 998244353):
    mod_ranks[str(p)] = {
        "incidence_N": W.rank_mod_p(N, p),
        "A_minus_3I": W.rank_mod_p(W.mat_sub_scalar(A, 3), p),
        "A_plus_5I": W.rank_mod_p(W.mat_add_scalar(A, 5), p),
        "A_minus_20I": W.rank_mod_p(W.mat_sub_scalar(A, 20), p),
    }
stage["modular_ranks"] = round(time.time() - t, 4)

# ------------------------------------- sympy exact cross-check (cheap cases)
t = time.time()
sympy_ranks = {
    "incidence_N": int(sympy.Matrix(N).rank()),
    "A_minus_3I": int(sympy.Matrix(W.mat_sub_scalar(A, 3)).rank()),
}
stage["sympy_ranks_N_and_A_minus_3I"] = round(time.time() - t, 4)

# -------------------------------------------------------- structural checks
t = time.time()
checks = {}
NNT = [[sum(N[i][k] * N[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
checks["NNt_equals_A_plus_5I"] = (NNT == W.mat_add_scalar(A, 5))
checks["A_row_sums_20"] = all(sum(A[i]) == 20 for i in range(n))
P = W.mat_mul(W.mat_sub_scalar(A, 20),
              W.mat_mul(W.mat_sub_scalar(A, 3), W.mat_add_scalar(A, 5)))
checks["minimal_polynomial_divides"] = all(x == 0 for row in P for x in row)
seen = [False] * n
seen[0] = True
dq = deque([0])
cnt = 1
while dq:
    u = dq.popleft()
    for v in range(n):
        if A[u][v] and not seen[v]:
            seen[v] = True
            cnt += 1
            dq.append(v)
checks["collinearity_graph_connected"] = (cnt == n)
stage["structural_identities"] = round(time.time() - t, 4)

# ------------------------------------------------------ approximate spectrum
t = time.time()
ev = np.linalg.eigvalsh(np.array(A, dtype=float))
spec_np = {str(k): int(v) for k, v in sorted(Counter(round(float(x), 6) for x in ev).items())}
stage["numpy_spectrum"] = round(time.time() - t, 4)

# --------------------------------------------------------------- searches
t = time.time()
caps = {0: 30.0, 1: 120.0, 2: 120.0, 3: 120.0, 4: 120.0, 5: 30.0}
searches = {}
for m in range(6):
    searches[m] = W.constant_sets(m, bd, cap=caps[m], example_limit=1)
stage["dfs_all_m"] = round(time.time() - t, 4)

# ------------------------------------------------ fix-point cross-checks
t = time.time()
fix1 = W.constant_sets(1, bd, cap=60.0, fix_point=0)
fix2 = W.constant_sets(2, bd, cap=60.0, fix_point=0)
stage["fix_point_checks"] = round(time.time() - t, 4)

# -------------------------------------------------------------- per-m data
per_m = {}
for m in range(6):
    res = searches[m]
    ex = list(res["examples"][0]) if res["examples"] else []
    hist = W.intersection_histogram(ex, bd)
    per_m[str(m)] = {
        "m": m,
        "found": res["count"] > 0,
        "count_or_bound": (res["count"] if res["complete"]
                           else ">=%d (time-capped at %ss)" % (res["count"], caps[m])),
        "count": res["count"],
        "complete": res["complete"],
        "size": len(ex),
        "expected_size_17m": 17 * m,
        "size_ok": len(ex) == 17 * m,
        "example": ex,
        "histogram": hist,
        "histogram_constant": hist[m] == 85 and sum(hist) == 85,
        "constant_verified": W.is_constant(ex, m, bd),
        "nodes": res["nodes"],
        "seconds": round(res["seconds"], 2),
    }

# ------------------------------------------------------ complement symmetry
comps = {}
for m in range(6):
    S = set(per_m[str(m)]["example"])
    c = sorted(set(range(n)) - S)
    comps[str(m)] = {
        "complement_size": len(c),
        "complement_histogram": W.intersection_histogram(c, bd),
        "complement_is_constant_5_minus_m": W.is_constant(c, 5 - m, bd),
    }
counts = {str(m): searches[m]["count"] for m in range(6)}
count_symmetry = {
    "counts": counts,
    "m0_eq_m5": counts["0"] == counts["5"],
    "m1_eq_m4": counts["1"] == counts["4"],
    "m2_eq_m3": counts["2"] == counts["3"],
    "all_pairs_match": (counts["0"] == counts["5"]
                        and counts["1"] == counts["4"]
                        and counts["2"] == counts["3"]),
}
fix_checks = {
    "m1_fix_point_0": {
        "count_containing_point_0": fix1["count"],
        "complete": fix1["complete"],
        "total_by_point_transitivity": 5 * fix1["count"],
        "full_count": counts["1"],
        "matches": 5 * fix1["count"] == counts["1"],
    },
    "m2_fix_point_0": {
        "count_containing_point_0": fix2["count"],
        "complete": fix2["complete"],
        "total_by_point_transitivity": 85 * fix2["count"] // 34,
        "formula": "85 * n0 / 34",
        "full_count": counts["2"],
        "matches": 85 * fix2["count"] == 34 * counts["2"],
    },
}

total_seconds = time.time() - t_start

# ------------------------------------------------------------- result.json
result = {
    "model": {
        "field": "GF(4) = GF(2)[a]/(a^2+a+1); elements 0,1,a,a+1 encoded 0..3; addition XOR; -1=+1",
        "points": "85 one-dimensional subspaces of GF(4)^4 (normalized representatives)",
        "form": "B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 = x0*y1 + x1*y0 + x2*y3 + x3*y2 (char 2)",
        "lines": "85 totally isotropic 2-spaces (5 points each)",
        "adjacency": "two distinct points adjacent iff B(x,y)=0 (collinear)",
    },
    "board": {
        "n_points": ver["n_points"],
        "n_lines": ver["n_lines"],
        "points_per_line": one(ver["line_sizes"]),
        "lines_per_point": one(ver["point_degrees"]),
        "total_incidences": ver["total_incidences"],
        "pairs_on_at_most_one_line": ver["pairs_on_at_most_one_line"],
        "pairs_on_exactly_one_line": ver["pairs_on_exactly_one_line"],
        "max_line_intersection": ver["max_line_intersection"],
        "total_2spaces_in_PG_3_4": ver["total_2spaces"],
        "nonisotropic_2spaces": ver["nonisotropic_2spaces"],
        "all_line_pairs_isotropic": ver["all_line_pairs_isotropic"],
        "gram_alternating": ver["gram_alternating"],
        "gram_symmetric": ver["gram_symmetric"],
        "orthogonality_degrees": one(ver["orthogonality_degrees"]),
        "srg": {"v": n, "k": one(ver["srg_k"]),
                "lambda": one(ver["srg_lambda"]), "mu": one(ver["srg_mu"])},
        "point_representatives": [list(p) for p in bd["points"]],
        "lines": [list(L) for L in bd["lines"]],
        "verification": ver,
    },
    "rank_A": rank_N,
    "corank": n - rank_N,
    "eigenvalue_minus5_multiplicity": n - rank_A5,
    "ranks": {
        "incidence_N": {"rank": rank_N, "nullity": n - rank_N},
        "adjacency_A_minus_3I": {"rank": rank_A3, "nullity": n - rank_A3},
        "adjacency_A_plus_5I": {"rank": rank_A5, "nullity": n - rank_A5},
        "adjacency_A_minus_20I": {"rank": rank_A20, "nullity": n - rank_A20},
    },
    "adjacency_spectrum": {"20": 1, "3": n - rank_A3, "-5": n - rank_A5},
    "spectrum_numpy_check": spec_np,
    "rank_cross_checks": {
        "bareiss_exact": {"incidence_N": rank_N, "A_minus_3I": rank_A3,
                          "A_plus_5I": rank_A5, "A_minus_20I": rank_A20},
        "sympy_exact": sympy_ranks,
        "mod_p_lower_bounds": mod_ranks,
        "upper_bound_chain_for_A_plus_5I": "rank_Q(A+5I) = rank_Q(N N^T) <= rank_Q(N) = 51",
    },
    "structural_checks": checks,
    "per_m": per_m,
    "complement_symmetry": {
        "pairing": "m <-> 5-m",
        "counts": counts,
        "checks": count_symmetry,
        "examples": comps,
    },
    "fix_point_checks": fix_checks,
    "search_method": {
        "algorithm": ("DFS with unit propagation on line counts; branch on a line minimizing "
                      "C(#free, m-#ones); try every combination of the required free points; "
                      "propagate forced 0/1 assignments"),
        "caps_seconds": {str(m): caps[m] for m in caps},
        "all_searches_complete": all(searches[m]["complete"] for m in range(6)),
        "counting": "complete DFS partitions the solution space, so counts are exact numbers of sets",
    },
    "all_m_1_to_4_nonempty": all(searches[m]["count"] > 0 for m in (1, 2, 3, 4)),
    "seconds_breakdown": stage,
    "seconds": round(total_seconds, 2),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2)

print("wrote", OUT, "total seconds:", round(total_seconds, 2), flush=True)
print("stage breakdown:", json.dumps(stage, indent=0), flush=True)
for m in range(6):
    d = per_m[str(m)]
    print("m=%d found=%s count=%s complete=%s size=%d hist=%s" % (
        m, d["found"], d["count_or_bound"], d["complete"], d["size"], d["histogram"]), flush=True)
print("complement counts match:", count_symmetry["all_pairs_match"], flush=True)
print("m1_fix:", fix_checks["m1_fix_point_0"], flush=True)
print("m2_fix:", fix_checks["m2_fix_point_0"], flush=True)
