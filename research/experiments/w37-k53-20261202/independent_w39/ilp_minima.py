"""Exact minimum blocking sets constrained to a subregion, via scipy.optimize.milp (HiGHS).

Regions:
 (a) one pencil perp(x)             : 91 points
 (b) collinear double plane D(x,y)  : perp(x) u perp(y), B(x,y)=0
 (c) non-collinear pair of pencils  : perp(x) u perp(y), B(x,y)!=0

S subset of region must meet every one of the 820 lines of W(3,9).
Lines meeting the region in exactly one point force that point (preprocessed).
"""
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
P = D["P"]
MUL = np.zeros((9, 9), dtype=np.int16)
for e1 in range(9):
    a1, b1 = e1 // 3, e1 % 3
    for e2 in range(9):
        a2, b2 = e2 // 3, e2 % 3
        MUL[e1, e2] = 3 * ((a1 * a2 + 2 * b1 * b2) % 3) + ((a1 * b2 + a2 * b1) % 3)


def bil(x, y):
    t1 = MUL[P[x][0], P[y][1]]
    t2 = MUL[P[x][1], P[y][0]]
    t3 = MUL[P[x][2], P[y][3]]
    t4 = MUL[P[x][3], P[y][2]]
    # ADD/SUB in F_9 = componentwise mod 3 on both digits
    def add(u, v):
        return 3 * ((u // 3 + v // 3) % 3) + ((u % 3 + v % 3) % 3)

    def neg(u):
        return 3 * ((-(u // 3)) % 3) + ((-(u % 3)) % 3)

    return add(add(t1, neg(t2)), add(t3, neg(t4)))


def solve_region(cand, name, limit=120.0):
    """min |S|, S subset of cand (indices), S meets all 820 lines."""
    cand = np.array(sorted(set(int(c) for c in cand)))
    sub = A[:, cand]  # (820, |cand|)
    forced = np.nonzero(sub.sum(axis=1) == 1)[0]
    # any candidate on no line at all is useless
    live = np.nonzero(sub.sum(axis=0) > 0)[0]
    keep = sub.sum(axis=0) > 0
    cand2 = cand[keep]
    sub2 = sub[:, keep]
    # fix forced points, then drop their lines
    fixed = np.zeros(len(cand2), dtype=bool)
    rows_forcing = np.nonzero(sub2.sum(axis=1) == 1)[0]
    for r in rows_forcing:
        j = int(np.argmax(sub2[r]))
        fixed[j] = True
    covered = (sub2 @ fixed.astype(np.int32)) > 0
    if np.all(covered):
        res = {"region": name, "size_region": int(len(cand)), "min": int(fixed.sum()),
               "trivial": True, "status": "forced-all", "seconds": 0.0}
        return res, cand2[fixed]
    rest = ~covered
    sub3 = sub2[rest][:, ~fixed]
    var = cand2[~fixed]
    # remove lines still trivially satisfied
    cs = csr_matrix(sub3)
    c = np.ones(sub3.shape[1])
    cons = LinearConstraint(cs, lb=np.ones(sub3.shape[0]), ub=np.full(sub3.shape[0], np.inf))
    t = time.time()
    r = milp(c, integrality=np.ones(sub3.shape[1]), bounds=Bounds(0, 1), constraints=cons,
             options={"time_limit": limit, "mip_rel_gap": 0.0, "disp": False, "presolve": True})
    el = time.time() - t
    sol = np.zeros(len(cand2), dtype=bool)
    sol[fixed] = True
    if r.x is not None:
        sol[~fixed] = np.round(r.x).astype(bool)
    res = {
        "region": name,
        "size_region": int(len(cand)),
        "candidates_used": int(len(cand2)),
        "forced": int(fixed.sum()),
        "min": int(sol.sum()) if r.x is not None else None,
        "status": r.status,
        "message": r.message,
        "fun": None if r.fun is None else float(r.fun),
        "mip_gap": None if getattr(r, "mip_gap", None) is None else float(r.mip_gap),
        "seconds": round(el, 2),
    }
    return res, cand2[sol]


def check(S):
    S = np.array(sorted(set(int(s) for s in S)))
    cov = A[:, S].sum(axis=1)
    return int((cov == 0).sum())


out = {}
sols = {}
t00 = time.time()

# pick a base point x = index of point (1,0,0,0)-ish; use index 0 .. any
x = 0
# ----- (a) one pencil
res, S = solve_region(np.nonzero(perp[x])[0], "pencil(91)", limit=90)
out["a_pencil"] = res
sols["a_pencil"] = S.tolist()
print("a", json.dumps(res), "uncovered:", check(S), "q^2+q =", 90)

# ----- (b) collinear pair x,y  : B(x,y)=0, y != x
y = int(np.nonzero(perp[x])[0][1])
Dxy = np.nonzero(perp[x] | perp[y])[0]
res, S = solve_region(Dxy, "double_collinear", limit=180)
out["b_double_collinear"] = res
sols["b_double_collinear"] = S.tolist()
print("b", json.dumps(res), "uncovered:", check(S), "|D| =", len(Dxy), " q^2+q-1 =", 89)

# ----- (c) non-collinear pair x,y : B(x,y)!=0
y2 = None
for cand in range(n):
    if cand != x and bil(x, cand) != 0:
        y2 = cand
        break
Dxy2 = np.nonzero(perp[x] | perp[y2])[0]
res, S = solve_region(Dxy2, "double_noncollinear", limit=180)
out["c_double_noncollinear"] = res
sols["c_double_noncollinear"] = S.tolist()
print("c", json.dumps(res), "uncovered:", check(S), "|D| =", len(Dxy2))

out["total_seconds"] = round(time.time() - t00, 1)
out["bil(x,y)_collinear_pair"] = int(bil(x, y))
out["bil(x,y)_noncollinear_pair"] = int(bil(x, y2))
with open("ilp_minima.json", "w") as f:
    json.dump(out, f, indent=1)
with open("ilp_solutions.json", "w") as f:
    json.dump(sols, f)
print(json.dumps(out, indent=1))
