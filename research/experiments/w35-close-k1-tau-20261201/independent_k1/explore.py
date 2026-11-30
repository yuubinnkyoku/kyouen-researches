"""Fast structure probe: srg check, H stats, alpha(H) by MILP, max cliques by BK."""

from __future__ import annotations

import itertools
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


t0 = time.time()
points = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
NP = len(points)
adj = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
print("points", NP, "build", round(time.time() - t0, 2))
print("degree set", sorted({a.bit_count() for a in adj}))

lam, mu = set(), set()
for i in range(NP):
    ai = adj[i]
    for j in range(i + 1, NP):
        c = (ai & adj[j]).bit_count()
        (lam if ai >> j & 1 else mu).add(c)
print("lambda", lam, "mu", mu)

# lines
lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            s = frozenset(
                canon(tuple((a * points[i][d] + b * points[j][d]) % P for d in range(4)))
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
            lines.add(s)
print("lines", len(lines), "sizes", sorted({len(s) for s in lines}))
# per point line count
idx = {p: i for i, p in enumerate(points)}
lc = [0] * NP
for s in lines:
    for p in s:
        lc[idx[p]] += 1
print("lines per point", sorted(set(lc)))

p0 = 0
non = [j for j in range(NP) if j != p0 and not (adj[p0] >> j & 1)]
print("non-neighbors of 0:", len(non))
h_adj = [0] * len(non)
for a in range(len(non)):
    for b in range(a + 1, len(non)):
        if adj[non[a]] >> non[b] & 1:
            h_adj[a] |= 1 << b
            h_adj[b] |= 1 << a
E = sum(x.bit_count() for x in h_adj) // 2
print("H edges:", E, "of", len(non) * (len(non) - 1) // 2)
print("H degree seq:", sorted((x.bit_count() for x in h_adj), reverse=True))

# signatures over all points
sig = set()
for p in range(NP):
    nn = [j for j in range(NP) if j != p and not (adj[p] >> j & 1)]
    e = sum(1 for a in range(len(nn)) for b in range(a + 1, len(nn)) if adj[nn[a]] >> nn[b] & 1)
    ds = tuple(sorted((sum(1 for b in nn if adj[nn[a]] >> b & 1) for a in range(len(nn))), reverse=True))
    sig.add((e, ds))
print("distinct H signatures:", len(sig))

# alpha(H) via MILP: max sum x, x_u + x_v <= 1 for edges
nv = len(non)
A = np.zeros((E, nv))
row = 0
for a in range(nv):
    for b in range(a + 1, nv):
        if h_adj[a] >> b & 1:
            A[row, a] = 1
            A[row, b] = 1
            row += 1
t = time.time()
res = milp(
    -np.ones(nv),
    constraints=LinearConstraint(A, -np.inf, 1),
    integrality=np.ones(nv),
    bounds=Bounds(0, 1),
    options={"time_limit": 60},
)
print("MILP alpha(H):", res.status, res.message, "obj", -res.fun if res.fun is not None else None, "t", round(time.time() - t, 3))
x = np.round(res.x).astype(int) if res.x is not None else None
if x is not None:
    S = [non[i] for i in range(nv) if x[i]]
    print("found size", len(S))
    ok = all(not (adj[u] >> v & 1) for u in S for v in S if u != v)
    print("independent:", ok, "with p0:", len(S) + 1)
