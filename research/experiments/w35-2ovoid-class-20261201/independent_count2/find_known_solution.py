"""Find one explicit 2-ovoid of W(3,5) containing the fixed pair p=(1,0,0,0), q=(0,0,1,0).

Uses the stored 52-point 2-ovoid and a random walk in Sp(4,5) (products of
symplectic transvections) until its image contains p and q.  Used only as a
sanity target for the independent DPLL.
"""
import itertools
import json
import random

P = 5
INV = {0: 0, 1: 1, 2: 3, 3: 2, 4: 4}


def canon(v):
    for x in v:
        if x % P:
            f = INV[x % P]
            return tuple((y * f) % P for y in v)
    raise ValueError("zero")


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


pts = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
idx = {p: i for i, p in enumerate(pts)}


def matmul(A, Bm):
    return tuple(
        tuple(sum(A[i][k] * Bm[k][j] for k in range(4)) % P for j in range(4))
        for i in range(4)
    )


def transvection(v):
    # t_v(x) = x + B(x,v) v ; matrix I + v * w^T, w = (v1,-v0,v3,-v2)
    w = (v[1] % P, (-v[0]) % P, v[3] % P, (-v[2]) % P)
    return tuple(
        tuple(((1 if i == j else 0) + v[i] * w[j]) % P for j in range(4))
        for i in range(4)
    )


def apply(M, v):
    return canon(tuple(sum(M[i][j] * v[j] for j in range(4)) % P for i in range(4)))


stored = json.load(open(
    r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments"
    r"\cis-constant-intersection-20261201\output\w35_ovoid.json"))["points"]
Bset = [tuple(pts[i]) for i in stored]
Bcoords = [pts[i] for i in stored]

p_vec = (1, 0, 0, 0)
q_vec = (0, 0, 1, 0)
pidx = idx[p_vec]
qidx = idx[q_vec]
print("p", pidx, "q", qidx)

# Precompute transvection matrices for all 156 points.
tv = [transvection(v) for v in pts]

rng = random.Random(20261201)
found = None
for trial in range(20000):
    M = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))
    # random walk: 30 random transvections
    for _ in range(30):
        M = matmul(tv[rng.randrange(156)], M)
    img = [idx[apply(M, v)] for v in Bcoords]
    s = set(img)
    if len(s) == 52 and pidx in s and qidx in s:
        found = sorted(s)
        print("found at trial", trial)
        break

if found is None:
    raise SystemExit("no solution found")

# verify 2-ovoid with local board data (rebuild lines quickly)
lines = set()
for i in range(156):
    for j in range(i + 1, 156):
        if B(pts[i], pts[j]) == 0:
            L = frozenset(
                idx[canon(tuple((a * pts[i][k] + b * pts[j][k]) % P for k in range(4)))]
                for a in range(P) for b in range(P) if (a, b) != (0, 0))
            lines.add(L)
assert len(lines) == 156
assert all(len(set(L) & set(found)) == 2 for L in lines)
nb = {x: set() for x in range(156)}
for L in lines:
    for x in L:
        nb[x] |= L
    for x in L:
        nb[x].discard(x)
hist = {}
for a, b in itertools.combinations(found, 2):
    c = len(nb[a] & nb[b] & set(found))
    hist[c] = hist.get(c, 0) + 1
print("line hist ok; common-neighbour histogram:", dict(sorted(hist.items())))
json.dump({"points": found,
           "common_neighbour_histogram": {str(k): v for k, v in sorted(hist.items())}},
          open("known_solution.json", "w"), indent=1)
print("wrote known_solution.json")
