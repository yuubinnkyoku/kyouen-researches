"""Structural result: plane rows are redundant over Q given point rows.

Let Ap (400x300) be the point-line incidence of the 300 free lines and
Aq (400x300) the plane-line incidence.  rank(Ap)=rank(Aq)=rank([Ap;Aq])=225
and Aq = C Ap with C*1 = 1.  Hence for any x with Ap x = 2*1:
    Aq x = C Ap x = 2 C 1 = 2*1.
So the m=4 system reduces exactly to the 400 point constraints (point-only
2-cover): choose 100 of the 300 free lines with every point on exactly 2.

Also records the quadratic reformulation: with Ap^T Ap = 8 I + B (B = line
intersection graph adjacency), Cauchy-Schwarz gives sum_p d_p^2 >= 1600 with
equality iff every d_p = 2, i.e. feasibility <=> x^T Ap^T Ap x = 1600.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo); F = len(free)

Ap = np.zeros((n, F))
for k, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        Ap[p, k] = 1.0
Aq = np.zeros((n, F))
for pi in range(n):
    for k, L in enumerate(free):
        if L in pl[pi]:
            Aq[pi, k] = 1.0

rank_p = int(np.linalg.matrix_rank(Ap))
rank_q = int(np.linalg.matrix_rank(Aq))
rank_c = int(np.linalg.matrix_rank(np.vstack([Ap, Aq])))
C, *_ = np.linalg.lstsq(Ap.T, Aq.T, rcond=None)
C = C.T
resid = float(np.abs(C @ Ap - Aq).max())
c1 = C @ np.ones(n)
rec = {
    "rank_Ap": rank_p, "rank_Aq": rank_q, "rank_combined": rank_c,
    "Aq_equals_C_Ap_max_residual": resid,
    "C1_min": float(c1.min()), "C1_max": float(c1.max()),
    "plane_rows_redundant_over_Q": bool(rank_p == rank_q == rank_c and resid < 1e-8 and abs(c1 - 1).max() < 1e-8),
    "reduction": "any x in {0,1}^300 with Ap x = 2*1 also satisfies Aq x = 2*1; plane rows add no constraint",
    "quadratic_form": "Ap^T Ap = 8I + B (B line intersection adjacency); feasibility <=> x^T Ap^T Ap x = 1600 (Cauchy-Schwarz equality)",
    "note": "point-only CP-SAT 240s UNKNOWN; point-only SA 110s best cost 238",
}
json.dump(rec, open(os.path.join(HERE, "output", "plane_redundancy.json"), "w"), indent=1)
print("ranks", rank_p, rank_q, rank_c, "resid", resid, "C1", float(c1.min()), float(c1.max()))
print("redundant:", rec["plane_rows_redundant_over_Q"])
