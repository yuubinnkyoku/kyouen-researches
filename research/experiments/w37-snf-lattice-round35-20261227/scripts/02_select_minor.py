#!/usr/bin/env python3
"""Select 175 exchange rows and 175 columns forming a nonsingular minor over F_1000003,
write exact integer minor for GMP Bareiss determinant. Scratch only."""
import json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
P = 1000003
t0 = time.time()
R = np.load(OUT / "R_exchange_1175.npy").astype(np.int64)
assert R.shape == (1175, 400) and R.min() == -1 and R.max() == 1

def reduce_row(v, basis):
    v = v.copy() % P
    for piv, row in basis:
        c = int(v[piv])
        if c:
            v = (v - c * row) % P
    return v

# greedy independent rows over F_p
rows = []
basis_r = []
for i in range(R.shape[0]):
    v = reduce_row(R[i], basis_r)
    nz = np.nonzero(v)[0]
    if nz.size:
        piv = int(nz[0])
        inv = pow(int(v[piv]), P - 2, P)
        v = (v * inv) % P
        # eliminate this pivot from existing basis rows for clean echelon
        new_basis = []
        for bp, br in basis_r:
            c = int(br[piv])
            if c:
                br = (br - c * v) % P
            new_basis.append((bp, br))
        new_basis.append((piv, v))
        # keep sorted by pivot
        new_basis.sort(key=lambda x: x[0])
        basis_r = new_basis
        rows.append(i)
        if len(rows) == 175:
            break
assert len(rows) == 175, len(rows)
X = R[rows]  # 175 x 400
print("selected rows", len(rows), "elapsed", round(time.time() - t0, 2), flush=True)

# Row-reduce X to find pivot columns = independent columns of X
A = X.copy() % P
cols = []
r = 0
for c in range(400):
    if r == 175:
        break
    idx = np.nonzero(A[r:, c])[0]
    if idx.size == 0:
        continue
    i = r + int(idx[0])
    if i != r:
        A[[r, i]] = A[[i, r]]
    inv = pow(int(A[r, c]), P - 2, P)
    A[r] = (A[r] * inv) % P
    col = A[:, c].copy()
    col[r] = 0
    nz = np.nonzero(col)[0]
    if nz.size:
        A[nz] = (A[nz] - np.outer(col[nz], A[r])) % P
    cols.append(c)
    r += 1
assert len(cols) == 175
print("selected cols", len(cols), "elapsed", round(time.time() - t0, 2), flush=True)

sub = X[:, cols]
# write integer matrix to txt
txt = OUT / "minor_candidate.txt"
with txt.open("w") as f:
    for row in sub:
        f.write(" ".join(str(int(x)) for x in row) + "\n")
# independent modular determinant sanity via numpy elimination
def mod_det(M, p):
    A = M.astype(np.int64).copy() % p
    n = A.shape[0]
    det = 1
    for k in range(n):
        idx = np.nonzero(A[k:, k])[0]
        if idx.size == 0:
            return 0
        i = k + int(idx[0])
        if i != k:
            A[[k, i]] = A[[i, k]]
            det = -det
        piv = int(A[k, k])
        det = det * piv % p
        inv = pow(piv, p - 2, p)
        if k + 1 < n:
            factors = (A[k + 1:, k] * inv) % p
            A[k + 1:, k + 1:] = (A[k + 1:, k + 1:] - np.outer(factors, A[k, k + 1:])) % p
    return det % p

md = mod_det(sub, P)
print("modular det mod", P, "=", md, "elapsed", round(time.time() - t0, 2), flush=True)
meta = {"prime_for_selection": P, "row_indices_in_1175_exchange_rows": [int(x) for x in rows],
        "col_indices_in_400_lines": [int(x) for x in cols], "modular_det_mod_1000003": int(md),
        "minor_matrix_txt": str(txt), "elapsed_to_write_s": round(time.time() - t0, 2)}
(OUT / "minor_selection.json").write_text(json.dumps(meta, indent=1) + "\n")
np.save(OUT / "minor_175x175.npy", sub.astype(np.int8))
print("wrote", txt, sub.shape)
