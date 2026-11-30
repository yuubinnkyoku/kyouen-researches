"""Quick structure probe of W(3,5) non-neighborhood graph H (25 vertices)."""

from __future__ import annotations

import itertools

P = 5


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


points = sorted(
    {canon(v) for v in itertools.product(range(P), repeat=4) if any(v)}
)
NP = len(points)
idx = {p: i for i, p in enumerate(points)}
adj = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            adj[i] |= 1 << j
            adj[j] |= 1 << i

print("points", NP)
print("degree set", sorted({a.bit_count() for a in adj}))
# srg check
lam = set()
mu = set()
for i in range(NP):
    for j in range(i + 1, NP):
        c = (adj[i] & adj[j]).bit_count()
        if adj[i] >> j & 1:
            lam.add(c)
        else:
            mu.add(c)
print("lambda", lam, "mu", mu)

# H on non-neighbors of point 0
p0 = 0
non = [j for j in range(NP) if j != p0 and not (adj[p0] >> j & 1)]
print("non-neighbors of 0:", len(non))
pos = {v: k for k, v in enumerate(non)}
h_adj = [0] * len(non)
h_edges = 0
for a in range(len(non)):
    for b in range(a + 1, len(non)):
        if adj[non[a]] >> non[b] & 1:
            h_adj[a] |= 1 << b
            h_adj[b] |= 1 << a
            h_edges += 1
print("H edges:", h_edges, "of", len(non) * (len(non) - 1) // 2)
print("H degree seq:", sorted((x.bit_count() for x in h_adj), reverse=True))

# H for every point: verify same degree sequence / edge count (transitivity evidence)
sig = set()
for p in range(NP):
    nn = [j for j in range(NP) if j != p and not (adj[p] >> j & 1)]
    e = sum(
        1
        for a in range(len(nn))
        for b in range(a + 1, len(nn))
        if adj[nn[a]] >> nn[b] & 1
    )
    ds = tuple(
        sorted(
            (sum(1 for b in nn if adj[nn[a]] >> b & 1) for a in range(len(nn))),
            reverse=True,
        )
    )
    sig.add((e, ds))
print("distinct H signatures over all 156 points:", len(sig), sig)

# quick max independent set on H via branch and bound
def max_ind(nv, nadj):
    best = [0, 0]

    def rec(cand, size):
        if size + cand.bit_count() <= best[0]:
            return
        if cand == 0:
            if size > best[0]:
                best[0] = size
            best[1] += 1
            return
        v = (cand & -cand).bit_length() - 1
        rec(cand & ~nadj[v] & ~(1 << v), size + 1)
        rec(cand & ~(1 << v), size)

    rec((1 << nv) - 1, 0)
    return best


import time

t = time.time()
best = max_ind(len(non), h_adj)
print("alpha(H) =", best[0], "time", round(time.time() - t, 3))
