"""Class 4 of the involutions of Aut(W(3,7)): g^2 = -I and similitude -1.

The three classes already handled are (g^2, similitude) = (I, +1) [inner, K1714],
(-I, +1) [pseudo, K1759] and (I, -1) [outer, K1741].  The square class of the
matrix square is an invariant of the projective class, because scaling u -> mu u
multiplies u^2 by the square mu^2, and -1 is a non-square mod 7.  So (-I, -1) is a
fourth class.  It is realised by multiplication by i in an F_49-structure where
the symplectic form is *self*-adjoint, B(ux,uy) = -B(x,y), instead of anti-self-
adjoint as in the pseudo case (K1759).

This script builds that operator in the coordinates of quotient.py by matching a
symplectic basis, and then the standard quotient model is run at m = 3 and m = 2.
"""
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, "../w37-quotient-exact-20261206")
import quotient as Q

q = 7
PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
IDENT = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
MINUS_I = [6, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6]
C4 = [0, 0, 1, 6, 0, 0]          # coefficients of B4 on the pairs below
PAIRS = [(i, j) for i in range(4) for j in range(i + 1, 4)]
VECS = [v for v in product(range(q), repeat=4) if any(v)]


def b4(x, y):
    return sum(c * (x[i] * y[j] - x[j] * y[i])
               for c, (i, j) in zip(C4, PAIRS)) % q


def b_repo(x, y):
    return Q.bilin(x, y, q)


def mul(a, b):
    return [sum(a[4 * i + t] * b[4 * t + j] for t in range(4)) % q
            for i in range(4) for j in range(4)]


def invert(m):
    n = 4
    A = [[m[4 * i + j] for j in range(n)] + [1 if i == j else 0 for j in range(n)]
         for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] % q)
        A[c], A[p] = A[p], A[c]
        iv = pow(A[c][c], q - 2, q)
        A[c] = [(x * iv) % q for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % q for x, y in zip(A[r], A[c])]
    return [A[i][j + n] for i in range(n) for j in range(n)]


def symplectic_basis():
    """(a1, a2, b1, b2) with b4(a_i,b_i)=1 and all other b4 pairs 0."""
    a1 = next(v for v in VECS if any(b4(v, w) for w in VECS))
    b1 = next(w for w in VECS if b4(a1, w) == 1)
    rest = [v for v in VECS if b4(a1, v) == 0 and b4(b1, v) == 0]
    a2 = next(v for v in rest if any(b4(v, w) for w in rest))
    b2 = next(w for w in rest if b4(a2, w) == 1)
    return a1, a2, b1, b2


def class4_matrix():
    a1, a2, b1, b2 = symplectic_basis()
    # P has columns a1,a2,b1,b2, so P^T M_repo P = J = M4 and S = P^{-1} is the
    # isometry B_repo(Sx,Sy) = B4(x,y) we need.
    P = [v[i] for i in range(4) for v in (a1, a2, b1, b2)]
    S = invert(P)
    assert all(b_repo(Q.apply(S, x, q), Q.apply(S, y, q)) == b4(x, y)
               for x in VECS for y in VECS), "S is not an isometry"
    U = mul(mul(S, PSEUDO), P)
    return U, (a1, a2, b1, b2, S)


def main():
    U, aux = class4_matrix()
    a1, a2, b1, b2, S = aux
    check = {
        "symplectic_basis": {"a1": a1, "a2": a2, "b1": b1, "b2": b2},
        "U": U,
        "U_squared_is_minus_I": mul(U, U) == MINUS_I,
        "U_order_4": mul(mul(U, U), mul(U, U)) == IDENT,
        "U_is_not_scalar": U != IDENT and mul(U, U) != IDENT,
    }
    pts, _lines = Q.geometry(q)
    sim = [c for c in range(q) if all(
        b_repo(Q.apply(U, a, q), Q.apply(U, b, q)) == (c * b_repo(a, b)) % q
        for a in pts for b in pts)]
    check["similitude"] = sim
    check["b4_is_alternating"] = all(b4(v, v) == 0 for v in VECS)
    check["b4_is_nondegenerate"] = all(
        any(b4(v, w) for w in VECS) for v in VECS if any(v))
    for k, v in check.items():
        print(k, "=", v)
    return U


if __name__ == "__main__":
    U = main()
    print("CLASS4 =", U)
