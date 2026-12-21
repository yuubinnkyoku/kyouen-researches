"""Cross-checks for the number of 2-ovoids (= hemisystems) of W(3,3).

Check A: eigenvector method with two different sets of 15 pivot coordinates.
Check B: direct backtracking on the line constraints (no linear algebra).
"""

from fractions import Fraction
from itertools import product, combinations
import math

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


# ------------------------------------------------- CHECK A: other basis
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


def rank_q(rows):
    if not rows:
        return 0
    return len(rref(rows)[1])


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


def pick_rows(order):
    sel = []
    for i in order:
        rows = [[basis[k][j] for k in range(nullity)] for j in sel + [i]]
        if rank_q(rows) == len(sel) + 1:
            sel.append(i)
        if len(sel) == nullity:
            break
    return sel


def enumerate_with_rows(sel):
    n = nullity
    BS = [[basis[k][i] for k in range(n)] for i in sel]
    aug = [[Fraction(BS[i][j]) for j in range(n)] +
           [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    Aa, pv = rref(aug)
    assert len(pv) == n
    BSi = [[Aa[i][n + j] for j in range(n)] for i in range(n)]
    Nmat = [[sum(basis[k][i] * BSi[k][j] for k in range(n)) for j in range(n)]
            for i in range(N)]
    den = 1
    for row in Nmat:
        for x in row:
            den = den * x.denominator // math.gcd(den, x.denominator)
    Nint = np.array([[int(x * den) for x in row] for row in Nmat], dtype=np.int64)
    signs = np.array(list(product([1, -1], repeat=n)), dtype=np.int64)
    U = signs @ Nint.T
    ok = np.all(np.abs(U) == den, axis=1)
    sols = set()
    for u in U[ok]:
        uu = tuple(int(x // den) for x in u)
        sols.add(uu if uu[0] == 1 else tuple(-x for x in uu))
    return sols


S1 = enumerate_with_rows(pick_rows(range(N)))
S2 = enumerate_with_rows(pick_rows(reversed(range(N))))
print("CHECK A: complementary pairs, pivot set 1 =", len(S1))
print("CHECK A: complementary pairs, pivot set 2 =", len(S2))
print("CHECK A: identical solution sets           =", S1 == S2)

# ------------------------------------------------- CHECK B: backtracking
point_lines = [[] for _ in range(N)]
for li, L in enumerate(LINES):
    for p in L:
        point_lines[p].append(li)

assign = [-1] * N
lcount = [0] * len(LINES)
trail_pts = []
trail_lines = []
solutions = []


def set0(p):
    if assign[p] == -1:
        assign[p] = 0
        trail_pts.append(p)


def set1(p):
    assign[p] = 1
    trail_pts.append(p)
    for l2 in point_lines[p]:
        lcount[l2] += 1
        trail_lines.append(l2)


def propagate(queue):
    while queue:
        li = queue.pop()
        L = LINES[li]
        unknown = [p for p in L if assign[p] == -1]
        if lcount[li] > 2:
            return False
        if lcount[li] == 2:
            for p in unknown:
                set0(p)
                for l2 in point_lines[p]:
                    queue.append(l2)
        elif lcount[li] + len(unknown) < 2:
            return False
    return True


def mark():
    return (len(trail_pts), len(trail_lines))


def undo(m):
    while len(trail_lines) > m[1]:
        li = trail_lines.pop()
        lcount[li] -= 1
    while len(trail_pts) > m[0]:
        p = trail_pts.pop()
        assign[p] = -1


def dfs():
    m = mark()
    if not propagate(list(range(len(LINES)))):
        undo(m)
        return
    best = None
    for li, L in enumerate(LINES):
        if lcount[li] < 2:
            unknown = [p for p in L if assign[p] == -1]
            if best is None or len(unknown) < len(best[1]):
                best = (li, unknown)
    if best is None:
        assert all(x != -1 for x in assign)
        solutions.append(tuple(assign))
        undo(m)
        return
    li, unknown = best
    need = 2 - lcount[li]
    for chosen in combinations(range(len(unknown)), need):
        m2 = mark()
        ok = True
        for k, p in enumerate(unknown):
            if k in chosen:
                set1(p)
            else:
                set0(p)
        if ok and propagate([li]):
            dfs()
        undo(m2)
    undo(m)


dfs()
pairs = set()
for s in solutions:
    key = s if s[0] == 1 else tuple(1 - x for x in s)
    pairs.add(key)
print("CHECK B: solution count (2-ovoids)          =", len(solutions))
print("CHECK B: complementary pairs                =", len(pairs))
print("CHECK B: all solutions meet each line twice =",
      all(sum(1 for p in L if s[p] == 1) == 2 for s in solutions for L in LINES))
S1_sets = {frozenset(i for i in range(N) if u[i] == 1) for u in S1}
B_sets = {frozenset(i for i in range(N) if s[i] == 1) for s in solutions}
comp = {frozenset(set(range(N)) - x) for x in S1_sets}
print("CHECK B: same 2-ovoids as eigenvector method:",
      B_sets == S1_sets or B_sets == comp)
