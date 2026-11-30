"""Independent enumeration of the 2-ovoids (= hemisystems) of W(3,3).

A hemisystem of W(3,3) is a set O of 20 points of the symplectic GQ W(3,3)
meeting each of the 40 lines in exactly 2 points.

Key reformulation (exact, proved in the report):
  u = 2*1_O - 1  satisfies  A u = -4 u,
where A is the collinearity matrix of W(3,3).  Indeed, for a line L with
s = sum_{P in L} u_P, summing (A u)_P over P in L gives 2s on one hand and
-4s on the other, hence s = 0 (every line has exactly two +1 and two -1).
So 2-ovoids are exactly the +-1 vectors of the (-4)-eigenspace of A.

We enumerate that eigenspace over Q exactly (nullspace of A+4I), pick 15
coordinates that are free, and enumerate the 2^15 sign patterns.

Output: number of 2-ovoids, number of complementary pairs, orbit consistency.
"""

from fractions import Fraction
from itertools import product
import math

import numpy as np


# ---------------------------------------------------------------- geometry
def canon(v):
    for x in v:
        if x % 3 != 0:
            inv = pow(int(x) % 3, -1, 3)
            return tuple((int(y) * inv) % 3 for y in v)
    raise ValueError("zero vector")


def vadd(u, v):
    return tuple((a + b) % 3 for a, b in zip(u, v))


def vscal(c, u):
    return tuple((c * a) % 3 for a in u)


POINTS = sorted({canon(v) for v in product(range(3), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(POINTS)}
N = len(POINTS)
assert N == 40, N


def form(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 3


# lines = totally isotropic 2-spaces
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
assert len(LINES) == 40, len(LINES)
assert all(len(L) == 4 for L in LINES)

# collinearity matrix
A = np.zeros((N, N), dtype=np.int64)
for i in range(N):
    for j in range(N):
        if i != j and form(POINTS[i], POINTS[j]) == 0:
            A[i, j] = 1
assert (A.sum(axis=1) == 12).all()


# ------------------------------------------------- exact rational nullspace
def rref(M):
    M = [[Fraction(x) for x in row] for row in M]
    rows, cols = len(M), len(M[0])
    pivots = []
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    return M, pivots


Mmat = [[int(A[i, j]) + (4 if i == j else 0) for j in range(N)] for i in range(N)]
R, pivots = rref(Mmat)
rank = len(pivots)
nullity = N - rank
print("rank(A+4I) =", rank, " nullity =", nullity)
assert nullity == 15

free = [c for c in range(N) if c not in set(pivots)]
basis = []  # each a length-N vector (list of Fraction)
for f in free:
    vec = [Fraction(0)] * N
    vec[f] = Fraction(1)
    for row, pc in enumerate(pivots):
        vec[pc] = -R[row][f]
    basis.append(vec)


def rank_q(rows):
    if not rows:
        return 0
    M = [[Fraction(x) for x in row] for row in rows]
    _, pv = rref(M)
    return len(pv)


# choose 15 coordinates (rows of the 40 x 15 basis matrix) giving a basis
sel = []
for i in range(N):
    trial = sel + [i]
    rows = [[basis[k][i] for k in range(nullity)] for i in trial]
    if rank_q(rows) == len(trial):
        sel.append(i)
    if len(sel) == nullity:
        break
assert len(sel) == nullity, len(sel)

B = [[basis[k][i] for k in range(nullity)] for i in range(N)]  # 40 x 15
BS = [[basis[k][i] for k in range(nullity)] for i in sel]  # 15 x 15


def inv_q(M):
    n = len(M)
    aug = [[Fraction(M[i][j]) for j in range(n)] +
           [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    Aa, pv = rref(aug)
    assert len(pv) == n and pv == list(range(n))
    return [[Aa[i][n + j] for j in range(n)] for i in range(n)]


BSi = inv_q(BS)
# Nmat = B @ BSi   (40 x 15);  u = Nmat @ s, s in {+-1}^15
Nmat = [[sum(B[i][k] * BSi[k][j] for k in range(nullity))
         for j in range(nullity)] for i in range(N)]

den = 1
for row in Nmat:
    for x in row:
        den = den * x.denominator // math.gcd(den, x.denominator)
Nint = np.array([[int(x * den) for x in row] for row in Nmat], dtype=np.int64)
print("common denominator =", den, " max |Nint| =", int(np.abs(Nint).max()))

signs = np.array(list(product([1, -1], repeat=nullity)), dtype=np.int64)
U = signs @ Nint.T          # 32768 x 40
valid = np.all(np.abs(U) == den, axis=1)
sols = U[valid]
print("raw +-1 solutions of A u = -4u :", len(sols))

# verify and dedupe up to complement
seen = set()
ovoids = []
for u in sols:
    uu = tuple(int(x // den) for x in u)
    assert sum(1 for x in uu if x == 1) == 20
    for L in LINES:
        assert sum(1 for i in L if uu[i] == 1) == 2, (L, uu)
    key = uu if uu[0] == 1 else tuple(-x for x in uu)
    if key not in seen:
        seen.add(key)
        ovoids.append(uu)

print("number of 2-ovoids of W(3,3)        :", len(sols))
print("number of complementary pairs       :", len(seen))
assert len(sols) == 2 * len(seen)

# induced collinearity graph on one 2-ovoid
u = ovoids[0]
O = [i for i in range(N) if u[i] == 1]
deg = {i: sum(1 for j in O if j != i and A[i, j]) for i in O}
lam = {i: sum(1 for j in O if j != i and A[i, j] and
              sum(1 for k in O if k not in (i, j) and A[i, k] and A[j, k]))
       for i in O}
print("induced graph: 20 vertices, degree set =", sorted(set(deg.values())),
      ", common-neighbour counts on edges =", sorted(set(lam.values())))
print("orbit arithmetic check: |PSp(4,3)| = 25920, |S5| = 120, 25920/120 =",
      25920 // 120)
