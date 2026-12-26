"""Linear-algebraic analysis of reduced R model: M x + B y = 2*1, y a 2-factor."""
from __future__ import annotations
import json, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
d = np.load(HERE / "reduced_model.npz")
M, B, D = d["M"].astype(np.int64), d["B"].astype(np.int64), d["D"].astype(np.int64)


def rref_mod(A, p):
    """RREF mod prime p; returns (R, pivots, rank)."""
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        # find pivot
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        # eliminate all other rows
        col = A[:, c].copy()
        rows = np.nonzero(col)[0]
        for rr in rows:
            if rr != r:
                A[rr] = (A[rr] - col[rr] * A[r]) % p
        piv.append(c)
        r += 1
        if r == m:
            break
    return A, piv, r


def left_null_basis(A, p):
    """Basis of {w: w^T A = 0} over GF(p)."""
    AT = A.T
    R, piv, rank = rref_mod(AT, p)
    n = A.shape[0]  # columns of AT = rows of A
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for row, pc in enumerate(piv):
            v[pc] = (-R[row, f]) % p
        assert np.all((v @ A) % p == 0)
        basis.append(v)
    return np.array(basis, dtype=np.int64), rank


out = {}
for p in [2, 3, 5, 7, 11, 13]:
    t = time.time()
    LN, rank = left_null_basis(M, p)
    print(f"GF({p}): rank(M)={rank}, left-null dim={len(LN)} ({time.time()-t:.1f}s)", flush=True)
    out[str(p)] = dict(rank=int(rank), left_null_dim=int(len(LN)))

# GF(2) detailed: constraints on y from w^T(2*1 - B y)=0
p = 2
LN, rank = left_null_basis(M, p)
# Since 2=0 mod2, RHS r = -B y = B y mod2, so need w^T B y =0
C = (LN @ B) % p  # each row: coefficients on y
print("GF2: number left-null relations constraining y:", len(LN), "unique C rows:", len(set(map(tuple, C.tolist()))), flush=True)
# Find constraints in terms of 64 fixed lines y, where y is 2-factor edges of K_{8,8}
# Enumerate row weights of C to see support on fixed lines
wts = sorted(set(int(x.sum()) for x in C))
print("GF2 C row weights:", wts, flush=True)
# Stabilizer structure: which fixed lines appear; maybe C constraints imply something on F
# Also compute for GF3, GF7 conditions on r: w^T r = 2 sum w - w^T B y =0 => (w^T B) y = 2 sum w
for p in [3, 5, 7]:
    LNp, rankp = left_null_basis(M, p)
    Cp = (LNp @ B) % p
    rhs = (2 * LNp.sum(1)) % p
    # check whether rhs in row space of Cp? At least count zero/nonzero patterns
    print(f"GF({p}): w^T B y = rhs; C shape {Cp.shape}, rhs nonzero count {int((rhs!=0).sum())}, C nonzero rows {int((Cp!=0).any(1).sum())}", flush=True)

# Rational rank / left nullspace via sympy (may be somewhat slow)
try:
    import sympy as sp
    t = time.time()
    Ms = sp.Matrix(M.tolist())
    ns = Ms.T.nullspace()
    print(f"Q: rank(M)={Ms.rank()}, left-null dim={len(ns)} ({time.time()-t:.1f}s)", flush=True)
    out["Q"] = dict(rank=int(Ms.rank()), left_null_dim=len(ns))
    # save integer-scaled left null basis
    bas = []
    for v in ns:
        den = 1
        for x in v:
            den = sp.ilcm(den, x.q)
        vec = [int(x * den) for x in v]
        bas.append(vec)
    np.save(HERE / "leftnull_Q.npy", np.array(bas, dtype=object), allow_pickle=True)
    (HERE / "linear_analysis.json").write_text(json.dumps(out, indent=1) + "\n")
except Exception as e:
    print("sympy failed:", type(e).__name__, e, flush=True)
    (HERE / "linear_analysis.json").write_text(json.dumps(out, indent=1) + "\n")
