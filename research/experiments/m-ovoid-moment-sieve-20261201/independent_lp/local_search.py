"""Local search for a genuine 3-ovoid of W(3,7): a 0/1 vector x with N x = 3*1.

If one is found, the premise "no 0/1 solution" is false. Failure to find one is
NOT evidence of non-existence, but it is informative.
"""
import json
import time

import numpy as np

from board import build

rng = np.random.default_rng(12345)
pts, lines, N, A, checks = build()
Nf = N.astype(np.float64)
t0 = time.time()
BUDGET = 30.0
target = 150
best = None
res = []

line_pts = [np.array(sorted(L), dtype=np.int64) for L in lines]
# line index -> point membership
while time.time() - t0 < BUDGET:
    x = np.zeros(400, dtype=np.int64)
    x[rng.choice(400, target, replace=False)] = 1
    s = Nf @ x.astype(np.float64)
    cost = float(np.abs(s - 3).sum())
    T = 2.0
    for it in range(20000):
        if cost == 0:
            break
        # move: swap out a point on a bad line, in a point on a bad line
        bad = np.flatnonzero(s != 3)
        if bad.size == 0:
            break
        li = int(rng.choice(bad))
        # candidates: points on line li with x=0 (add) and points with x=1 that
        # sit on violated lines (remove)
        cand_add = line_pts[li][x[line_pts[li]] == 0]
        if cand_add.size == 0:
            continue
        badpts = np.flatnonzero(x == 1)
        # prefer removing a point that is on a currently over-full line
        masks = (N[badpts] > 0)
        scores = (masks * np.maximum(s - 3, 0)[None, :]).sum(axis=1)
        cand_rm = badpts[scores > 0] if (scores > 0).any() else badpts
        p_add = int(rng.choice(cand_add))
        p_rm = int(rng.choice(cand_rm))
        if p_add == p_rm:
            continue
        dx = -Nf[:, p_rm] + Nf[:, p_add]
        new = s + dx
        ncost = float(np.abs(new - 3).sum())
        if ncost <= cost or rng.random() < np.exp(-(ncost - cost) / max(T, 1e-6)):
            x[p_rm] = 0
            x[p_add] = 1
            s = new
            cost = ncost
        T *= 0.9995
    res.append(cost)
    if best is None or cost < best:
        best = cost
    if cost == 0:
        sol = np.flatnonzero(x).tolist()
        out = {"found": True, "solution_points": sol, "seconds": round(time.time() - t0, 2),
               "verified": bool((N @ x == 3).all())}
        break
else:
    out = {"found": False, "best_cost": best, "restarts": len(res),
           "costs": res[-10:], "seconds": round(time.time() - t0, 2)}

out["note"] = "cost 0 <=> N x = 3*1 exactly"
print(json.dumps(out, indent=2))
with open("local_search.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
