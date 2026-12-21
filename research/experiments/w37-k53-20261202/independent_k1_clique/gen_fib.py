"""Relabel H (q=7) so that the 49 fibres {u} x F_7 are consecutive blocks of 7.

Each fibre is an independent 7-set of H, i.e. a 7-clique of G = complement(H), so
a clique-cover greedy colouring of G in this order uses 49 colours at the root
(the LP/optimal clique-cover value) instead of 56.  Pure relabelling: alpha(H) is
unchanged.  Writes H_q7_fib.txt and fib_map.json (new label -> old H label).
"""
from __future__ import annotations

import itertools
import json

q = 7


def canon(v):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero")


pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
B = lambda x, y: (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q
p0 = pts[0]
H = [j for j in range(len(pts)) if j != 0 and B(p0, pts[j]) != 0]
assert len(H) == 343

fib = {}
for lab, pi in enumerate(H):
    x = pts[pi]
    assert x[2] != 0
    inv = pow(x[2], -1, q)
    t = (x[3] * inv) % q
    u = ((x[0] * inv) % q, (x[1] * inv) % q)
    fib.setdefault(u, []).append((lab, t))
assert len(fib) == 49 and all(len(v) == 7 for v in fib.values())

order = []          # new label -> old label, grouped by fibre, t increasing
for u in sorted(fib):
    for lab, t in sorted(fib[u], key=lambda z: z[1]):
        order.append(lab)
assert len(order) == 343 and len(set(order)) == 343
newlab = {old: i for i, old in enumerate(order)}

edges = [tuple(int(x) for x in ln.split()) for ln in open("H_q7.txt").read().split("\n")[1:] if ln.strip()]
with open("H_q7_fib.txt", "w", encoding="utf-8") as f:
    f.write(f"343 {len(edges)}\n")
    for a, b in edges:
        f.write(f"{newlab[a]} {newlab[b]}\n")
json.dump({"new_to_old_H": order, "old_H_to_new": {str(k): v for k, v in newlab.items()},
           "fibre_of_new": [order[i] for i in range(0, 343, 7)]},
          open("fib_map.json", "w", encoding="utf-8"), indent=1)
print("wrote H_q7_fib.txt; fibres as blocks of 7:", 343 // 7)
