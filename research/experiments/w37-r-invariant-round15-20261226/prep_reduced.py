"""Build exact reduced R-invariant 2-cover model from tracked round14 geometry.

R=diag(1,-1,1,-1) on W(3,7). Fixed lines form K_{8,8} between 16 fixed points.
For a 2-cover invariant under R:
  - selected fixed lines y must have degree exactly 2 at every fixed point (2-factor);
  - hence exactly 16 fixed lines, and 42 non-fixed line-pair orbits (84 lines);
  - on the 192 non-fixed point-pairs: M x + B y = 2*1,
    M[i,o]=1 iff non-fixed pair orbit o hits point-pair i,
    B[i,l]=1 iff fixed line l contains a point of point-pair i.
Writes reduced_model.npz and structure.json. No tracked edits.
"""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRACKED = ROOT / "research/experiments/w37-other-sym-round14-20261226"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(TRACKED))
from symlib import Geo, apply_matrix, orbit_partition  # noqa: E402

geo = Geo()
R = np.diag([1, -1, 1, -1]) % 7
assert geo.is_symplectic(R)
perm, pmap = apply_matrix(geo, R)
orbs = orbit_partition(perm)
print("line sizes", Counter(len(L) for L in geo.lines), "point lines", Counter(len(x) for x in geo.pt_lines), flush=True)
fixed_pts = [p for p in range(400) if pmap[p] == p]
print("fixed points", len(fixed_pts), "fixed lines", sum(len(o) == 1 for o in orbs), flush=True)

# point orbits under R
pt_orbs = orbit_partition(pmap)
print("point orbit sizes", Counter(len(o) for o in pt_orbs), flush=True)
nonfixed_pt_orbs = [o for o in pt_orbs if len(o) == 2]
assert len(nonfixed_pt_orbs) == 192
po_index = {}
for i, o in enumerate(nonfixed_pt_orbs):
    for p in o:
        po_index[p] = i

fixed_lines = [o[0] for o in orbs if len(o) == 1]
pair_orbs = [o for o in orbs if len(o) == 2]
assert len(fixed_lines) == 64 and len(pair_orbs) == 168

# fixed line incidence on fixed points (each fixed line: 2 fixed pts) and on point-pairs (3)
D = np.zeros((16, 64), dtype=np.int64)  # D[v,l]
B = np.zeros((192, 64), dtype=np.int64)  # B[i,l]
fp_row = {v: i for i, v in enumerate(fixed_pts)}
for j, l in enumerate(fixed_lines):
    ptsL = geo.lines[l]
    fp = [p for p in ptsL if pmap[p] == p]
    nf = [p for p in ptsL if pmap[p] != p]
    assert len(fp) == 2 and len(nf) == 6, (l, len(fp), len(nf))
    for p in fp:
        D[fp_row[p], j] = 1
    pos = sorted(set(po_index[p] for p in nf))
    assert len(pos) == 3
    for i in pos:
        B[i, j] = 1

# pair orbit incidence on non-fixed point-pairs: each pair orbit hits 8 pairs once
M = np.zeros((192, 168), dtype=np.int64)
for o_idx, (l1, l2) in enumerate(pair_orbs):
    pts = set(geo.lines[l1]) | set(geo.lines[l2])
    assert len(pts) == 16, (o_idx, len(pts))
    assert all(pmap[p] != p for p in pts)
    pos = sorted(set(po_index[p] for p in pts))
    assert len(pos) == 8
    for i in pos:
        M[i, o_idx] = 1

print("D row sums", sorted(set(D.sum(1).tolist())), "D col sums", sorted(set(D.sum(0).tolist())))
print("B row sums", sorted(set(B.sum(1).tolist())), "B col sums", sorted(set(B.sum(0).tolist())))
print("M row sums", sorted(set(M.sum(1).tolist())), "M col sums", sorted(set(M.sum(0).tolist())), flush=True)

np.savez(HERE / "reduced_model.npz", M=M, B=B, D=D, fixed_pts=np.array(fixed_pts),
         fixed_lines=np.array(fixed_lines), pair_orbs=np.array(pair_orbs, dtype=np.int64),
         nonfixed_pt_orbs=np.array(nonfixed_pt_orbs, dtype=np.int64))
meta = dict(
    fixed_points=len(fixed_pts), fixed_lines=len(fixed_lines), pair_orbs=len(pair_orbs),
    nonfixed_point_pairs=len(nonfixed_pt_orbs),
    line_orbit_sizes=dict(sorted(Counter(len(o) for o in orbs).items())),
    point_orbit_sizes=dict(sorted(Counter(len(o) for o in pt_orbs).items())),
    derivation="R fixes 16 points (8 per eigenspace PG(1,7)); every isotropic line through a fixed point is fixed, so pair orbits hit only non-fixed points. Fixed lines each contain 2 fixed points + 6 non-fixed points = 3 point-pairs. Fixed-point load equations force selected fixed lines to be a 2-factor of K_{8,8} (degree 2 each) hence 16 edges; total lines 100 gives 42 pair orbits; 16*3 + 42*8 = 384 = 192*2 hits on non-fixed point pairs.",
)
(HERE / "structure.json").write_text(json.dumps(meta, indent=1) + "\n")
print(json.dumps(meta, indent=1))
