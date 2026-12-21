"""Orbit of a hemisystem of W(3,3) under PSp(4,3).

Builds Sp(4,3) from symplectic transvections, checks |Sp| = 51840,
quotients by +-I to get the projective action of PSp(4,3) on the 40 points,
and computes the orbit of one 2-ovoid (and of its complement).

If the orbit has size 432 -> one PSp-orbit; if 216 -> two PSp-orbits.
"""

from fractions import Fraction
from itertools import product
import math
import sys

import numpy as np

# ---------------------------------------------------------------- geometry
def canon(v):
    for x in v:
        if x % 3 != 0:
            inv = pow(int(x) % 3, -1, 3)
            return tuple((int(y) * inv) % 3 for y in v)
    raise ValueError


def vadd(u, v):
    return tuple((a + b) % 3 for a, b in zip(u, v))


def vscal(c, u):
    return tuple((c * a) % 3 for a in u)


POINTS = sorted({canon(v) for v in product(range(3), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(POINTS)}
N = len(POINTS)


def form(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 3


line_set = set()
for i in range(N):
    p = POINTS[i]
    for j in range(i + 1, N):
        q = POINTS[j]
        if form(p, q) != 0:
            continue
        span = set()
        for a in range(3):
            for c in range(3):
                if a == 0 and c == 0:
                    continue
                span.add(IDX[canon(vadd(vscal(a, p), vscal(c, q)))])
        line_set.add(frozenset(span))
LINES = sorted((tuple(sorted(s)) for s in line_set))
A = np.zeros((N, N), dtype=np.int64)
for i in range(N):
    for j in range(N):
        if i != j and form(POINTS[i], POINTS[j]) == 0:
            A[i, j] = 1


# ------------------------------------------- one 2-ovoid via the eigenspace
def rref(M):
    M = [[Fraction(x) for x in row] for row in M]
    rows, cols = len(M), len(M[0])
    piv, r = [], 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    return M, piv


Mm = [[int(A[i, j]) + (4 if i == j else 0) for j in range(N)] for i in range(N)]
R, pivots = rref(Mm)
nullity = N - len(pivots)
free = [c for c in range(N) if c not in set(pivots)]
basis = []
for f in free:
    vec = [Fraction(0)] * N
    vec[f] = Fraction(1)
    for row, pc in enumerate(pivots):
        vec[pc] = -R[row][f]
    basis.append(vec)

sel = []
for i in range(N):
    rows = [[basis[k][j] for k in range(nullity)] for j in sel + [i]]
    if len(rref(rows)[1]) == len(sel) + 1:
        sel.append(i)
    if len(sel) == nullity:
        break
BS = [[basis[k][i] for k in range(nullity)] for i in sel]
aug = [[Fraction(BS[i][j]) for j in range(nullity)] +
       [Fraction(1 if i == j else 0) for j in range(nullity)] for i in range(nullity)]
Aa, pv = rref(aug)
BSi = [[Aa[i][nullity + j] for j in range(nullity)] for i in range(nullity)]
Nmat = [[sum(basis[k][i] * BSi[k][j] for k in range(nullity)) for j in range(nullity)]
        for i in range(N)]
den = 1
for row in Nmat:
    for x in row:
        den = den * x.denominator // math.gcd(den, x.denominator)
Nint = np.array([[int(x * den) for x in row] for row in Nmat], dtype=np.int64)
signs = np.array(list(product([1, -1], repeat=nullity)), dtype=np.int64)
U = signs @ Nint.T
ok = np.all(np.abs(U) == den, axis=1)
u0 = U[ok][0]
u0 = tuple(int(x // den) for x in u0)
O = frozenset(i for i in range(N) if u0[i] == 1)
OC = frozenset(set(range(N)) - O)
print("one 2-ovoid:", sorted(O)[:8], "... |O| =", len(O))

# ------------------------------------------------------- Sp(4,3) generation
def mat_of_transvection(v):
    # tau_v(x) = x + b(x,v) v ; columns = images of basis vectors
    cols = []
    for i in range(4):
        e = tuple(1 if k == i else 0 for k in range(4))
        img = vadd(e, vscal(form(e, v), v))
        cols.append(img)
    # row-major matrix
    return tuple(cols[j][i] for i in range(4) for j in range(4))


def mmul(A, B):
    return tuple(
        (A[4 * i + 0] * B[0 + j] + A[4 * i + 1] * B[4 + j] +
         A[4 * i + 2] * B[8 + j] + A[4 * i + 3] * B[12 + j]) % 3
        for i in range(4) for j in range(4))


def mneg(A):
    return tuple((-x) % 3 for x in A)


ident = tuple(1 if i % 5 == 0 else 0 for i in range(16))
gen_vs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
          (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1)]
gens = [mat_of_transvection(v) for v in gen_vs]
assert all(g != ident for g in gens)

seen = {ident}
frontier = [ident]
while frontier:
    new = []
    for A in frontier:
        for B in gens:
            C = mmul(A, B)
            if C not in seen:
                seen.add(C)
                new.append(C)
    frontier = new
print("|Sp(4,3)| generated =", len(seen), "(expected 51840)")

# projective matrices modulo +-I
proj = {}
for A in seen:
    key = min(A, mneg(A))
    proj[key] = True
proj_mats = list(proj.keys())
print("|PSp(4,3)| =", len(proj_mats), "(expected 25920)")


def point_image(A, p):
    v = POINTS[p]
    w = tuple((A[4 * i + 0] * v[0] + A[4 * i + 1] * v[1] +
               A[4 * i + 2] * v[2] + A[4 * i + 3] * v[3]) % 3 for i in range(4))
    return IDX[canon(w)]


def perm_of(A):
    return tuple(point_image(A, p) for p in range(N))


perms = [perm_of(A) for A in proj_mats]
# sanity: permutations are bijections
assert all(len(set(pm)) == N for pm in perms[:50])

orbit = set()
orbit_c = set()
for pm in perms:
    orbit.add(frozenset(pm[p] for p in O))
    orbit_c.add(frozenset(pm[p] for p in OC))
print("|PSp(4,3)-orbit of O|          =", len(orbit))
print("|PSp(4,3)-orbit of O^c|        =", len(orbit_c))
print("complement in same orbit       =", OC in orbit)
print("stabilizer order in PSp        =", len(proj_mats) // len(orbit))
