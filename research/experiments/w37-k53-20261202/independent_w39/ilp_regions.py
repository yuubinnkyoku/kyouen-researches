"""Exact minimum blocking set inside larger candidate regions (three/four pencils).

Region R(T) = union of perp(t) for t in T.  S subset of R(T) must meet all 820 lines.
Iterated forcing: a point alone on a line inside the region must be taken; that covers
lines and can create new singletons.  Then the residual set-cover ILP is solved exactly
by HiGHS (scipy.optimize.milp) with a time limit.
"""
import itertools
import json
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

D = np.load("w39.npz")
n, m = int(D["n"]), int(D["m"])
A = np.unpackbits(D["A"], axis=1)[:, :n].astype(np.int32)
perp = np.unpackbits(D["perp"], axis=1)[:, :n].astype(bool)


def forcing_reduce(cand, verbose=False):
    cand = np.array(sorted(set(int(c) for c in cand)))
    live = np.nonzero(A[:, cand].sum(axis=0) > 0)[0]
    cand = cand[live]
    fixed = np.zeros(len(cand), dtype=bool)
    changed = True
    while changed:
        changed = False
        sub = A[:, cand]
        cov = (sub @ fixed.astype(np.int32)) > 0
        rows = np.nonzero(~cov)[0]
        cnt = sub[rows].sum(axis=1)
        sing = rows[cnt == 1]
        for r in sing:
            j = int(np.argmax(sub[r]))
            if not fixed[j]:
                fixed[j] = True
                changed = True
    sub = A[:, cand]
    cov = (sub @ fixed.astype(np.int32)) > 0
    return cand, fixed, cov


def solve_region(T, name, limit=300.0):
    cand = np.nonzero(np.any(perp[list(T)], axis=0))[0]
    t0 = time.time()
    cand, fixed, cov = forcing_reduce(cand)
    rest_rows = np.nonzero(~cov)[0]
    free = ~fixed
    info = {"region": name, "T": [int(t) for t in T], "size_region": int(len(cand)),
            "forced": int(fixed.sum()), "lines_left": int(len(rest_rows)),
            "free_vars": int(free.sum())}
    if len(rest_rows) == 0:
        info.update({"min": int(fixed.sum()), "status": "forced-all", "seconds": 0.0})
        return info, cand[fixed]
    if free.sum() == 0:
        info.update({"min": None, "status": "infeasible-forced", "seconds": 0.0})
        return info, None
    sub = A[np.ix_(rest_rows, cand[free])]
    c = np.ones(sub.shape[1])
    cons = LinearConstraint(csr_matrix(sub), lb=np.ones(sub.shape[0]),
                            ub=np.full(sub.shape[0], np.inf))
    r = milp(c, integrality=np.ones(sub.shape[1]), bounds=Bounds(0, 1), constraints=cons,
             options={"time_limit": limit, "mip_rel_gap": 0.0, "disp": False,
                      "presolve": True, "mip_heuristic_effort": 0.3})
    el = time.time() - t0
    sol = np.zeros(len(cand), dtype=bool)
    sol[fixed] = True
    if r.x is not None:
        sol[np.nonzero(free)[0]] = np.round(r.x).astype(bool)
    S = cand[sol]
    ok = bool((A[:, S].sum(axis=1) > 0).all())
    info.update({"min": int(len(S)) if ok else None,
                 "status": str(r.status), "message": str(r.message),
                 "fun": None if r.fun is None else float(r.fun),
                 "mip_gap": None if getattr(r, "mip_gap", None) is None else float(r.mip_gap),
                 "feasible_verified": ok, "seconds": round(el, 1)})
    return info, S


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "triples"
    LIM = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
    P = D["P"]
    out = []
    if which == "triples":
        # base collinear pair 0 ~ 1 ; and a non-collinear partner
        x = 0
        ycol = int(np.nonzero(perp[x])[0][1])
        ynon = None
        for cand in range(1, n):
            if not perp[x][cand]:
                ynon = cand
                break
        regions = {
            "3penc_collinear_line": [x, ycol, int(np.nonzero(perp[x] & perp[ycol])[0][5])],
            "3penc_noncol_inplane": [x, ynon, int(np.nonzero(perp[x] & perp[ynon])[0][3])],
            "3penc_noncol_indep": [x, ynon, None],
            "2penc_collinear_plus_1far": [x, ycol, None],
        }
        # choose independent third points
        for k in list(regions):
            if regions[k][2] is None:
                used = set(regions[k][:2])
                for cand in range(1, n):
                    if cand in used:
                        continue
                    if not (perp[cand][x] or perp[cand][ycol if k == "2penc_collinear_plus_1far" else ynon]):
                        regions[k][2] = cand
                        break
        for name, T in regions.items():
            print("== ", name, T, flush=True)
            info, S = solve_region(T, name, limit=LIM)
            print(json.dumps(info), flush=True)
            out.append(info)
            if S is not None:
                json.dump({"region": name, "T": [int(t) for t in T],
                           "point_indices": [int(s) for s in S],
                           "verified_all_lines": bool((A[:, S].sum(axis=1) > 0).all())},
                          open(f"region_sol_{name}.json", "w"))
            json.dump(out, open(f"ilp_regions_{which}.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
