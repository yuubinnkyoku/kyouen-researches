#!/usr/bin/env python3
"""Independent verification of the q=5 hemisystem in result.json.

This file deliberately rebuilds the whole board through a *different* code
path from solve_q5.py:
  * lines are found by enumerating ALL 2-dimensional subspaces of F_5^4
    via their unique RREF (2x4) forms (806 of them) and keeping the
    totally isotropic ones (B(r1,r2) = 0), instead of spanning pairs of
    collinear points;
  * additionally the pair-span construction is rebuilt here too and the
    two line sets are compared.
Then the hemisystem stored in result.json is checked by direct counting.
"""

import itertools
import json
from pathlib import Path

import numpy as np

P = 5
OUT = Path(__file__).resolve().parent


def norm(v):
    v = tuple(int(x) % P for x in v)
    for i in range(4):
        if v[i]:
            inv = pow(v[i], -1, P)
            return tuple((x * inv) % P for x in v)
    raise ValueError("zero")


def B(x, y):
    x = [int(t) for t in x]
    y = [int(t) for t in y]
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


all_vecs = [v for v in itertools.product(range(P), repeat=4) if any(v)]
points = sorted({norm(v) for v in all_vecs})
pidx = {v: i for i, v in enumerate(points)}
assert len(points) == 156

# ---------- path A: all 2-subspaces via RREF ----------
rref_lines = set()
n_subspaces = 0
for i, j in itertools.combinations(range(4), 2):
    free1 = [k for k in range(i + 1, 4) if k != j]
    free2 = [k for k in range(j + 1, 4)]
    for vals in itertools.product(range(P), repeat=len(free1) + len(free2)):
        r1 = [0] * 4
        r1[i] = 1
        for k, v in zip(free1, vals[:len(free1)]):
            r1[k] = v
        r2 = [0] * 4
        r2[j] = 1
        for k, v in zip(free2, vals[len(free1):]):
            r2[k] = v
        n_subspaces += 1
        if B(r1, r2) != 0:
            continue
        span = set()
        for a in range(P):
            for b in range(P):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * r1[k] + b * r2[k]) % P for k in range(4))
                span.add(pidx[norm(w)])
        assert len(span) == 6
        rref_lines.add(frozenset(span))
assert n_subspaces == 806, n_subspaces
assert len(rref_lines) == 156, len(rref_lines)

# ---------- path B: spans of collinear point pairs ----------
pair_lines = set()
for i in range(156):
    ui = points[i]
    for j in range(i + 1, 156):
        uj = points[j]
        if B(ui, uj) != 0:
            continue
        span = set()
        for a in range(P):
            for b in range(P):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * ui[k] + b * uj[k]) % P for k in range(4))
                span.add(pidx[norm(w)])
        pair_lines.add(frozenset(span))
assert len(pair_lines) == 156, len(pair_lines)
assert pair_lines == rref_lines, "the two independent line constructions disagree"

lines = [tuple(sorted(s)) for s in sorted(rref_lines)]
line_sets = [frozenset(L) for L in lines]

# ---------- load candidate ----------
res = json.loads((OUT / "result.json").read_text(encoding="utf-8"))
S = res["hemisystem"]
Sset = set(S)

# ---------- checks ----------
problems = []
if res.get("found") is not True:
    problems.append("found is not true")
if len(S) != 78:
    problems.append(f"size {len(S)} != 78")
if len(Sset) != len(S):
    problems.append("duplicate indices")
if any(not (0 <= p < 156) for p in S):
    problems.append("index out of range")

hist = {}
for L in lines:
    k = sum(1 for p in L if p in Sset)
    hist[k] = hist.get(k, 0) + 1

comp = set(range(156)) - Sset
hist_c = {}
for L in lines:
    k = sum(1 for p in L if p in comp)
    hist_c[k] = hist_c.get(k, 0) + 1

# point-line incidence
lines_of = [[] for _ in range(156)]
for li, L in enumerate(lines):
    for p in L:
        lines_of[p].append(li)
assert all(len(v) == 6 for v in lines_of)

# collinearity / neighbours
adj = [set() for _ in range(156)]
for L in line_sets:
    for p in L:
        adj[p] |= (set(L) - {p})
assert all(len(a) == 30 for a in adj)

nb_in = {p: len(adj[p] & Sset) for p in range(156)}
in_counts = sorted({nb_in[p] for p in S})
out_counts = sorted({nb_in[p] for p in comp})

# each S-point: every one of its 6 lines has exactly 2 further S-points
line_dev = []
for p in S:
    for li in lines_of[p]:
        k = sum(1 for q in lines[li] if q in Sset)
        line_dev.append(k)

ok = (hist == {3: 156})
if not ok:
    problems.append(f"histogram {hist} != {{3: 156}}")

if res.get("line_intersection_check") != {str(k): v for k, v in hist.items()}:
    problems.append("stored histogram mismatches recomputation")

report = []
report.append("INDEPENDENT VERIFICATION OF THE q=5 HEMISYSTEM")
report.append("=" * 62)
report.append(f"  points (1D subspaces)                       156")
report.append(f"  all 2-subspaces enumerated                   {n_subspaces}")
report.append(f"  totally isotropic 2-subspaces (= lines)      {len(rref_lines)}")
report.append(f"  pair-span line construction agrees           {pair_lines == rref_lines}")
report.append(f"  line sizes                                   {sorted({len(L) for L in line_sets})}")
report.append(f"  lines per point                              {sorted({len(v) for v in lines_of})}")
report.append(f"  collinear points per point                   {sorted({len(a) for a in adj})}")
report.append("")
report.append(f"  candidate size                               {len(S)}")
report.append(f"  distinct                                     {len(Sset) == len(S)}")
report.append(f"  line-intersection histogram                  {hist}")
report.append(f"  complement histogram                         {hist_c}")
report.append(f"  stored histogram key match                   {res.get('line_intersection_check')}")
report.append(f"  S-neighbours of p in S                       {in_counts}")
report.append(f"  S-neighbours of p not in S                   {out_counts}")
report.append(f"  line sizes on lines through S-points         {sorted(set(line_dev))}")
report.append("")
report.append(f"  RESULT: {'PASS' if not problems else 'FAIL: ' + '; '.join(problems)}")
report.append("=" * 62)

text = "\n".join(report)
print(text)
(OUT / "verification.txt").write_text(text + "\n", encoding="utf-8")

# reproducibility dumps
(OUT / "points.txt").write_text(
    "\n".join(f"{i} {v[0]} {v[1]} {v[2]} {v[3]}" for i, v in enumerate(points)) + "\n",
    encoding="utf-8")
(OUT / "lines.txt").write_text(
    "\n".join(f"{li} " + " ".join(str(p) for p in L) for li, L in enumerate(lines)) + "\n",
    encoding="utf-8")

if problems:
    raise SystemExit(1)
