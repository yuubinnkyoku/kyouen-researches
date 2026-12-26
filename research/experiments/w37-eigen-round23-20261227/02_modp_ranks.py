#!/usr/bin/env python3
"""Mod-p ranks of N, A=H+8I=N^T N, and known difference rows; nullspace dims."""
from pathlib import Path
import json, time
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
if not (OUT / "N.npy").exists():
    import sys
    sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
    import quotient as Q
    pts, raw = Q.geometry(7)
    lines = [tuple(sorted(L)) for L in raw]
    N = np.zeros((400, 400), dtype=np.int64)
    for li, L in enumerate(lines):
        for p in L:
            N[p, li] = 1
    H = N.T @ N - 8 * np.eye(400, dtype=np.int64)
    closure = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    hexes = closure["mask_hex"]
    S = np.zeros((10080, 400), dtype=np.int8)
    for k, h in enumerate(hexes):
        mask = int(h, 16)
        for i in range(400):
            S[k, i] = (mask >> i) & 1
    np.save(OUT / "N.npy", N)
    np.save(OUT / "H.npy", H)
    np.save(OUT / "S_known.npy", S)
N = np.load(OUT / "N.npy")
H = np.load(OUT / "H.npy")
S = np.load(OUT / "S_known.npy").astype(np.int64)
A = H + 8 * np.eye(400, dtype=np.int64)
R = S - S[0]
# dedupe nonzero rows? keep all; rank unaffected
print("R shape", R.shape, "nonzero", int(np.any(R != 0, axis=1).sum()), flush=True)

def rank_mod(M, p):
    """Gaussian elimination mod prime p, numpy row operations."""
    X = np.array(M, dtype=np.int64) % p
    m, n = X.shape
    r = 0
    pivots = []
    for c in range(n):
        if r >= m:
            break
        nz = np.nonzero(X[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            X[[r, i]] = X[[i, r]]
        inv = pow(int(X[r, c]), -1, p)
        X[r] = (X[r] * inv) % p
        # pivot row has 1 at c
        col = X[r + 1:, c].copy()
        nzr = np.nonzero(col)[0]
        if len(nzr):
            idx = r + 1 + nzr
            X[idx] = (X[idx] - col[nzr, None] * X[r][None, :]) % p
        pivots.append(c)
        r += 1
    return r, pivots

res = {}
for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 31]:
    t = time.time()
    rN, _ = rank_mod(N, p)
    rA, _ = rank_mod(A, p)
    rR, _ = rank_mod(R, p)
    # also rank of W=4S-1 = 4R+(4S0-1)=4R+w0; span rank differs by at most1
    W = (4 * S - 1) % p
    rW, _ = rank_mod(W, p)
    res[p] = dict(rankN=rN, nullN=400 - rN, rankA=rA, nullA=400 - rA, rankDiffR=rR, rankW=rW, sec=round(time.time()-t, 2))
    print(f"p={p:2d}: rankN={rN} nullN={400-rN} rankA={rA} nullA={400-rA} rankR={rR} rankW={rW} ({res[p]['sec']}s)", flush=True)

json.dump(res, open(OUT / "02_modp_ranks.json", "w"), indent=1)

# GF(2) nullspace basis of A and check parity / weight properties; compare known-diff span.
def nullspace_mod(M, p, pivots=None):
    X = np.array(M, dtype=np.int64) % p
    m, n = X.shape
    # RREF
    r = 0
    for c in range(n):
        if r >= m:
            break
        nz = np.nonzero(X[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            X[[r, i]] = X[[i, r]]
        inv = pow(int(X[r, c]), -1, p)
        X[r] = (X[r] * inv) % p
        col = X[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            X[nzr] = (X[nzr] - col[nzr, None] * X[r][None, :]) % p
        r += 1
    piv = []
    rr = 0
    # identify pivot cols from top rows (each pivot row may not be in every first r? yes r rows)
    for i in range(r):
        piv.append(int(np.nonzero(X[i])[0][0]))
    pivot_set = set(piv)
    free = [c for c in range(n) if c not in pivot_set]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-X[i, f]) % p
        basis.append(v)
    return np.array(basis, dtype=np.int64), X[:r], piv

for p in [2, 3, 5, 7]:
    B, RREF, piv = nullspace_mod(A, p)
    Bn, _, _ = nullspace_mod(N, p)
    # rows of R mod p lie in null(A mod p) (as A R^T? actually N d=0 => A d=0)
    # rank of R rows vs nullspace dimension
    rR = res[p]['rankDiffR']
    print(f"p={p}: nullA dim {len(B)} nullN dim {len(Bn)} rankR {rR}", flush=True)
    if p == 2:
        np.save(OUT / "nullA_mod2_basis.npy", B)
        np.save(OUT / "nullN_mod2_basis.npy", Bn)
        # weight parity distribution
        wts = B.sum(axis=1)
        print("nullA mod2 basis Hamming weights:", wts.tolist(), flush=True)
        print("all nullA vectors even weight?", bool(((B @ np.ones(400, dtype=np.int64)) % 2 == 0).all()), flush=True)
        # all-ones vector in nullA?
        one = np.ones((1, 400), dtype=np.int64)
        r1, _ = rank_mod(np.vstack([B, one]), 2)
        print("1 in nullA mod2?", r1 == len(B), flush=True)
        # does nullA mod2 contain vectors of weight 2? weight200? first check constant-weight
        rN = res[2]['rankN']; print("N mod2 null dim", 400 - rN, flush=True)
        # Check nullN_mod2 vs nullA_mod2
        rX, _ = rank_mod(np.vstack([B, Bn]), 2)
        print("dim(sum nullA,nullN) mod2:", rX, "intersection dim:", len(B) + len(Bn) - rX, flush=True)
