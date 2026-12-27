#!/usr/bin/env python3
"""Build the 8-direction affine-line exact-cover formulation of the 294-vertex graph.
Ambient F7^3 = F49 x F7; directions D={(u,1): u in mu8}. A = nonsingular maps =
complement of the 49 points on the 8 central D-lines. In complement H, two
vertices are adjacent iff they share one of the noncentral D-lines. A size-48
independent set in H uses all 48 noncentral lines in every direction once.
Writes lines_model.json for C++ exact-cover enumeration.
"""
from __future__ import annotations
import json
from pathlib import Path
from collections import defaultdict, Counter

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "model.json").read_text())
V = d["vertices"]; adj = d["edges_ints"]; N = len(V)
P = 7
mu8 = [tuple(u) for u in d["model"]["mu8"]]
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def scale(k, x): return ((k * x[0]) % P, (k * x[1]) % P)

col_meta = []; row_lines = [[] for _ in range(N)]; col_rows = defaultdict(list)
for di, u in enumerate(mu8):
    keys = {}
    for i, v in enumerate(V):
        a = tuple(v["a"]); b = v["b"]
        best = min((add(a, scale(t, u)), (b + t) % P) for t in range(P))
        keys.setdefault(best, []).append(i)
    assert len(keys) == 48, (di, len(keys))
    for key in sorted(keys):
        cid = len(col_meta)
        col_meta.append({"dir": di, "u": list(u), "rep": [list(key[0]), key[1]]})
        for i in keys[key]:
            col_rows[cid].append(i)
            row_lines[i].append(cid)
C = len(col_meta)
assert C == 384
assert all(len(row_lines[i]) == 8 for i in range(N))
assert all(len(col_rows[c]) >= 1 for c in range(C))
# validate H adjacency == sharing at least one line
for i in range(N):
    si = set(row_lines[i])
    for j in range(i + 1, N):
        share = bool(si & set(row_lines[j]))
        edgeG = (adj[i] >> j) & 1
        assert share == (not edgeG), (i, j, share, edgeG)
assert len(set(tuple(r) for r in row_lines)) == N
incdeg = [sum(len(col_rows[c]) - 1 for c in row_lines[i]) for i in range(N)]
Hdeg = [(N - 1) - adj[i].bit_count() for i in range(N)]
assert incdeg == Hdeg
print("columns", C, "rows", N, "col degree hist", dict(sorted(Counter(len(col_rows[c]) for c in range(C)).items())))
print("row incidence sum", sum(len(col_rows[c]) for c in range(C)))
(HERE / "lines_model.json").write_text(json.dumps({"columns": col_meta, "row_lines": row_lines,
    "col_rows": {str(c): r for c, r in col_rows.items()}}, sort_keys=True))
print("wrote lines_model.json")
