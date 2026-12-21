"""Audit F3: tau(W(3,5)) = 29, sharpened spread bound on *every* line.

Fact (verified here): every line L of W(3,5) lies in some spread (26 disjoint
lines covering all 156 points).  For any blocking C and any spread S,
  sum_{M in S} (|C cap M| - 1) = |C| - 26,  each term >= 0,
hence |C cap M| <= |C| - 25 for every M in S.  Since every line is in some
spread, every blocking C satisfies |C cap L| <= |C| - 25 on *all* 156 lines.
Therefore a 28-point blocking set must satisfy |C cap L| <= 3 on all lines and
sum x <= 28: if that system is infeasible, no 28-point blocking set exists.
"""
import json
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

import geom

t0 = time.time()
OUT = {}


def log(*a):
    print("[%6.1fs]" % (time.time() - t0), *a, flush=True)


g = geom.build(5)
LM = [sum(1 << p for p in L) for L in g.lines]
full = (1 << g.n) - 1

spread_cache = {}


def spread_through(li0):
    """Exact-cover DFS for a spread containing line li0."""
    covered = LM[li0]
    chosen = [li0]

    def rec(covered):
        if covered == full:
            return list(chosen)
        best = None
        for p in range(g.n):
            if covered >> p & 1:
                continue
            c = [li for li in g.lines_through[p] if not (LM[li] & covered)]
            if not c:
                return None
            if best is None or len(c) < len(best[1]):
                best = (p, c)
        for li in best[1]:
            chosen.append(li)
            r = rec(covered | LM[li])
            if r:
                return r
            chosen.pop()
        return None

    return rec(covered)


spreads = {}
for li in range(g.m):
    s = spread_through(li)
    if s is None or len(s) != 26:
        log("FAILED spread through line", li)
        raise SystemExit(1)
    spreads[li] = s
log("every one of %d lines lies in a spread (26 disjoint lines, all 156 points)" % g.m)
OUT["line_in_spread"] = g.m

# 29 witness (board.txt ids; verified blocking in run_B1)
W29 = [24, 39, 95, 108, 7, 47, 73, 99, 125, 20, 35, 69, 103, 112,
       19, 44, 90, 123, 131, 1, 57, 62, 67, 72, 14, 49, 85, 113, 141]


def build(cap, total_max=None):
    rows, lb, ub = [], [], []
    for L in g.lines:
        rows.append(list(L))
        lb.append(1.0)
        ub.append(float(cap))
    if total_max is not None:
        rows.append(list(range(g.n)))
        lb.append(-np.inf)
        ub.append(float(total_max))
    A = np.zeros((len(rows), g.n))
    for r, js in enumerate(rows):
        for j in js:
            A[r, j] = 1.0
    return A, np.array(lb), np.array(ub)


log("--- decision: all lines >=1, all lines <=3, total <= 28")
A, lb, ub = build(3, 28)
res = milp(c=np.ones(g.n), constraints=LinearConstraint(A, lb, ub),
           integrality=np.ones(g.n), bounds=Bounds(np.zeros(g.n), np.ones(g.n)),
           options={"time_limit": 240.0, "presolve": True})
out = {"status": None if res.status is None else int(res.status), "message": res.message,
       "fun": None if res.fun is None else float(res.fun), "secs": round(time.time() - t0, 1)}
if res.x is not None:
    sol = sorted(p for p in range(g.n) if res.x[p] > 0.5)
    out["size"] = len(sol)
    out["blocks"] = bool(g.blocking(sol))
log("28 decision:", out)
OUT["decide28"] = out

log("--- positive control: all lines <=4, total <= 29")
A, lb, ub = build(4, 29)
res2 = milp(c=np.ones(g.n), constraints=LinearConstraint(A, lb, ub),
            integrality=np.ones(g.n), bounds=Bounds(np.zeros(g.n), np.ones(g.n)),
            options={"time_limit": 120.0, "presolve": True})
out2 = {"status": None if res2.status is None else int(res2.status),
        "message": res2.message, "secs": round(time.time() - t0, 1)}
if res2.x is not None:
    sol = sorted(p for p in range(g.n) if res2.x[p] > 0.5)
    out2.update({"size": len(sol), "blocks": bool(g.blocking(sol)),
                 "hist": g.histogram(sol)})
log("29 control:", out2)
OUT["control29"] = out2

with open("audit_F.json", "w") as f:
    json.dump(OUT, f, indent=1)
log("written audit_F.json")
