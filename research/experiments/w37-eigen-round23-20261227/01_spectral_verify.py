#!/usr/bin/env python3
"""Spectral / incidence reformulation verification for W(3,7) line-side 2-covers.

Reads tracked round9 geometry (quotient.geometry(7), canonical ordering) and
tracked known-10080 mask hexes. Writes only scratch/eigen-round23.
"""
from __future__ import annotations
import itertools, json, sys, time
from collections import Counter
from pathlib import Path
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
assert len(pts) == 400 and len(lines) == 400 and all(len(L) == 8 for L in lines)
through = [[] for _ in range(400)]
for li, L in enumerate(lines):
    for p in L:
        through[p].append(li)
assert all(len(t) == 8 for t in through)

# N: points x lines incidence
N = np.zeros((400, 400), dtype=np.int64)
for li, L in enumerate(lines):
    for p in L:
        N[p, li] = 1
A = N.T @ N
H = A - 8 * np.eye(400, dtype=np.int64)
assert H.diagonal().sum() == 0 and set(np.diag(H)) == {0}
assert set(H.ravel()) <= {0, 1}
print("H is 0/1 symmetric, zero diagonal", flush=True)

# strongly regular checks
deg = H.sum(axis=1)
assert (deg == 56).all()
H2 = H @ H
# H^2 = 56 I + 6 H + 8 (J-I-H) = 48 I + 8 J - 2 H
rhs = 48 * np.eye(400, dtype=np.int64) + 8 * np.ones((400, 400), dtype=np.int64) - 2 * H
assert (H2 == rhs).all()
print("H^2 == 48 I + 8 J - 2 H  => srg(400,56,6,8) verified", flush=True)
# a few direct combinatorial checks
lam_counts = Counter()
mu_counts = Counter()
for i in range(0, 400, 37):
    common = H[i] @ H.T
    for j in range(400):
        if i == j:
            continue
        if H[i, j]:
            lam_counts[int(common[j])] += 1
        else:
            mu_counts[int(common[j])] += 1
print("row samples common-neighbour counts: adjacent", dict(lam_counts), "nonadjacent", dict(mu_counts), flush=True)

# characteristic polynomial via eigenvalues
evals = np.linalg.eigvalsh(H.astype(float))
rounded = np.rint(evals).astype(int)
assert np.max(np.abs(evals - rounded)) < 1e-8
spec = dict(Counter(map(int, rounded)))
print("spectrum of H:", sorted(spec.items()), flush=True)
assert spec == {56: 1, 6: 224, -8: 175}

# exact integer relation H^2 - 6H - 8I? characteristic (x-56)(x-6)^224(x+8)^175
# Projector check numerically
Pminus = (H - 6 * np.eye(400)) @ (H - 56 * np.eye(400))
# on E_-8: (-14)(-64)=896; on E_6: 0 ; on E_56: (50)(0)=0.
# indeed Pminus = 896 * projector onto E_-8? On other eigenspaces zero.
assert np.array_equal(Pminus @ Pminus, 896 * Pminus)
print("exact integer projector identity P^2=896P, P=(H-6I)(H-56I); rank(P)=", int(np.trace(Pminus) // 896), flush=True)
# alternative projector relation for A=H+8I=N^T N: A^2 - 14 A = 64*? Let's record:
# eigen 64,14,0 => A(A-14I)(A-64I)=0
assert np.array_equal(A @ (A - 14 * np.eye(400, dtype=np.int64)) @ (A - 64 * np.eye(400, dtype=np.int64)), np.zeros((400, 400), dtype=np.int64))
print("A=N^T N satisfies A(A-14I)(A-64I)=0", flush=True)

# known masks
closure = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
hexes = closure["mask_hex"]
print("known masks:", len(hexes), "unique:", len(set(hexes)), flush=True)
assert len(hexes) == 10080 and len(set(hexes)) == 10080
S = np.zeros((10080, 400), dtype=np.int8)
for k, h in enumerate(hexes):
    mask = int(h, 16)
    for i in range(400):
        S[k, i] = (mask >> i) & 1
assert (S.sum(axis=1) == 100).all()
loads = S @ N.T  # 10080 x 400, each mask row times N^T: load[p]=sum_{l in S} N[p,l]
assert (loads == 2).all()
print("all 10080 masks: 100 lines and every point load == 2", flush=True)

# W = 4S - 1, compute H W^T and check -8 W^T
W = 4 * S.astype(np.int64) - 1
assert set(np.unique(W)) == {-1, 3}
HW = H @ W.T
assert np.array_equal(HW, -8 * W.T)
assert np.array_equal(np.diag(W @ W.T), 1200 * np.ones(10080, dtype=np.int64))
assert np.array_equal(W.sum(axis=1), np.zeros(10080, dtype=np.int64))
assert np.array_equal(W @ np.ones(400, dtype=np.int64), np.zeros(10080, dtype=np.int64))
# also direct Nw = 0
assert np.array_equal(N @ W.T, np.zeros((400, 10080), dtype=np.int64))
print("ALL 10080: H w = -8 w exactly, N w = 0 exactly, entries {-1,3}, norm^2=1200, sum=0", flush=True)

# Pairwise inner products: wS.wT = 16|S∩T| - 4|S| - 4|T| + 400 = 16|S∩T| - 400.
# Check on a deterministic subset of pairs (full 10080^2 Gram is ~800MB and not needed).
rng = np.random.default_rng(23)
pairs = [(0, j) for j in range(10080)] + [tuple(map(int, rng.choice(10080, 2, replace=False))) for _ in range(30000)]
ip = np.array([int(W[i] @ W[j]) for i, j in pairs], dtype=np.int64)
inter = np.array([int(S[i].astype(np.int64) @ S[j].astype(np.int64)) for i, j in pairs], dtype=np.int64)
assert np.array_equal(ip, 16 * inter - 400)
print("diagonal norm^2=1200; sampled pairs satisfy wS.wT = 16|S∩T|-400", flush=True)
vals, cnt = np.unique(ip, return_counts=True)
print("sampled inner product value:count:", dict(zip(map(int, vals), map(int, cnt))), flush=True)

# Rank numerical of W (W rows lie in E_-8 dim175; actually only 91 as shown in 03)
sv = np.linalg.svd(W.astype(float), compute_uv=False)
tol = 1e-6 * sv[0]
rankW = int((sv > tol).sum())
print("rank(W known 10080x400) =", rankW, "smallest nonzero sv", sv[rankW-1], "largest zero-ish", sv[rankW] if rankW < len(sv) else None, flush=True)

# incidence rank over Q/reals
svN = np.linalg.svd(N.astype(float), compute_uv=False)
rankN = int((svN > 1e-6).sum())
print("rank(N real) =", rankN, "nonzero singular values of N:", dict(Counter(np.rint(svN[:rankN]**2).astype(int))), flush=True)
# N^T N nonzero eigs 64(1),14(224); so singular values of N: 8 x1, sqrt14 x224
assert rankN == 225
assert np.allclose(sorted(np.rint(svN[:rankN]**2).astype(int)), [14]*224 + [64])

json.dump({
    "spectrum_H": {str(k): v for k, v in sorted(spec.items())},
    "srg_relation": "H^2 = 48I + 8J - 2H",
    "projector": "P=(H-6I)(H-56I), P^2=896P, trace(P)/896=175",
    "A_identity": "A=N^T N, A(A-14I)(A-64I)=0, rank=225, nullity=175",
    "known10080": {
        "count": 10080,
        "all_load2": True,
        "Hw_eq_minus8w": True,
        "Nw_eq_0": True,
        "entries_minus1_3": True,
        "norm_sq": 1200,
        "sum": 0,
        "inner_product_formula": "wS.wT = 16|S cap T| - 400",
        "sampled_inner_hist": {str(int(k)): int(v) for k, v in zip(vals, cnt)},
        "rank_W_real": rankW,
    },
    "seconds": time.time() - t0,
}, open(OUT / "01_spectral.json", "w"), indent=1)
np.save(OUT / "H.npy", H)
np.save(OUT / "N.npy", N)
np.save(OUT / "S_known.npy", S)
print("saved. seconds", round(time.time() - t0, 2), flush=True)
