"""Linear-algebra attack on the m-ovoid equation A x = m * 1 over F_2.

If  b = m*1 (mod 2)  is NOT in the column space of A over F_2, then no 0/1
vector x (hence no m-ovoid) can satisfy A x = m*1 over Z.  This is a proof.

A x = m*1 over Z  =>  A x = m*1 over F_2 (necessary condition).
For m = 3 : 3*1 = 1 (mod 2).  For m = 2,4 : 0.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gq import Board

HERE = os.path.dirname(os.path.abspath(__file__))
b = Board(7)
N = b.np
NL = b.nl

# rows = lines as bitmasks over points
rows = []
for L in b.lines:
    m = 0
    for p in L:
        m |= 1 << p
    rows.append(m)


def gf2_solve(rows, nvars, rhs_bits):
    """Solve [rows] x = rhs_bits over F_2.  rows: list of int masks (len nvars bits).
    Returns (rank, solvable, particular_solution_mask or None, pivot_cols)."""
    n = len(rows)
    mat = list(rows)
    rhs = rhs_bits[:]
    pivots = []
    r = 0
    for col in range(nvars):
        # find pivot
        piv = None
        for i in range(r, n):
            if (mat[i] >> col) & 1:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        rhs[r], rhs[piv] = rhs[piv], rhs[r]
        for i in range(n):
            if i != r and ((mat[i] >> col) & 1):
                mat[i] ^= mat[r]
                rhs[i] ^= rhs[r]
        pivots.append(col)
        r += 1
        if r == n:
            break
    # inconsistency: zero row with rhs 1
    for i in range(r, n):
        if mat[i] == 0 and rhs[i]:
            return (r, False, None, pivots)
    # particular solution: free vars = 0
    sol = 0
    for i, col in enumerate(pivots):
        if rhs[i]:
            sol |= 1 << col
    return (r, True, sol, pivots)


report = {"q": 7, "n_points": N, "n_lines": NL}

# --- rank of A over F_2  and  consistency of A x = b ---
for label, mval in [("m2", 2), ("m3", 3), ("m4", 4), ("m1", 1), ("m5", 5), ("m6", 6), ("m7", 7), ("m8", 8)]:
    par = mval % 2
    rhs = [par] * NL
    rank, ok, sol, piv = gf2_solve(rows, N, rhs)
    report[label] = {
        "m": mval,
        "m_mod2": par,
        "rank_A_F2": rank,
        "nullity_A_F2": N - rank,
        "b_in_colspace": ok,
        "conclusion": ("NO m-ovoid exists (proof by F_2 linear algebra)"
                       if not ok else "F_2 test passes (not decisive)"),
    }

# rank of A^T over F_2 (same rank) -- and whether 1 is in row space etc.
# Also: rank of A over F_2 equals rank of A^T.  Report the left kernel dim.

print(json.dumps(report, indent=1))
with open(os.path.join(HERE, "gf2_report.json"), "w") as f:
    json.dump(report, f, indent=1)

# Save the affine solution space basis for m = 3 (mod 2), to constrain search.
par = 1
rhs = [par] * NL
rank, ok, sol, piv = gf2_solve(rows, N, rhs)
if ok:
    free = [c for c in range(N) if c not in set(piv)]
    print("free columns:", len(free))
    # for each free col, build a nullspace vector of A (mod 2)
    nullvecs = []
    pivset = set(piv)
    for fc in free:
        v = 1 << fc
        for i, col in enumerate(piv):
            # column `col` of A has entries; we need x_col = sum over free of ...
            pass
        nullvecs.append(v)
    with open(os.path.join(HERE, "gf2_solution_space.json"), "w") as f:
        json.dump({"rank": rank, "particular": sol, "free_cols": free}, f)
