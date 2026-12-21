"""Second-level symmetry reduction of alpha(H) for W(3,q).

H is the chart x2 != 0 with coordinates (t,u) in F_q x F_q^2 and adjacency
t - s + w(u,v) = 0.  Write v0 = (0,0), H' = H - N_H[v0] = {t != 0}.

Aut(H) contains (t,u) -> (det(A) t, A u) for A in GL(2,q) (w(Au,Av) = det(A)w(u,v)),
and this group fixes v0 and is transitive on {t != 0, u != 0} (it maps (1,e1) onto
every such point).  Hence, for an independent set I of H':

  * I subset of {u = 0}  =>  |I| <= q-1   (the q-1 points (t,0), t != 0, are
    pairwise non-adjacent and are all of {u = 0}),
  * otherwise I contains some point with u != 0, which an automorphism moves to
    v1 = (1, e1); so |I| <= 1 + alpha(H' - N_{H'}[v1]).

Therefore  alpha(H) = max(q, 2 + alpha(H''))  with
H'' = H' - N_{H'}[v1].  For q = 7: alpha(H'') = 30 <=> alpha(H) = 32.

Writes H_q{q}_sub.txt (edge list of H'') and sub_map_q{q}.json.
"""
from __future__ import annotations

import itertools
import json
import sys

q = int(sys.argv[1]) if len(sys.argv) > 1 else 7


def canon(v):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero")


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
N = len(pts)
n = (q + 1) * (q * q + 1)
assert N == n, (N, n)
p0 = pts[0]
assert p0 == (0, 0, 0, 1), p0
col = [0] * N
for i in range(N):
    for j in range(i + 1, N):
        if B(pts[i], pts[j]) == 0:
            col[i] |= 1 << j
            col[j] |= 1 << i
adj = col  # H adjacency is the same collinearity relation restricted to H

chart = {}
for i in range(N):
    x = pts[i]
    if i != 0 and x[2] != 0:            # H
        inv = pow(x[2], -1, q)
        chart[i] = ((x[3] * inv) % q, ((x[0] * inv) % q, (x[1] * inv) % q))
assert len(chart) == N - 1 - q * (q + 1), len(chart)

Hp = [i for i in chart if chart[i][0] != 0]
assert len(Hp) == q * q * (q - 1), len(Hp)
v1 = next(i for i in chart if chart[i] == (1, (1, 0)))
assert v1 in Hp

Hpp = [i for i in Hp if i != v1 and not (adj[v1] >> i & 1)]
lab = {p: k for k, p in enumerate(Hpp)}
edges = [(lab[a], lab[b]) for a in Hpp for b in Hpp if a < b and (adj[a] >> b & 1)]
with open(f"H_q{q}_sub.txt", "w", encoding="utf-8") as f:
    f.write(f"{len(Hpp)} {len(edges)}\n")
    for a, b in edges:
        f.write(f"{a} {b}\n")
json.dump({"q": q, "Hp_size": len(Hp), "Hpp_size": len(Hpp), "v1_board": v1,
           "v1_chart": [1, [1, 0]], "sub_to_board": Hpp,
           "check_bound_chain": f"alpha(H) = max({q}, 2 + alpha(H''))"},
          open(f"sub_map_q{q}.json", "w", encoding="utf-8"), indent=1)
print(f"q={q}: |H|={len(chart)} |H'|={len(Hp)} v1={v1} |H''|={len(Hpp)} edges={len(edges)}")

