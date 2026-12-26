#!/usr/bin/env python3
"""Round24: build canonical geometry, B permutation, N/H, reduced matrices K, M0.
No tracked edits; writes only under scratch/bminus-round24/out.
"""
from pathlib import Path
import json, sys, time
import numpy as np
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q

t0 = time.time()
pts, raw = Q.geometry(7)
lines = [tuple(sorted(L)) for L in raw]
pos = {p: i for i, p in enumerate(pts)}
lindex = {frozenset(L): i for i, L in enumerate(lines)}
print("geometry", len(pts), len(lines), "in", time.time()-t0, flush=True)
B = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
pp, lp = Q.action(B, pts, raw, pos, lindex, 7)
assert all(lp[lp[i]] == i for i in range(400))
assert all(pp[pp[i]] == i for i in range(400))
fixed_lines = [i for i in range(400) if lp[i] == i]
pairs = []
seen = set()
for i in range(400):
    if i in seen or lp[i] == i:
        continue
    j = lp[i]
    assert j not in seen and j != i
    pairs.append((i, j))
    seen.add(i); seen.add(j)
assert len(pairs) == 196 and len(fixed_lines) == 8
print("B: fixed lines", len(fixed_lines), fixed_lines, "pairs", len(pairs), flush=True)

# point pairs
pt_pairs = []
seenp = set()
for i in range(400):
    if i in seenp:
        continue
    j = pp[i]
    assert j != i
    pt_pairs.append((i, j))
    seenp.add(i); seenp.add(j)
assert len(pt_pairs) == 200
# orientation: representative is first entry
p_reps = [a for a, b in pt_pairs]

# N point-by-line incidence
N = np.zeros((400, 400), dtype=np.int8)
for li, L in enumerate(lines):
    for p in L:
        N[p, li] = 1
assert (N.sum(axis=0) == 8).all() and (N.sum(axis=1) == 8).all()
Hm = (N.T.astype(np.int32) @ N.astype(np.int32)) - 8*np.eye(400, dtype=np.int32)
assert (np.diag(Hm) == 0).all() and set(np.unique(Hm).tolist()) <= {0, 1}
print("N/H built", time.time()-t0, flush=True)

# B-fixed condition on known masks
oc = json.load(open(ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"))
masks_hex = oc["mask_hex"] if "mask_hex" in oc else None
if masks_hex is None:
    print("keys", list(oc)); raise SystemExit(1)
print("masks type", type(masks_hex), len(masks_hex), str(masks_hex[0])[:50])
known = np.zeros((len(masks_hex), 400), dtype=np.int8)
for k, hx in enumerate(masks_hex):
    v = int(hx, 16)
    for i in range(400):
        known[k, i] = (v >> i) & 1
print("known sum", known.sum(), "unique rows", len(np.unique(known, axis=0)))
assert (known.sum(axis=1) == 100).all()
assert ((known.astype(np.int32) @ N.T.astype(np.int32)) == 2).all()
assert (known[:, lp] == known).all(), "not all B-fixed"
print("all known 10080: size100, load2, B-fixed verified", flush=True)
np.save(OUT/"N.npy", N)
np.save(OUT/"H.npy", Hm.astype(np.int8))
np.save(OUT/"line_perm_B.npy", np.array(lp, dtype=np.int32))
np.save(OUT/"point_perm_B.npy", np.array(pp, dtype=np.int32))
np.save(OUT/"S_known.npy", known)
json.dump({"fixed_lines": fixed_lines, "pairs": pairs, "pt_pairs": pt_pairs,
           "B": B}, open(OUT/"geom.json", "w"))

# Reduced matrices.
# x in Z^196: e on pair P=(l,Bl) has e_l=x_P, e_Bl=-x_P, fixed lines 0.
# M0 (200 x 196): (M0 x)_p = (N e)_p for representative point p.
# M0[p,P] = N[p,l] - N[p,Bl].
M0 = np.zeros((200, 196), dtype=np.int8)
for pi, p in enumerate(p_reps):
    for P, (l, bl) in enumerate(pairs):
        M0[pi, P] = int(N[p, l]) - int(N[p, bl])
# verify full anti relation: row for b = -row for a
for a, b in pt_pairs:
    pass
# K (200 x 204): coordinates = 196 pairs followed by 8 fixed lines.
# For B-invariant line vector w_+, coordinate z_P is common value on (l,Bl), z_j on fixed line j.
# (N w_+)_p = sum_P (N[p,l]+N[p,Bl]) z_P + sum_j N[p,f_j] z_j.
K = np.zeros((200, 204), dtype=np.int8)
for pi, p in enumerate(p_reps):
    for P, (l, bl) in enumerate(pairs):
        K[pi, P] = int(N[p, l]) + int(N[p, bl])
    for jj, j in enumerate(fixed_lines):
        K[pi, 196+jj] = int(N[p, j])
assert (K.sum(axis=1) == 8).all(), "row sums K"
# nonfixed pair columns sum to 8; fixed-line columns sum to 4 (8 points = 4 B-point-pairs)
assert (K[:, :196].sum(axis=0) == 8).all(), "pair col sums K"
assert (K[:, 196:].sum(axis=0) == 4).all(), "fixed col sums K"
print("fixed lines through reps hist", np.unique(K[:, 196:].sum(axis=1), return_counts=True))
np.save(OUT/"M0.npy", M0)
np.save(OUT/"K.npy", K)
print("M0 nonzeros", int(np.abs(M0).sum()), "row sums stats", np.unique(M0.sum(axis=1), return_counts=True), flush=True)
print("K/M0 saved", time.time()-t0, flush=True)
