"""ILP checks (scipy.optimize.milp / HiGHS) for blocking sets of W(3,7).

(A) full problem: minimum blocking set of W(3,7) (400 binary variables,
    400 covering constraints), with the sound symmetry break "point 0 in S"
    (PGSp(4,7) is transitive on points and preserves blocking sets).
(B) restricted to a two-pencil C = perp(x) u perp(y) for a collinear / a
    non-collinear pair (|C| = 106 in both cases).
(C) restricted to one pencil perp(x) (57 points) - solved exactly, see the
    remark in SUMMARY.md: perp(x)\\{x} is a 56-point blocking set, so 56 is
    optimal there.

Outputs: milp_results.json
All ILP answers are exact branch-and-bound answers (HiGHS), up to floating
point tolerance.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, vstack

q = 7
HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "w37.json").read_text(encoding="utf-8"))
pts = [tuple(p) for p in data["points"]]
lines = data["lines"]
n, nl = len(pts), len(lines)


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


perp = [[j for j in range(n) if B(pts[i], pts[j]) == 0] for i in range(n)]
assert all(len(p) == q * q + q + 1 for p in perp)

pt_lines = [[] for _ in range(n)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)


def covers(sel):
    S = set(sel)
    return all(any(p in S for p in L) for L in lines)


def covering_ilp(cand, name, k_budget=None, time_limit=None, extra=None):
    cand = sorted(cand)
    pos = {p: i for i, p in enumerate(cand)}
    rows, cols = [], []
    for li, L in enumerate(lines):
        inter = [pos[p] for p in L if p in pos]
        for c in inter:
            rows.append(li)
            cols.append(c)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(nl, len(cand)))
    cons = [LinearConstraint(A, lb=1, ub=np.inf)]
    if k_budget is not None:
        cons.append(LinearConstraint(csr_matrix(np.ones((1, len(cand)))),
                                     lb=-np.inf, ub=k_budget))
    if extra:
        for (i, val) in extra:
            e = np.zeros(len(cand))
            e[pos[i]] = 1.0
            cons.append(LinearConstraint(csr_matrix(e.reshape(1, -1)), lb=val, ub=val))
    opts = {"mip_rel_gap": 0.0, "presolve": True}
    if time_limit is not None:
        opts["time_limit"] = float(time_limit)
    res = milp(c=np.ones(len(cand)), constraints=cons,
               integrality=np.ones(len(cand)), bounds=Bounds(0, 1), options=opts)
    db = getattr(res, "mip_dual_bound", None)
    out = {"name": name, "n_candidates": len(cand), "k_budget": k_budget,
           "status": int(res.status), "message": str(res.message),
           "mip_dual_bound": None if db is None else float(db),
           "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap)}
    if res.x is not None:
        sel = [cand[i] for i in range(len(cand)) if res.x[i] > 0.5]
        out["size"] = len(sel)
        out["blocks"] = covers(sel)
        out["selected"] = sel
        out["fun"] = float(res.fun)
    else:
        out["size"] = None
        out["blocks"] = None
        out["feasible"] = bool(res.status == 0)
    return out


report = {"q": q}
mode = sys.argv[1] if len(sys.argv) > 1 else "all"

# ---------------------------------------------------------------- (C) one pencil
if mode in ("all", "pencil"):
    pen = covering_ilp(perp[0], "pencil perp(x), 57 points")
    report["pencil_perp_x"] = pen
    print("pencil perp(x): min =", pen["size"], "blocks:", pen["blocks"], "status", pen["status"])

# ---------------------------------------------------------------- (B) two pencils
if mode in ("all", "two"):
    x = 0
    xy_li = pt_lines[x][0]
    y = next(p for p in lines[xy_li] if p != x)                 # collinear with x
    y2 = next(j for j in range(1, n) if B(pts[x], pts[j]) != 0)  # non-collinear
    assert B(pts[x], pts[y]) == 0 and B(pts[x], pts[y2]) != 0
    out = {"x": x, "y_collinear": y, "y_noncollinear": y2}
    for tag, yy in (("collinear", y), ("noncollinear", y2)):
        C = sorted(set(perp[x]) | set(perp[yy]))
        m = covering_ilp(C, f"perp(x) u perp(y), {tag} pair", )
        kb1 = covering_ilp(C, f"perp(x) u perp(y), {tag}, |S|<={55 if tag=='collinear' else 56}",
                           k_budget=55 if tag == "collinear" else 56)
        kb0 = covering_ilp(C, f"perp(x) u perp(y), {tag}, |S|<={54 if tag=='collinear' else 55}",
                           k_budget=54 if tag == "collinear" else 55)
        out[tag] = {"|C|": len(C), "min": m, "at_expected": kb1, "one_below": kb0}
        print(f"two-pencil {tag}: |C|={len(C)} min={m['size']} blocks={m['blocks']} "
              f"| k<={55 if tag=='collinear' else 56}: "
              f"{'INFEAS' if kb1['size'] is None else kb1['size']} "
              f"| k<={54 if tag=='collinear' else 55}: "
              f"{'INFEAS' if kb0['size'] is None else kb0['size']}")
    report["two_pencil"] = out

# ---------------------------------------------------------------- (A) full problem
if mode in ("all", "global"):
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
    g = covering_ilp(range(n), "FULL W(3,7), all 400 points, point 0 forced in",
                     time_limit=tl, extra=[(0, 1.0)])
    report["full_problem"] = g
    print("FULL: status", g["status"], "size", g["size"], "blocks", g["blocks"],
          "dual_bound", g["mip_dual_bound"], "gap", g["mip_gap"])

(HERE / f"milp_results_{mode}.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print("wrote milp_results_%s.json" % mode)
