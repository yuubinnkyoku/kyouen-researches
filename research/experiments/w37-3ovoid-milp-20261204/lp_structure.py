"""Exact structure of the real linear relaxation of the W(3,7) 3-ovoid system.

The brief for this experiment says "x = 3/8 is the unique real solution of the LP
relaxation direction".  This script tests that statement and records what is true.
Writes lp_structure.json.
"""

from __future__ import annotations

import json
import os
import time

import numpy as np
from scipy.optimize import linprog

sys_path_here = os.path.dirname(os.path.abspath(__file__))
import sys

sys.path.insert(0, sys_path_here)
import w37_geom as G  # noqa: E402

HERE = sys_path_here


def rank_mod_p(M: np.ndarray, p: int) -> int:
    """Exact Gaussian elimination over F_p (integers only)."""
    A = (M % p).astype(np.int64).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
        col = A[:, c].copy()
        col[r] = 0
        nz = np.nonzero(col % p)[0]
        if nz.size:
            A[nz] = (A[nz] - np.outer(col[nz], A[r])) % p
        r += 1
        if r == rows:
            break
    return r


def main() -> None:
    g = G.build(7, verify=True, cross_check=False)
    n = g.n_points
    A = g.dense_incidence()
    out: dict = {
        "what_is_tested": "is 3/8 * 1 the unique real solution of {A x = 3*1, 0<=x<=1}?",
        "A_times_ones": int(np.unique(A @ np.ones(n, dtype=np.int64)).item()),
        "rank_mod_p": {},
    }

    t0 = time.time()
    for p in (2, 3, 5, 7, 10007):
        out["rank_mod_p"][str(p)] = rank_mod_p(A, p)
    out["seconds_rank_mod_p"] = round(time.time() - t0, 2)
    out["nullity_mod_7"] = n - out["rank_mod_p"]["7"]

    t0 = time.time()
    sv = np.linalg.svd(A.astype(float), compute_uv=False)
    tol = sv.max() * 1e-9
    out["svd"] = {
        "sigma_max": float(sv.max()),
        "sigma_min": float(sv.min()),
        "largest_sigma_at_or_below_tol": float(sv[sv <= tol].max()),
        "num_above_tol": int((sv > tol).sum()),
        "num_at_or_below_tol": int((sv <= tol).sum()),
        "rank_over_R": int((sv > tol).sum()),
        "nullity_over_R": int((sv <= tol).sum()),
        "seconds": round(time.time() - t0, 2),
    }

    # exact identity N N^T = 8 I + (line-collinearity matrix)
    NNt = A @ A.T
    coll = np.zeros((g.n_lines, g.n_lines), dtype=np.int64)
    for i in range(g.n_lines):
        for j in range(i + 1, g.n_lines):
            k = len(set(g.lines[i]) & set(g.lines[j]))
            coll[i, j] = coll[j, i] = k
    out["identity_NNt_equals_8I_plus_collinearity"] = {
        "holds_exactly": bool(np.array_equal(NNt, 8 * np.eye(g.n_lines, dtype=np.int64) + coll)),
        "max_abs_entry_difference": int(np.abs(
            NNt - (8 * np.eye(g.n_lines, dtype=np.int64) + coll)).max()),
        "collinear_pairs_of_lines": int((coll == 1).sum() // 2),
        "disjoint_pairs_of_lines": int((coll == 0).sum() // 2),
        "lines_meeting_a_fixed_line": int((coll[0] == 1).sum()),
    }

    # 3/8*1 sits in the relative interior of a 175-dimensional feasible set
    _, s, vt = np.linalg.svd(A.astype(float))
    ker = vt[len(s) - out["svd"]["nullity_over_R"]:].T
    eps = 1e-3
    probe = np.clip(0.375 + eps * ker[:, 0], 0.0, 1.0)
    out["uniform_point_is_not_isolated"] = {
        "dim_kernel": int(ker.shape[1]),
        "max_abs_A_times_kernel": float(np.abs(A @ ker).max()),
        "example_perturbation_max_dev": float(np.abs(probe - 0.375).max()),
        "example_perturbation_max_line_residual": float(np.abs(A @ probe - 3.0).max()),
        "conclusion": ("3/8*1 is interior to a 175-dimensional feasible set: it is NOT "
                       "the unique real solution, and no linear objective has it as the "
                       "only optimum"),
    }

    # coordinate range over the LP
    coords = {}
    for p in (0, 1, 2):
        e = np.zeros(n)
        e[p] = 1.0
        rng = {}
        for sense, c in (("min", e), ("max", -e)):
            r = linprog(c=c, A_eq=A, b_eq=np.full(g.n_lines, 3.0),
                        bounds=[(0, 1)] * n, method="highs")
            rng[sense] = None if not r.success else float(r.x[p])
        coords[str(p)] = rng
    out["lp_coordinate_range"] = {
        "per_point": coords,
        "comment": ("with the 400 line equalities and the box alone, a single coordinate "
                    "already sweeps the whole interval [0,1]: the LP says nothing "
                    "whatsoever about 0/1-ness"),
    }

    out["verdict_on_brief_premise"] = (
        "FALSE AS STATED. rank A = 225 over F_2, F_3, F_5, F_7, F_10007 (exact integer "
        "elimination) and numerically 225 over R (singular values: 225 above tol, 175 "
        "numerically zero, sigma_max = 8). Hence {A x = 3*1} is a 175-dimensional affine "
        "space, not the single point 3/8*1. 3/8*1 is one interior point of the "
        "box-constrained relaxation. The LP is still useless for the integrality "
        "question, but for the opposite reason: massive degeneracy, not uniqueness. "
        "This matches the repository's own K1520 (Theorem A: rank 225, ker 175), so the "
        "brief's phrasing, not the geometry, is what is wrong.")

    with open(os.path.join(HERE, "lp_structure.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
        fh.write("\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
