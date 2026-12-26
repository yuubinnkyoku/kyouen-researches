#!/usr/bin/env python3
"""Real and modular ranks/nullities of reduced systems M0 (Ne=0 ternary 196 vars) and K (B+ 204 coords)."""
import json, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
M0 = np.load(OUT/"M0.npy").astype(np.int64)
K = np.load(OUT/"K.npy").astype(np.int64)
N = np.load(OUT/"N.npy").astype(np.int64)
res = {"M0_shape": list(M0.shape), "K_shape": list(K.shape)}
t0 = time.time()

def modrank(A, p):
    A = (A % p).astype(np.int64).copy()
    m, n = A.shape
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if A[i, c] % p:
                piv = i; break
        if piv < 0:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]) % p, p-2, p)
        rowr = (A[r] * inv) % p
        A[r] = rowr
        for i in range(m):
            if i != r and A[i, c] % p:
                A[i] = (A[i] - (A[i, c] % p) * rowr) % p
        r += 1
        if r == m:
            break
    return r

# real ranks via SVD
for name, A in [("M0", M0), ("K", K)]:
    sv = np.linalg.svd(A.astype(float), compute_uv=False)
    tol = 1e-8*sv[0]
    r = int((sv > tol).sum())
    res[name+"_real_rank"] = r
    res[name+"_real_nullity"] = A.shape[1]-r
    res[name+"_sv_gap"] = [float(sv[r-1]), float(sv[r])] if r < len(sv) else [float(sv[-1]), 0.0]
    print(name, "real rank", r, "nullity", A.shape[1]-r, "sv gap", res[name+"_sv_gap"], flush=True)

def ex_rank(A, p):
    return modrank(A, p)

for p in [1000003, 1000033, 1000037, 998244353, 7, 5, 3, 2]:
    row = {}
    for name, A in [("M0", M0), ("K", K)]:
        row[name] = modrank(A, p)
    res[f"mod_{p}"] = row
    print("mod", p, row, f"{time.time()-t0:.1f}s", flush=True)
# Full N rank mod a large prime as cross-check (expected 225)
res["N_mod_1000003_rank"] = modrank(N, 1000003)
print("N mod p rank", res["N_mod_1000003_rank"], flush=True)
json.dump(res, open(OUT/"ranks.json", "w"), indent=1)
print("done", time.time()-t0)
