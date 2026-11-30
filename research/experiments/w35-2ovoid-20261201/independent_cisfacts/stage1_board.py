"""Stage 1: build the board, verify the GQ(5,5) axioms, ranks over Q, spectrum.

Run:  python stage1_board.py
Writes stage1.json in this directory.
"""
import json
import time

import numpy as np

from board import build_board, adjacency, incidence, verify_board, bform

t0 = time.time()

board = build_board()
checks = verify_board(board)
v, b = board["v"], board["b"]
print("v =", v, " b =", b)
for k, val in checks.items():
    print("  ", k, "=", val)
assert checks["v_156"] and checks["b_156"] and checks["all_lines_size_6"]
assert checks["r_6"] and checks["pairs_at_most_one_line"] and checks["points_covered"]

A = adjacency(board)
N = incidence(board)
pts = board["points"]

# --- exact integer identity:  N N^T = A + 6 I   (point-point incidence Gram) ----
NNt = [[0] * v for _ in range(v)]
for i in range(v):
    row_i, row_ii = N[i], NNt[i]
    for j in range(i, v):
        row_j = N[j]
        s = 0
        for c in range(b):
            s += row_i[c] * row_j[c]
        NNt[i][j] = s
        NNt[j][i] = s
ident_ok = all(NNt[i][j] == (A[i][j] + (6 if i == j else 0)) for i in range(v) for j in range(v))
print("N N^T == A + 6I :", ident_ok)

# --- exact integer identity:  A^2 = 30 I + 4 A + 6 (J - I - A)  => srg(156,30,4,6) ---
A2 = [[0] * v for _ in range(v)]
for i in range(v):
    Ai = A[i]
    for j in range(v):
        Aj = A[j]
        s = 0
        for c in range(v):
            s += Ai[c] * Aj[c]
        A2[i][j] = s
srg_ok = True
for i in range(v):
    for j in range(v):
        rhs = (30 if i == j else 0) + 4 * A[i][j] + (0 if i == j else 6 * (1 - A[i][j]))
        if A2[i][j] != rhs:
            srg_ok = False
print("A^2 == 30I + 4A + 6(J-I-A) :", srg_ok)
edges = sum(A[i][j] for i in range(v) for j in range(v)) // 2
print("edges =", edges, " (expect 156*30/2 =", 156 * 30 // 2, ")")

# --- spectrum (numpy; eigenvalues are the integers 30, 4, -6) ----------------------
M = np.array(A, dtype=float)
ev = np.linalg.eigvalsh(M)
evr = np.round(ev).astype(int)
assert np.max(np.abs(ev - evr)) < 1e-8
from collections import Counter
spec = Counter(evr.tolist())
print("spectrum:", dict(sorted(spec.items(), reverse=True)))
# exact trace cross-checks
tr1 = sum(evr)
tr2 = sum(x * x for x in evr)
print("trace A =", tr1, " (expect 0);  trace A^2 =", tr2, " (expect 2E =", 2 * edges, ")")
assert tr1 == 0 and tr2 == 2 * edges
assert spec[30] == 1 and spec[4] == 90 and spec[-6] == 65


# --- rank over Q: fraction-free (Bareiss) Gaussian elimination, full pivoting ------
# (validated against sympy on 500 random matrices, see _tmp_ranktest3.py)
def rank_int(M, n, m):
    A = [row[:] for row in M]
    prev = 1
    rank = 0
    for k in range(min(n, m)):
        piv = None
        for i in range(k, n):
            for j in range(k, m):
                if A[i][j] != 0:
                    piv = (i, j)
                    break
            if piv:
                break
        if piv is None:
            break
        i0, j0 = piv
        if i0 != k:
            A[k], A[i0] = A[i0], A[k]
        if j0 != k:
            for r in range(n):
                A[r][k], A[r][j0] = A[r][j0], A[r][k]
        pv = A[k][k]
        row_k = A[k]
        for i in range(k + 1, n):
            ar = A[i]
            f = ar[k]
            for j in range(k + 1, m):
                ar[j] = (ar[j] * pv - f * row_k[j]) // prev
            ar[k] = 0
        prev = pv
        rank += 1
    return rank


rankA = rank_int(A, v, v)
print("rank(A_collinearity) over Q :", rankA)
A6 = [[A[i][j] + (6 if i == j else 0) for j in range(v)] for i in range(v)]
rankA6 = rank_int(A6, v, v)
print("rank(A + 6I) over Q :", rankA6)
rankN = rank_int(N, v, b)
print("rank(incidence N) over Q :", rankN)

# cross-check by modular rank (rank mod p <= rank over Q, so equal values corroborate)
def rank_mod(M, n, m, p):
    A = [[x % p for x in row] for row in M]
    rank = 0
    for col in range(m):
        piv = None
        for r in range(rank, n):
            if A[r][col] % p:
                piv = r
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        prow = A[rank]
        for r in range(rank + 1, n):
            ar = A[r]
            f = (ar[col] * inv) % p
            if f == 0:
                continue
            for c in range(col, m):
                ar[c] = (ar[c] - f * prow[c]) % p
        rank += 1
        if rank == n:
            break
    return rank


bigp = 2_147_483_647
print("rank(A) mod p :", rank_mod(A, v, v, bigp), " rank(A+6I) mod p :", rank_mod(A6, v, v, bigp),
      " rank(N) mod p :", rank_mod(N, v, b, bigp))

out = {
    "board": {"v": v, "b": b, "k": 6, "r": 6, "lines": b, "checks": {k: (v2 if isinstance(v2, int) else bool(v2)) for k, v2 in checks.items()},
              "num_collinear_pairs": checks["num_collinear_pairs"], "num_all_pairs": checks["num_all_pairs"]},
    "identity_NNt_eq_A_plus_6I": ident_ok,
    "identity_srg_156_30_4_6": srg_ok,
    "edges": edges,
    "spectrum": {str(k): int(v2) for k, v2 in sorted(spec.items(), reverse=True)},
    "rank_A_collinearity": rankA,
    "rank_A_plus_6I": rankA6,
    "rank_incidence_N": rankN,
    "rank_mod_crosscheck": {"A": rank_mod(A, v, v, bigp), "A+6I": rank_mod(A6, v, v, bigp), "N": rank_mod(N, v, b, bigp)},
    "eigenvalue_minus6_multiplicity": int(spec[-6]),
    "seconds": round(time.time() - t0, 2),
}
with open("stage1.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("stage1.json written; seconds =", out["seconds"])
