"""Fast incremental tabu search for m-ovoids of W(3,7) + MILP check.

Penalty  F(S) = sum_L (|S cap L| - m)^2 ,   F = 0  <=>  m-ovoid.
Single-point flips; gain array maintained in O(64) per step.

Control m = 2 (known to exist) must succeed; m = 3 is the open case.
Writes search.json.
"""
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

t0 = time.time()
d = np.load("geoms.npz")
A = d["A"].astype(np.int64)
N = d["N"].astype(np.int64)              # rows = lines, cols = points
n = 400
one = np.ones(n, dtype=np.int64)
I = np.eye(n, dtype=np.int64)
pl = [np.nonzero(N[L])[0] for L in range(n)]   # points of a line
lp = [np.nonzero(N[:, p])[0] for p in range(n)]  # lines through a point

B6 = -(A - 56 * I) @ (A + 8 * I)
B8 = (A - 56 * I) @ (A - 6 * I)
E6 = B6 / 700.0
E8 = B8 / 896.0


def tabu_flip(m, seconds, seed, allowed=None, verbose=False):
    rng = np.random.default_rng(seed)
    allowed_mask = np.ones(n, bool) if allowed is None else allowed.copy()
    idxs = np.nonzero(allowed_mask)[0]
    target = 50 * m
    S = np.zeros(n, bool)
    S[rng.choice(idxs, size=min(target, len(idxs)), replace=False)] = True
    c = (N @ S.astype(np.int64)).astype(np.int64)
    w = 2 * (c - m) + 1
    base = (N.T @ w).astype(np.int64)
    tabu = np.zeros(n, dtype=np.int64)
    F = int(np.sum((c - m) ** 2))
    best_F, best_S = F, S.copy()
    steps = 0
    last_improve = 0
    tend = time.time() + seconds
    while time.time() < tend and best_F > 0:
        steps += 1
        gain = np.where(S, 16 - base, base)
        allow = allowed_mask & ((tabu <= steps) | (F + gain < best_F))
        g = np.where(allow, gain, 10 ** 9)
        p = int(np.argmin(g))
        if g[p] >= 10 ** 9:
            break
        dirn = 1 if not S[p] else -1
        S[p] = not S[p]
        for L in lp[p]:
            c[L] += dirn
            new_w = 2 * (c[L] - m) + 1
            dw = new_w - w[L]
            if dw:
                w[L] = new_w
                base[pl[L]] += dw
        F = int(np.sum((c - m) ** 2))
        tenure = 5 + int(rng.integers(0, 11))
        tabu[p] = steps + tenure
        if F < best_F:
            best_F, best_S = F, S.copy()
            last_improve = steps
            if verbose:
                print(f"      it={steps} F={F}", flush=True)
        elif steps - last_improve > 20000:
            tabu[:] = 0
            last_improve = steps
    return dict(F=best_F, S=best_S, steps=steps, line_hist=None)


def describe(S, m):
    x = S.astype(np.int64)
    ls = N @ x
    hist = {int(k): int(v) for k, v in zip(*np.unique(ls, return_counts=True))}
    sumx = int(x.sum())
    xAx = int(x @ A @ x)
    w6 = E6 @ x.astype(float)
    e1 = sumx / n
    return dict(size=sumx, line_sum_histogram=hist, all_equal_m=bool((ls == m).all()),
                xAx=xAx, expected_xAx=400 * m * (m - 1),
                E1sq=round(n * e1 * e1, 9), w6sq=float(w6 @ w6),
                E8sq=round(float((E8 @ x.astype(float)) ** 2), 9),
                penalty_F=int(np.sum((ls - m) ** 2)))


out = {"control_m2": {}, "m3_tabu": {}, "m3_milp": {}}

# ------------------------------------------------------------- control m = 2
print("control m=2 ...", flush=True)
best2 = None
for seed in range(4):
    r = tabu_flip(2, 3.0, seed)
    print(f"  seed {seed}: F={r['F']} steps={r['steps']}", flush=True)
    if best2 is None or r["F"] < best2["F"]:
        best2 = r
    if r["F"] == 0:
        break
out["control_m2"] = dict(best_F=best2["F"], steps=int(best2["steps"]))
if best2["F"] == 0:
    S1 = best2["S"]
    out["control_m2"]["validation"] = describe(S1, 2)
    r2 = tabu_flip(2, 5.0, 77, allowed=~S1)
    out["control_m2"]["second_disjoint_F"] = r2["F"]
    if r2["F"] == 0:
        S2 = r2["S"]
        out["validation_m4"] = describe(S1 | S2, 4)
        out["control_m2"]["disjoint"] = bool(not (S1 & S2).any())

# ------------------------------------------------------------- m = 3
print("m=3 tabu ...", flush=True)
best3 = None
for seed in range(4):
    r = tabu_flip(3, 12.0, 1000 + seed)
    print(f"  seed {seed}: F={r['F']} steps={r['steps']}", flush=True)
    if best3 is None or r["F"] < best3["F"]:
        best3 = r
    if r["F"] == 0:
        break
out["m3_tabu"] = dict(best_F=best3["F"], steps=int(best3["steps"]),
                      found=best3["F"] == 0,
                      best_description=describe(best3["S"], 3))
if best3["F"] == 0:
    out["m3_tabu"]["solution"] = [int(i) for i in np.nonzero(best3["S"])[0]]

# ------------------------------------------------------------- MILP m = 3
print("m=3 MILP ...", flush=True)
try:
    t1 = time.time()
    res = milp(c=np.zeros(n),
               constraints=LinearConstraint(N.astype(float), 3.0, 3.0),
               integrality=np.ones(n),
               bounds=Bounds(0.0, 1.0),
               options={"time_limit": 60.0, "disp": False})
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
