"""Construction of a Singer-type element G in Sp(4,7) of order exactly 25.

Recipe (all from scratch):
 1. pick a monic irreducible quartic f over GF(7), F = GF(7^4) = GF(7)[t]/(f);
 2. take a generator g of F^* (order 2400) and zeta = g^96, of order 25;
 3. f_min = minimal polynomial of zeta over GF(7): prod_{i in {1,7,49,343 mod 25}} (x-zeta^i)
    = prod_{±1,±7} = a self-reciprocal quartic;
 4. C = companion matrix of f_min (order 25, char poly f_min);
 5. solve for C-invariant alternating forms A (space is 1-dimensional for a Singer cycle),
    check it is non-degenerate;
 6. symplectic Gram-Schmidt changes A into the standard form J, giving X = S^-1 C S in
    Sp(4,7) with X^T J X = J and order exactly 25.
"""

import gf7 as g


def find_irreducible_quartic():
    for a0 in range(7):
        for a1 in range(7):
            for a2 in range(7):
                for a3 in range(7):
                    F = g.GF7_4([a0, a1, a2, a3])
                    if F.is_irreducible():
                        return F
    raise RuntimeError("no irreducible quartic found")


def multiplicative_order(F, a):
    order = 7 ** 4 - 1
    e = order
    for prime in (2, 3, 5):
        while e % prime == 0:
            cand = e // prime
            if F.pow(a, cand) == F.one:
                e = cand
            else:
                break
    return e


def element_of_order(F, n, gen):
    assert (7 ** 4 - 1) % n == 0
    a = F.pow(gen, (7 ** 4 - 1) // n)
    assert F.pow(a, n) == F.one and F.pow(a, n // 5) != F.one
    return a


def min_poly_of(F, zeta):
    """Coefficients [a3,a2,a1,a0] of x^4 + a3 x^3 + a2 x^2 + a1 x + a0 over GF(7)."""
    orbit = [zeta]
    cur = zeta
    for _ in range(3):
        cur = F.pow(cur, 7)
        orbit.append(cur)
    # polynomial product in F[x]
    poly = [F.one]  # coefficients low->high
    for r in orbit:
        new = [F.zero] * (len(poly) + 1)
        for i, c in enumerate(poly):
            new[i + 1] = F.add(new[i + 1], c)
            new[i] = F.sub(new[i], F.mul(c, r))
        poly = new
    for c in poly:
        assert F.is_scalar(c), "minimal polynomial does not lie in GF(7)[x]"
    return [c[0] for c in poly]  # low -> high, length 5


def companion(coeffs):
    """Companion matrix (multiplication by t) of x^4 + a3x^3 + a2x^2 + a1x + a0."""
    a0, a1, a2, a3 = coeffs[0], coeffs[1], coeffs[2], coeffs[3]
    C = [[0] * 4 for _ in range(4)]
    for i in range(3):
        C[i + 1][i] = 1
    C[0][3] = (-a0) % 7
    C[1][3] = (-a1) % 7
    C[2][3] = (-a2) % 7
    C[3][3] = (-a3) % 7
    return C


def invariant_alternating_forms(C):
    """Basis of {A alternating : C^T A C = A} over GF(7)."""
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    # A = sum_{i<j} x_{ij} (E_ij - E_ji); build linear map x -> C^T A C - A entries
    CT = g.transpose(C)
    rows = []  # equations: 16 entries of C^T A C - A
    for (r, c) in [(i, j) for i in range(4) for j in range(4)]:
        row = []
        for (i, j) in pairs:
            # basis matrix E_ij - E_ji
            B = [[0] * 4 for _ in range(4)]
            B[i][j] = 1
            B[j][i] = -1 % 7
            T = g.matmul(g.matmul(CT, B), C)
            val = T[r][c] - B[r][c]
            row.append(val % 7)
        rows.append(row)
    basis = g.nullspace(rows)
    forms = []
    for x in basis:
        A = [[0] * 4 for _ in range(4)]
        for (i, j), xi in zip(pairs, x):
            A[i][j] = xi % 7
            A[j][i] = (-xi) % 7
        forms.append(A)
    return forms


def symplectic_basis_for(A):
    """Find S (columns b1..b4) with S^T A S = J."""
    def is_zero_vec(v):
        return all(x % 7 == 0 for x in v)

    # b1: some basis vector with A(b1, .) not identically zero
    b1 = None
    for i in range(4):
        e = [0, 0, 0, 0]
        e[i] = 1
        if any(x % 7 for x in g.matvec(A, e)):
            b1 = e
            break
    assert b1 is not None
    # b2: A(b1,b2) != 0
    b2 = None
    for i in range(4):
        e = [0, 0, 0, 0]
        e[i] = 1
        val = sum(a * b for a, b in zip(b1, g.matvec(A, e))) % 7
        if val:
            b2 = [(x * pow(val, -1, 7)) % 7 for x in e]
            break
    assert b2 is not None
    # complement W = {x : A(b1,x)=A(b2,x)=0}
    A1 = g.matvec(A, b1)
    A2 = g.matvec(A, b2)
    W = g.nullspace([A1, A2])
    assert len(W) == 2
    b3 = W[0]
    assert not is_zero_vec(b3)
    # b4 in W with A(b3,b4) != 0
    b4 = None
    for w in W:
        val = sum(a * b for a, b in zip(b3, g.matvec(A, w))) % 7
        if val:
            b4 = [(x * pow(val, -1, 7)) % 7 for x in w]
            break
    assert b4 is not None
    S = g.transpose([b1, b2, b3, b4])  # columns are the basis vectors
    return S


def polynomial_checks(F, coeffs):
    """Check that the monic quartic coeffs [a0..a3] divides x^25-1 but not x^5-1 and
    is self-reciprocal (a0 = 1 and a1 = a3).

    The test is carried out in R = GF(7)[x]/(f) itself (a fresh GF7_4 object) by
    computing the class of x there:  f | x^n - 1  <=>  x^n = 1 in R.
    """
    R = g.GF7_4([coeffs[0], coeffs[1], coeffs[2], coeffs[3]])
    t = (0, 1, 0, 0)  # the class of x in GF(7)[x]/(f)
    x25 = R.pow(t, 25)
    x5 = R.pow(t, 5)
    a0, a1, a2, a3 = coeffs[0], coeffs[1], coeffs[2], coeffs[3]
    return {
        "f_irreducible": R.is_irreducible(),
        "x^25 == 1 in GF(7)[x]/(f)": x25 == R.one,
        "x^5 != 1 in GF(7)[x]/(f)": x5 != R.one,
        "monic": True,
        "constant_term_1": a0 == 1,
        "self_reciprocal_a1_equals_a3": a1 == a3,
        "coeffs_low_to_high": [a0, a1, a2, a3, 1],
    }


def build_singer():
    F = find_irreducible_quartic()
    gen = None
    for c in range(2, 7):
        a = F.scalar(c)
        if multiplicative_order(F, a) == 7 ** 4 - 1:
            gen = a
            break
    if gen is None:
        # try t + c
        for c in range(7):
            a = (c % 7, 1, 0, 0)
            if multiplicative_order(F, a) == 7 ** 4 - 1:
                gen = a
                break
    assert gen is not None, "no generator found"
    zeta = element_of_order(F, 25, gen)
    mp = min_poly_of(F, zeta)
    C = companion(mp)
    forms = invariant_alternating_forms(C)
    A = None
    for f in forms:
        if g.det(f) != 0:
            A = f
            break
    assert A is not None, "no non-degenerate invariant alternating form"
    S = symplectic_basis_for(A)
    Sinv = g.inverse(S)
    X = g.matmul(g.matmul(Sinv, C), S)
    checks = polynomial_checks(F, mp)
    return {
        "poly_checks": checks,
        "field_poly": F.poly,
        "generator": gen,
        "zeta": zeta,
        "min_poly": mp,
        "companion": C,
        "invariant_forms": forms,
        "form_A": A,
        "S": S,
        "X": X,
    }


if __name__ == "__main__":
    import json

    d = build_singer()
    J = [[0, 1, 0, 0], [-1 % 7, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1 % 7, 0]]
    X = d["X"]
    print("field poly   ", d["field_poly"])
    print("min poly     ", d["min_poly"])
    print("X            ", X)
    print("X^T J X == J ", g.matmul(g.matmul(g.transpose(X), J), X) == J)
    print("order(X)     ", g.order(X))
    print("X^5 == I?    ", g.matmul(g.matmul(g.matmul(X, X), g.matmul(X, X)), X) == g.identity(4))
