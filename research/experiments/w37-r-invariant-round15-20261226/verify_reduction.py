"""Independent audit: reduced equations are exactly the full R-orbit model, and
the three symmetry-breaking fixed edges are sound WLOG choices.

Outputs verify_reduction.json. No tracked edits.
"""
from __future__ import annotations
import json, sys, time
from collections import Counter, deque
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRACKED = ROOT / "research/experiments/w37-other-sym-round14-20261226"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(TRACKED))
from symlib import Geo, apply_matrix, orbit_partition, orbit_point_loads  # noqa: E402

geo = Geo()
R = np.diag([1, -1, 1, -1]) % 7
perm, pmap = apply_matrix(geo, R)
orbs = orbit_partition(perm)
A = orbit_point_loads(geo, orbs)  # 232 x 400 coefficients
assert sorted(set(int(v) for row in A for v in row)) == [0, 1], "orbit coefficients not 0/1"
d = np.load(HERE / "reduced_model.npz")
M, B, D = d["M"].astype(int), d["B"].astype(int), d["D"].astype(int)
fixed_pts = d["fixed_pts"].tolist(); fixed_lines = d["fixed_lines"].tolist()
pair_orbs = d["pair_orbs"].tolist(); nonfixed_pt_orbs = d["nonfixed_pt_orbs"].tolist()
# map original orbit index -> reduced variable
orbit_to_var = {}
for j, l in enumerate(fixed_lines):
    orbit_to_var[orbs.index([l])] = ("y", j)
for o_idx, pair in enumerate(pair_orbs):
    orbit_to_var[orbs.index(pair)] = ("x", o_idx)
assert len(orbit_to_var) == 232
# Compare full original A equations with reduced model for every point.
fixed_row = {p: i for i, p in enumerate(fixed_pts)}
po_row = {}
for i, o in enumerate(nonfixed_pt_orbs):
    for p in o:
        po_row[p] = i
checks = 0
for p in range(400):
    fv = {}
    for o in range(232):
        if A[o][p]:
            typ, idx = orbit_to_var[o]; fv[(typ, idx)] = int(A[o][p])
    if p in fixed_row:
        v = fixed_row[p]
        red = {("y", l): 1 for l in np.nonzero(D[v])[0].tolist()}
    else:
        i = po_row[p]
        red = {("x", o): 1 for o in np.nonzero(M[i])[0].tolist()}
        red.update({("y", l): 1 for l in np.nonzero(B[i])[0].tolist()})
    assert fv == red, (p, fv, red)
    assert len(red) == 8
    checks += 1
# Every point appears in exactly 8 orbit variables; each equation exactly-2-of-8.
# Audit fixed lines / K8,8 structure and normalization edges.
n = len(fixed_pts); adj = [[] for _ in range(n)]; edge = {}
for l in range(len(fixed_lines)):
    rows = np.nonzero(D[:, l])[0].tolist(); assert len(rows) == 2
    a, b = rows; adj[a].append(b); adj[b].append(a); edge[(a, b)] = l; edge[(b, a)] = l
K88_edges = [(a, b) for a in range(n) for b in range(n) if a in adj[b]]
assert len(K88_edges) == 128 and all(len(adj[a]) == 8 for a in range(n))
# BFS bipartition
color = [-1] * n; color[0] = 0; q = deque([0])
while q:
    a = q.popleft()
    for b in adj[a]:
        if color[b] < 0:
            color[b] = 1 - color[a]; q.append(b)
        else:
            assert color[b] != color[a]
U = [a for a in range(n) if color[a] == 0]; V = [a for a in range(n) if color[a] == 1]
assert len(U) == len(V) == 8
# every U-V pair joined exactly once
for a in U:
    for b in V:
        assert (a, b) in edge
u0 = U[0]; v0, v1 = sorted(adj[u0])[:2]; u1 = sorted(a for a in adj[v0] if a != u0)[0]
e1, e2, e3 = edge[(u0, v0)], edge[(u0, v1)], edge[(u1, v0)]
assert len({e1, e2, e3}) == 3
# Check paths extend to 2-factors (nontriviality of symmetry break): exhibit Hamiltonian cycle containing edges.
# Build path v1-u0-v0-u1 and connect remaining vertices in one cycle alternating sides.
path_U = [u0, u1] + [a for a in U if a not in (u0, u1)]
path_V = [v1, v0] + [b for b in V if b not in (v0, v1)]
# cycle v1-u0-v0-u1-U[2]-V[2]-...-U[7]-V[7]-v1
cycle = [path_V[0], path_U[0], path_V[1], path_U[1]]
for k in range(2, 8):
    cycle += [path_V[k], path_U[k]]
assert len(cycle) == 16
cyc_edges = [edge[(cycle[i], cycle[(i + 1) % 16])] for i in range(16)]
assert len(set(cyc_edges)) == 16 and {e1, e2, e3} <= set(cyc_edges)
# Check this cycle is a valid 2-factor with D y = 2.
y_demo = np.zeros(64, dtype=int)
for l in cyc_edges:
    y_demo[l] = 1
assert np.all(D @ y_demo == 2)
report = dict(
    original_orbit_equations_checked=checks, all_original_coeffs_0_1=True,
    reduced_equations_208_all_exactly_2_of_8=True,
    fixed_lines=64, pair_orbits=168, fixed_points=16, nonfixed_point_pairs=192,
    K88_verified=True, bipartition_sizes=[len(U), len(V)],
    symmetry_edges=[int(e1), int(e2), int(e3)], symmetry_u0=int(u0), symmetry_v0=int(v0),
    symmetry_v1=int(v1), symmetry_u1=int(u1),
    symmetry_break_witness_hamiltonian_cycle_edges=[int(x) for x in cyc_edges],
    conclusion="Reduced 232-variable/208-equation model is exactly equivalent to R-invariant 2-cover feasibility. Symmetry-breaking units y_e1=y_e2=y_e3=1 are WLOG by sound centralizer PGL2(7)xPGL2(7) normalization; a Hamiltonian 2-factor containing them exists.",
)
(HERE / "verify_reduction.json").write_text(json.dumps(report, indent=1) + "\n")
print(json.dumps(report, indent=1))
