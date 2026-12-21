"""Exact certificate artefacts for the LP bounds of W(3,7).

(1) The packing LP optimum 350 has the exact primal certificate x_p = 7/8 (all p)
    and the exact dual certificate y_L = 1/8 (all L).  Dual feasibility is an
    integer identity here: every point lies on exactly 8 lines, and 8 * 1/8 = 1.
(2) The covering LP optimum 50 has an INTEGRAL optimal dual: a spread, i.e. 50
    pairwise disjoint lines partitioning the 400 points.  Found by exact cover and
    verified as a set partition.
Both are written to lp_certificates.json.
"""
import json
import os

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from fractions import Fraction

import board as B

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    pts, lines = B.load(os.path.join(HERE, "board_w37.json"))
    n, rows = len(pts), len(lines)
    A = lil_matrix((rows, n))
    for i, L in enumerate(lines):
        for p in L:
            A[i, p] = 1
    A = A.tocsr()

    out = {}
    # (1) dual feasibility of y = 1/8 checked in integers
    per_point = np.asarray(A.sum(axis=0)).ravel().astype(int)
    out["pack_dual_certificate"] = {
        "y_L": "1/8 for every line L",
        "check": "for every point p, sum_{L ni p} y_L = (lines per point) * 1/8 = 1",
        "lines_per_point": sorted(set(per_point.tolist())),
        "point_slack_min": float((1 - per_point / 8).min()),
        "dual_objective": "7 * 400 * 1/8 = 350",
        "dual_objective_exact": str(7 * Fraction(rows, 8)),
        "primal_x": "7/8 for every point",
        "primal_objective_exact": str(Fraction(n) * Fraction(7, 8)),
        "LP_pack": str(Fraction(n) * Fraction(7, 8)),
    }
    assert 7 * Fraction(rows, 8) == Fraction(n) * Fraction(7, 8)

    # (2) spread as exact dual of the covering LP
    res = milp(c=np.zeros(rows), constraints=[LinearConstraint(A.T.tocsr(), 1, 1)],
               integrality=np.ones(rows), bounds=Bounds(0, 1),
               options={"time_limit": 300})
    out["cover_dual_certificate"] = {"status": int(res.status), "message": str(res.message)}
    if res.x is not None:
        sel = [int(i) for i in np.nonzero(res.x > 0.5)[0]]
        covered = {}
        for i in sel:
            for p in lines[i]:
                covered[p] = covered.get(p, 0) + 1
        out["cover_dual_certificate"].update({
            "n_spread_lines": len(sel),
            "partition": all(covered.get(p, 0) == 1 for p in range(n)),
            "n_covered_points": len(covered),
            "lines": sel,
            "dual_objective_exact": str(len(sel)),
            "interpretation": "y_L = 1 on these 50 lines, 0 elsewhere is dual feasible "
                              "for min sum z s.t. line sums >= 1, with value 50 = the "
                              "uniform primal z = 1/8; hence LP_cover = 50 exactly.",
        })
    with open(os.path.join(HERE, "lp_certificates.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "lines"}
                      for k, v in out.items()}, indent=1))


if __name__ == "__main__":
    main()
