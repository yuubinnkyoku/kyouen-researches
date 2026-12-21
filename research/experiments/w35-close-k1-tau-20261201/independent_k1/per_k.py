"""Per-k ILP feasibility for W(3,5) partial ovoids.

Usage: python per_k.py <k> [h|full] [time_limit]

h    : reduced exact formulation.  K(1) = 1 + alpha(H) where H is the graph on
       the 125 points not collinear with a fixed point p0 (H is a Cayley graph
       on the Heisenberg group H_3(5) of order 125, vertex-transitive).  By
       transitivity any independent set of size >= 2 can be assumed to contain
       p0, hence feasibility of a partial ovoid of size k is equivalent to an
       independent set of size k-1 in H.  Variables: 125; constraints
       x_u + x_v <= 1 for the 1500 edges, sum x >= k-1, x in {0,1}.
full : original 156-variable formulation with x_{p0}=1, line constraints and
       sum x >= k (equivalent to h, kept as a cross-check).
"""

from __future__ import annotations

import itertools
import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

P = 5


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


k = int(sys.argv[1])
mode = sys.argv[2] if len(sys.argv) > 2 else "h"
tlim = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0

points = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
NP = len(points)
idx = {p: i for i, p in enumerate(points)}
adj = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            adj[i] |= 1 << j
            adj[j] |= 1 << i

p0 = idx[(1, 0, 0, 0)]
t0 = time.time()

if mode == "h":
    non = [j for j in range(NP) if j != p0 and not (adj[p0] >> j & 1)]
    nv = len(non)
    rows = []
    for a in range(nv):
        for b in range(a + 1, nv):
            if adj[non[a]] >> non[b] & 1:
                rows.append((a, b))
    A = np.zeros((len(rows) + 1, nv))
    for r, (a, b) in enumerate(rows):
        A[r, a] = A[r, b] = 1.0
    A[-1, :] = 1.0  # sum >= k-1
    cost = np.zeros(nv)
    lb = np.full(len(rows) + 1, -np.inf)
    lb[-1] = k - 1
    ub = np.ones(len(rows) + 1)
    ub[-1] = np.inf
    nvar = nv
else:
    line_sets = set()
    for i in range(NP):
        for j in range(i + 1, NP):
            if B(points[i], points[j]) == 0:
                line_sets.add(
                    frozenset(
                        canon(tuple((a * points[i][d] + b * points[j][d]) % P for d in range(4)))
                        for a in range(P)
                        for b in range(P)
                        if (a, b) != (0, 0)
                    )
                )
    line_idx = [frozenset(idx[p] for p in L) for L in line_sets]
    nv = NP
    A = np.zeros((len(line_idx) + 1, nv))
    for r, L in enumerate(line_idx):
        for p in L:
            A[r, p] = 1.0
    A[-1, :] = 1.0
    cost = np.zeros(nv)
    lb = np.full(len(line_idx) + 1, -np.inf)
    lb[-1] = k
    ub = np.ones(len(line_idx) + 1)
    ub[-1] = np.inf
    nvar = NP

bounds = Bounds(0, 1)
if mode == "full":
    # force x_{p0} = 1
    bounds = Bounds(
        lb=np.where(np.arange(nvar) == p0, 1.0, 0.0),
        ub=np.where(np.arange(nvar) == p0, 1.0, 1.0),
    )

res = milp(
    cost,
    constraints=LinearConstraint(A, lb, ub),
    integrality=np.ones(nvar),
    bounds=bounds,
    options={"time_limit": tlim},
)
elapsed = time.time() - t0
feas = {0: "feasible", 1: "timeout", 2: "infeasible", 3: "unbounded"}.get(res.status, f"other:{res.status}")
out = {
    "k": k,
    "mode": mode,
    "status_code": int(res.status),
    "status": feas,
    "message": res.message,
    "seconds": round(elapsed, 2),
    "time_limit": tlim,
}
if res.status == 0 and res.x is not None:
    chosen = [i for i in range(nvar) if round(res.x[i]) == 1]
    out["solution_size"] = len(chosen) + (1 if mode == "h" else 0)
print(json.dumps(out, sort_keys=True))
with open(
    f"research/experiments/w35-close-k1-tau-20261201/independent_k1/ilp_k{k}_{mode}.json",
    "w",
    encoding="utf-8",
) as f:
    json.dump(out, f, indent=1, sort_keys=True)
