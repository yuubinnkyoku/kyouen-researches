"""Bounded search for a +-1 vector in the affine space of 3-ovoids of W(3,7).

r = 2x-1 in {+-1}^400 satisfies  (A+8I) r = -16*1  <=>  N r = -2*1  <=>  every line has sum -2.
Equivalently F(r) = sum_L (sum_{p in L} r_p + 2)^2 = 0.

Method 1: incremental-gain tabu search on single flips.
Method 2: MILP (HiGHS) on N x = 3*1, x in {0,1}^400.

Writes search.json.
"""
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

t0 = time.time()
d = np.load("geoms.npz")
A = d["A"].astype(np.int64)
N = d["N"].astype(np.int64)
n = 400
one = np.ones(n, dtype=np.int64)
I = np.eye(n, dtype=np.int64)
nbrs = [np.nonzero(A[p])[0] for p in range(n)]
lps = [np.nonzero(N[:, p])[0] for p in range(n)]

B6 = -(A - 56 * I) @ (A + 8 * I)
B8 = (A - 56 * I) @ (A - 6 * I)
E6 = B6 / 700.0
E8 = B8 / 896.0


def tabu_flip(m, seconds, seed, verbose=False):
    rng = np.random.default_rng(seed)
    S = np.zeros(n, bool)
    S[rng.choice(n, size=50 * m, replace=False)] = True
    c = (N @ S.astype(np.int64)).astype(np.int64)
    base = (N.T @ (2 * (c - m) + 1)).astype(np.int64)
    tabu = np.zeros(n, dtype=np.int64)
    F = int(np.sum((c - m) ** 2))
    best_F, best_S = F, S.copy()
    steps = 0
    last_improve = 0
    tend = time.time() + seconds
    while time.time() < tend and best_F > 0:
        steps += 1
        gain = np.where(S, 16 - base, base)
        allow = (tabu <= steps) | (F + gain < best_F)
        g = np.where(allow, gain, 10 ** 9)
        p = int(np.argmin(g))
        if g[p] >= 10 ** 9:
            break
        dirn = -1 if S[p] else 1
        S[p] = not S[p]
        F += 2 * dirn * int(np.sum(c[lps[p]] - m)) + 8      # c BEFORE the update
        c[lps[p]] += dirn
        base[nbrs[p]] += 2 * dirn
        base[p] += 16 * dirn
        if steps % 500 == 0:                                 # exact resync
            F = int(np.sum((c - m) ** 2))
        tabu[p] = steps + 6 + int(rng.integers(0, 13))
        if F < best_F:
            best_F, best_S = F, S.copy()
            last_improve = steps
            if verbose:
                print(f"      it={steps} F={F}", flush=True)
        elif steps - last_improve > 15000:
            tabu[:] = 0
            last_improve = steps
    return dict(F=best_F, S=best_S, steps=steps)


def describe(S, m):
    x = S.astype(np.int64)
    ls = N @ x
    hist = {int(k): int(v) for k, v in zip(*np.unique(ls, return_counts=True))}
    sumx = int(x.sum())
    xAx = int(x @ A @ x)
    w6 = E6 @ x.astype(float)
    e1 = sumx / n
    return dict(size=sumx, line_sum_histogram=hist, penalty_F=int(np.sum((ls - m) ** 2)),
                all_lines_equal_m=bool((ls == m).all()),
                xAx=xAx, expected_xAx=400 * m * (m - 1),
                E1sq=round(n * e1 * e1, 9), w6sq=float(w6 @ w6),
                E8sq=round(float(np.sum((E8 @ x.astype(float)) ** 2)), 9),
                r_sum=int(np.sum(2 * x - 1)))


out = {"m2_tabu_sanity": {}, "m3_tabu": {}, "m3_milp": {}}

print("m=2 tabu sanity ...", flush=True)
best2 = None
for seed in range(2):
    r2 = tabu_flip(2, 8.0, seed)
    print(f"  seed {seed}: F={r2['F']} steps={r2['steps']}", flush=True)
    if best2 is None or r2["F"] < best2["F"]:
        best2 = r2
    if r2["F"] == 0:
        break
out["m2_tabu_sanity"] = dict(best_F=best2["F"], steps=int(best2["steps"]))
if best2["F"] == 0:
    out["m2_tabu_sanity"]["validation"] = describe(best2["S"], 2)

print("m=3 tabu ...", flush=True)
best3 = None
for seed in range(5):
    r = tabu_flip(3, 9.0, 1000 + seed)
    print(f"  seed {seed}: F={r['F']} steps={r['steps']}", flush=True)
    if best3 is None or r["F"] < best3["F"]:
        best3 = r
    if r["F"] == 0:
        break
out["m3_tabu"] = dict(best_F=best3["F"], steps=int(best3["steps"]),
                      found=best3["F"] == 0,
                      best_description=describe(best3["S"], 3))
if best3["F"] == 0:
    out["m3_tabu"]["solution_points"] = [int(i) for i in np.nonzero(best3["S"])[0]]

print("m=3 MILP ...", flush=True)
try:
    t1 = time.time()
    res = milp(c=np.zeros(n),
               constraints=LinearConstraint(N.astype(float), 3.0, 3.0),
               integrality=np.ones(n),
               bounds=Bounds(0.0, 1.0),
               options={"time_limit": 45.0, "disp": False})
    el = time.time() - t1
    info = dict(status=int(res.status), message=str(res.message),
                seconds=round(el, 2), success=bool(res.success))
    if res.x is not None:
        xr = np.round(res.x).astype(np.int64)
        info["rounded_feasible"] = bool(((N @ xr) == 3).all())
        info["rounded_size"] = int(xr.sum())
        if info["rounded_feasible"]:
            info["validation"] = describe(xr.astype(bool), 3)
    out["m3_milp"] = info
except Exception as e:  # pragma: no cover
    out["m3_milp"] = dict(error=repr(e))

out["seconds"] = round(time.time() - t0, 2)
with open("search.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(json.dumps(out, indent=2, default=str))
