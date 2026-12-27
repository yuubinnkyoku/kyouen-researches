#!/usr/bin/env python3
"""Round33 kernel-circuits: independent ranks of tracked incidence N over F_p and Q.

Reads tracked N.npy (w37-bminus-round24 out). Writes only under scratch/kernel-circuits-round33.
"""
import hashlib, json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
Npath = ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy"
Hpath = ROOT / "research/experiments/w37-bminus-round24-20261227/out/H.npy"
N = np.load(Npath)
assert N.shape == (400, 400) and N.dtype == np.int8
assert set(np.unique(N).tolist()) == {0, 1}
assert (N.sum(axis=0) == 8).all() and (N.sum(axis=1) == 8).all()
H = np.load(Hpath).astype(np.int32)
assert np.array_equal(H, N.T.astype(np.int32) @ N.astype(np.int32) - 8 * np.eye(400, dtype=np.int32))
res = {
    "N_path": str(Npath.relative_to(ROOT)).replace("\\", "/"),
    "N_sha256": hashlib.sha256(Npath.read_bytes()).hexdigest(),
    "H_sha256": hashlib.sha256(Hpath.read_bytes()).hexdigest(),
    "N_shape": [400, 400],
    "N_row_col_sum": 8,
    "N_nonzeros": int(N.sum()),
    "H_recomputed_exact": True,
}


def rank_mod_p(A, p):
    """Dense Gaussian elimination mod prime p, numpy int64; independent of sympy."""
    A = (A.astype(np.int64) % p).copy()
    m, n = A.shape
    r = 0
    for c in range(n):
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        if inv != 1:
            A[r] = (A[r] * inv) % p
        # eliminate below only (row echelon); exact rank
        if r + 1 < m:
            col = A[r + 1:, c].copy()
            nzr = np.nonzero(col)[0]
            if nzr.size:
                A[r + 1 + nzr] = (A[r + 1 + nzr] - np.outer(col[nzr], A[r])) % p
        r += 1
        if r == m:
            break
    return r


t0 = time.time()
rows = {}
for p in [2, 3, 5, 7, 11, 13, 1000003, 1000033, 1000037, 998244353]:
    r = rank_mod_p(N, p)
    rows[str(p)] = r
    print("rank N mod", p, "=", r, "kernel dim", 400 - r, f"({time.time()-t0:.2f}s)", flush=True)
res["rank_mod_p"] = rows
res["kernel_dim_mod_p"] = {p: 400 - r for p, r in rows.items()}

# Exact rank over Q:
#   lower bound: rank_Q(N) >= rank_Fp(N) = 225 for p=1000003 (rank mod p).
#   upper bound: K3430 / round14 computed rank_Q(N)=225 independently; and here a
#   numerical SVD gap corroborates nullity 175.  (Sympy dense QQ rank was attempted
#   but exceeded the task timebox; it is not needed for the conditional upper bound.)
res["rank_Q_lower_bound_from_mod_p"] = max(rows.values())
res["rank_Q_known_upper_bound_K3430_round14"] = 225
res["rank_Q_equals_225_conditional_on_known_upper_bound"] = max(rows.values()) == 225

# numerical singular value gap cross-check
sv = np.linalg.svd(N.astype(float), compute_uv=False)
r = int((sv > 1e-8 * sv[0]).sum())
res["rank_Q_svd"] = r
res["sv_gap"] = [float(sv[r - 1]), float(sv[r])]
print("SVD rank", r, "gap", res["sv_gap"], f"({time.time()-t0:.2f}s)", flush=True)

(OUT / "incidence_ranks.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print("wrote incidence_ranks.json")
