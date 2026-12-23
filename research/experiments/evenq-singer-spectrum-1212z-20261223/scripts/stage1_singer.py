"""Stage 1: build W(3,8)-compatible field, find an order-65 irreducible
degree-4 polynomial over F_8, its companion matrix, and an invariant
alternating form.  Pure Python, no external packages.

Mathematical outline
--------------------
W(3,q) at even q is self-dual (K1663).  K1688 left the q=8 m-ovoid /
m-cover spectrum undecided for m=2..7 (MILP time limit).  We attack it
constructively: an element sigma of order q^2+1 = 65 acts irreducibly on
F_8^4 (no fixed projective points, no invariant proper subspaces), so the
585 points and 585 totally isotropic lines split into 9 orbits of 65 each.
An <sigma>-invariant m-ovoid is then a union of point-orbits whose
orbit-incidence row sums are all exactly m; ditto m-covers with line
orbits.  That reduces the search to 2^9 subsets per side.

The companion matrix C of an irreducible degree-4 factor g of x^65-1 has
order 65 and is symplectic for some alternating form A (eigenvalues
zeta, zeta^8, zeta^64, zeta^512 pair as zeta*zeta^64 = zeta^65 = 1).  We
solve C^T A C = A for alternating A, then build the geometry with form A.
"""

import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom_even import Field, form as kit_form, build_W  # noqa: E402

F = Field(2, 3)
F.selftest()
Q = 8


# ---------------- polynomial arithmetic over F_8 ----------------
# polynomials are coefficient lists, low degree first

def poly_mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = F.add(out[i + j], F.mul(x, y))
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_mod(a, b):
    a = list(a)
    while a and len(a) >= len(b):
        c = a[-1]
        if c:
            shift = len(a) - len(b)
            for i, bc in enumerate(b):
                a[shift + i] = F.sub(a[shift + i], F.mul(bc, c))
        while a and a[-1] == 0:
            a.pop()
    return a


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        out.append(F.sub(x, y))
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_powmod(base, e, mod):
    """base^e mod mod, binary exponentiation."""
    result = [1]
    b = poly_mod(base, mod)
    while e > 0:
        if e & 1:
            result = poly_mod(poly_mul(result, b), mod)
        b = poly_mod(poly_mul(b, b), mod)
        e >>= 1
    return result


def find_order65_factors():
    """All monic degree-4 g over F_8 dividing x^65 - 1 whose roots have
    order exactly 65.  Root order is exactly 65 iff g | x^65-1 and
    g does not divide x^5-1 nor x^13-1 (65 = 5*13, and degree-4 roots
    cannot lie in a proper subfield since 65 does not divide 8^d-1 for
    d<4)."""
    found = []
    # enumerate monic degree-4 polys by iterating nonzero coefficient tuples
    import itertools
    for cs in itertools.product(range(Q), repeat=4):
        g = [cs[0], cs[1], cs[2], cs[3], 1]
        if poly_mod([0] + [0] * 0, g):  # placeholder never taken
            pass
        x65 = poly_powmod([0, 1], 65, g)
        one = [1]
        if x65 != one:
            continue
        # exclude root order 5 or 13
        if poly_powmod([0, 1], 5, g) == one:
            continue
        if poly_powmod([0, 1], 13, g) == one:
            continue
        found.append(tuple(g))
    return found


def companion(g):
    """Companion matrix of monic g = g0 + g1 x + g2 x^2 + g3 x^3 + x^4.
    Convention: C acts on column vectors; char poly = g; the matrix with
    subdiagonal ones and last column -g_i."""
    # standard companion (char poly x^4 + g3 x^3 + g2 x^2 + g1 x + g0):
    # [[0,0,0,-g0],[1,0,0,-g1],[0,1,0,-g2],[0,0,1,-g3]]  (over char 2, - = +)
    return [
        [0, 0, 0, g[0]],
        [1, 0, 0, g[1]],
        [0, 1, 0, g[2]],
        [0, 0, 1, g[3]],
    ]


# ---------------- matrix helpers over F_8 ----------------

def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    out = [[0] * p for _ in range(n)]
    for i in range(n):
        for k in range(m):
            a = A[i][k]
            if a:
                for j in range(p):
                    out[i][j] = F.add(out[i][j], F.mul(a, B[k][j]))
    return out


def mat_vec(A, v):
    out = [0] * len(A)
    for i, row in enumerate(A):
        acc = 0
        for j, a in enumerate(row):
            if a and v[j]:
                acc = F.add(acc, F.mul(a, v[j]))
        out[i] = acc
    return out


def mat_transpose(A):
    return [list(r) for r in zip(*A)]


def mat_pow(A, e):
    n = len(A)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    B = [row[:] for row in A]
    while e > 0:
        if e & 1:
            R = mat_mul(R, B)
        B = mat_mul(B, B)
        e >>= 1
    return R


def mat_sub(A, B):
    return [[F.sub(A[i][j], B[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def find_invariant_alternating_form(C):
    """Solve C^T A C = A for alternating A (A^T = A, diag 0), 6 unknowns
    a01,a02,a03,a12,a13,a23.  Return nondegenerate solution or None."""
    # unknown vector u = (a01, a02, a03, a12, a13, a23)
    def A_of(u):
        a01, a02, a03, a12, a13, a23 = u
        return [
            [0, a01, a02, a03],
            [a01, 0, a12, a13],
            [a02, a12, 0, a23],
            [a03, a13, a23, 0],
        ]

    # equations: 16 linear conditions in 6 unknowns over F_8.
    # Build the coefficient matrix M (16 x 6) and solve M u = 0.
    rows = []
    for i in range(4):
        for j in range(4):
            # (C^T A C)[i][j] - A[i][j] = 0, linear in u
            coef = [0] * 6
            for k, basis in enumerate([
                (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)
            ]):
                u = [0] * 6
                u[k] = 1
                A = A_of(u)
                CA = mat_mul(C, A)
                CAC = mat_mul(mat_transpose(C), CA)  # wait: C^T A C
                # recompute properly below
                break
            # proper computation for each basis vector:
            coef = []
            for k in range(6):
                u = [0] * 6
                u[k] = 1
                A = A_of(u)
                CA = mat_mul(mat_transpose(C), mat_mul(A, C))
                coef.append(F.sub(CA[i][j], A[i][j]))
            rows.append(coef)
    # solve rows . u == 0  (16 x 6 homogeneous system over F_8)
    # gaussian elimination
    M = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(6):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = F.inv(M[r][c])
        M[r] = [F.mul(x, inv) for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [F.sub(M[rr][j], F.mul(f, M[r][j])) for j in range(6)]
        pivots.append(c)
        r += 1
    free = [c for c in range(6) if c not in pivots]
    if not free:
        return None
    # solutions: free vars arbitrary; try all 8^len(free) combos, return the
    # first nondegenerate alternating one
    import itertools
    for combo in itertools.product(range(Q), repeat=len(free)):
        u = [0] * 6
        for fc, val in zip(free, combo):
            u[fc] = val
        for rc, c in enumerate(pivots):
            # row rc: sum over all cols = 0 -> pivot var = -sum(free terms)
            s = 0
            for fc, val in zip(free, combo):
                s = F.add(s, F.mul(M[rc][fc], val))
            u[c] = s  # in char 2, -s = s
        if all(x == 0 for x in u):
            continue
        A = A_of(u)
        if det_F8(A) != 0:
            return A
    return None


def det_F8(M):
    """Determinant by fraction-free elimination over F_8 (small matrix)."""
    M = [row[:] for row in M]
    n = len(M)
    det = 1
    for c in range(n):
        pr = None
        for r in range(c, n):
            if M[r][c] != 0:
                pr = r
                break
        if pr is None:
            return 0
        if pr != c:
            M[c], M[pr] = M[pr], M[c]
        det = F.mul(det, M[c][c])
        inv = F.inv(M[c][c])
        M[c] = [F.mul(x, inv) for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [F.sub(M[r][j], F.mul(f, M[c][j])) for j in range(n)]
    return det


def main():
    factors = find_order65_factors()
    print(f"order-65 irreducible degree-4 factors over F_8: {len(factors)}")
    assert len(factors) == 12, len(factors)

    g = list(factors[0])
    print("g =", g)
    C = companion(g)

    # order check: C^65 = I, and C^5, C^13 != I
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    assert mat_pow(C, 65) == I4
    assert mat_pow(C, 5) != I4
    assert mat_pow(C, 13) != I4
    print("companion matrix order: 65 OK")

    A = find_invariant_alternating_form(C)
    assert A is not None, "no nondegenerate alternating invariant form"
    print("invariant alternating form A:")
    for row in A:
        print("  ", row)
    assert det_F8(A) != 0
    assert all(A[i][i] == 0 for i in range(4))
    assert all(A[i][j] == A[j][i] for i in range(4) for j in range(4))
    # verify C^T A C = A exactly
    CA = mat_mul(mat_transpose(C), mat_mul(A, C))
    assert CA == A, "form invariance failed"
    print("C^T A C == A verified; det(A) != 0")

    # save stage-1 outputs for later stages
    import json
    with open(os.path.join(HERE, "stage1.json"), "w") as fh:
        json.dump({
            "g": g,
            "C": C,
            "A": A,
            "n_factors": len(factors),
        }, fh, indent=1)
    print("stage1.json written")


if __name__ == "__main__":
    main()
