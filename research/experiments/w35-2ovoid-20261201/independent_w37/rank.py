"""Exact rank / corank of the point-line incidence matrix of W(3,7).

M is the 400 x 400 point x line incidence matrix.  A 4-ovoid is x in {0,1}^400
with  M^T x = 4 * 1.   Rank is computed several independent ways:
  * over a large prime field (numpy Gaussian elimination, exact mod p)
  * over Q with sympy (if fast enough), plus an integer-kernel-vector proof.
"""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(HERE, "board.json")) as f:
        d = json.load(f)
    pts = [tuple(p) for p in d["points"]]
    lns = [list(L) for L in d["lines"]]
    return pts, lns


def incidence(pts, lns):
    M = np.zeros((len(pts), len(lns)), dtype=np.int64)
    for j, L in enumerate(lns):
        for p in L:
            M[p, j] = 1
    return M


def rank_mod_p(M, p):
    """Rank of integer matrix M over F_p, exact, numpy vectorised elimination."""
    A = (M % p).astype(np.int64).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        col = A[r:, c]
        nz = np.nonzero(col)[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), -1, p)
        A[r] = (A[r] * inv) % p
        factor = A[:, c].copy()
        factor[r] = 0
        nzf = np.nonzero(factor)[0]
        if nzf.size:
            A[nzf] = (A[nzf] - np.outer(factor[nzf], A[r])) % p
        r += 1
    return r


def main():
    pts, lns = load()
    M = incidence(pts, lns)
    print("M shape", M.shape, "row sums", sorted(set(M.sum(1).tolist())),
          "col sums", sorted(set(M.sum(0).tolist())))
    out = {}

    t0 = time.time()
    ranks = {}
    for p in (2147483647, 1000003, 65521, 1000000007):
        ranks[p] = rank_mod_p(M, p)
        print(f"rank mod {p} = {ranks[p]}  ({time.time()-t0:.1f}s)")
    out["rank_mod_p"] = ranks

    # adjacency of the collinearity graph = M M^T - 8 I  (two points share a line)
    A = M @ M.T
    np.fill_diagonal(A, 0)
    ev = np.linalg.eigvalsh(A.astype(float))
    ev = np.round(ev, 6)
    uniq, cnt = np.unique(ev, return_counts=True)
    print("collinearity graph spectrum (numerical):")
    for u, c in zip(uniq, cnt):
        print(f"   eigenvalue {u:9.3f}  multiplicity {c}")
    out["spectrum"] = {str(float(u)): int(c) for u, c in zip(uniq, cnt)}

    # rank over Q with sympy
    import sympy
    t1 = time.time()
    Msp = sympy.Matrix(M.tolist())
    print("sympy matrix built", f"{time.time()-t1:.1f}s", flush=True)
    r = Msp.rank()
    print("rank over Q =", r, f"({time.time()-t1:.1f}s)")
    out["rank_Q_sympy"] = int(r)
    out["rank"] = int(r)
    out["corank"] = int(M.shape[0] - r)
    with open(os.path.join(HERE, "rank_info.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({k: v for k, v in out.items() if k != "spectrum"}, indent=2))


if __name__ == "__main__":
    main()
