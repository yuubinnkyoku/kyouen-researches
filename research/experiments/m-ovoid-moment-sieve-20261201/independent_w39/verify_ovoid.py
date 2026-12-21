"""Independent verifier for W(3,9) and for a claimed 3-ovoid.

Deliberately independent of board_build.py / search.c:
  * GF(9) elements are represented as pairs (a,b) with t^2 = -1,
    multiplication (a,b)(c,d) = (ac-bd, ad+bc).
  * points are rebuilt by enumerating all 6560 nonzero vectors.
  * lines are rebuilt by the "star at a point" method: for each point p,
    group its 90 isotropic neighbours by the 2-space they span with p.
  * the rebuilt line list is compared against board.txt.

Usage:
  python verify_ovoid.py                 # rebuild + verify board only
  python verify_ovoid.py sol.txt         # additionally verify the point set
"""
import json
import sys
from itertools import product

# ---------------- GF(9) as pairs ----------------
def padd(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)

def pneg(x):
    return ((-x[0]) % 3, (-x[1]) % 3)

def psub(x, y):
    return padd(x, pneg(y))

def pmul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % 3,
            (x[0] * y[1] + x[1] * y[0]) % 3)

def pinv(x):
    n = (x[0] * x[0] + x[1] * x[1]) % 3
    assert n != 0, "zero element has no inverse"
    ni = 1 if n == 1 else 2
    return ((x[0] * ni) % 3, ((-x[1]) % 3 * ni) % 3)

def enc(e):
    return e[0] + 3 * e[1]

def dec(v):
    return (v % 3, v // 3)

# ---------------- vectors ----------------
def vadd(u, v):
    return tuple(padd(u[i], v[i]) for i in range(4))

def vsmul(a, u):
    return tuple(pmul(a, u[i]) for i in range(4))

def vnorm(u):
    for c in u:
        if c != (0, 0):
            ic = pinv(c)
            return tuple(pmul(ic, x) for x in u)
    raise ValueError("zero vector")

def B(x, y):
    return padd(padd(pmul(x[0], y[1]), pneg(pmul(x[1], y[0]))),
                padd(pmul(x[2], y[3]), pneg(pmul(x[3], y[2]))))

# ---------------- rebuild points ----------------
pts_pairs = set()
for v in product(range(9), repeat=4):
    if v == (0, 0, 0, 0):
        continue
    pts_pairs.add(vnorm(tuple(dec(c) for c in v)))
pts = sorted(tuple(enc(c) for c in p) for p in pts_pairs)
n = len(pts)
assert n == 820, n
pairs = [tuple(dec(c) for c in p) for p in pts]
pts_index = {p: i for i, p in enumerate(pts)}

# ---------------- rebuild lines via stars at points ----------------
lines = set()
for i in range(n):
    pi = pairs[i]
    seen = set()
    for j in range(n):
        if i == j:
            continue
        pj = pairs[j]
        if B(pi, pj) != (0, 0):
            continue
        if j in seen:
            continue
        L = {i}
        for a in range(9):
            v = vadd(vsmul(dec(a), pi), pj)
            # convert normalized pair vector to encoded tuple -> index
            q = tuple(enc(c) for c in vnorm(v))
            L.add(pts_index[q])
        lines.add(tuple(sorted(L)))
        seen |= L
assert len(lines) == 820, len(lines)

# ---------------- compare with board.txt ----------------
data = open("board.txt").read().split()
it = iter(data)
nb, nl = int(next(it)), int(next(it))
assert (nb, nl) == (820, 820), (nb, nl)
board_lines = []
for _ in range(nl):
    board_lines.append(tuple(sorted(int(next(it)) for _ in range(10))))
assert sorted(board_lines) == sorted(lines), "rebuilt lines differ from board.txt"
assert len(set(board_lines)) == 820

# incidence checks on the rebuilt board
deg = [0] * n
for L in lines:
    for p in L:
        deg[p] += 1
assert min(deg) == max(deg) == 10
pairs_seen = set()
for L in lines:
    for a in range(10):
        for b in range(a + 1, 10):
            pairs_seen.add((L[a], L[b]))
assert len(pairs_seen) == 36900, len(pairs_seen)

print(json.dumps({"rebuilt_points": n, "rebuilt_lines": len(lines),
                  "collinear_pairs": len(pairs_seen),
                  "board_txt_matches_rebuild": True}))

if len(sys.argv) < 2:
    sys.exit(0)
M = int(sys.argv[2]) if len(sys.argv) > 2 else 3

# ---------------- verify claimed ovoid ----------------
S = sorted(set(int(x) for x in open(sys.argv[1]).read().split()))
Sset = set(S)
print("claimed size:", len(S))
assert len(S) == M * 82, len(S)
assert all(0 <= p < n for p in S)

counts = []
for L in lines:
    counts.append(sum(1 for p in L if p in Sset))
from collections import Counter
hist = Counter(counts)
print("line intersection histogram:", dict(sorted(hist.items())))
assert all(c == M for c in counts), "not an m-ovoid"

# plane (hyperplane P^perp) intersections
plane_hist = Counter()
for p in range(n):
    hp = 0
    for x in range(n):
        if B(pairs[p], pairs[x]) == (0, 0) and x in Sset:
            hp += 1
    plane_hist[hp] += 1
print("plane intersection histogram:", dict(sorted(plane_hist.items())))
exp_large = 1 + 10 * (M - 1)
exp_small = 10 * M
assert plane_hist[exp_large] == M * 82 and plane_hist[exp_small] == 820 - M * 82, plane_hist
print(f"VERIFIED: {M}-ovoid of W(3,9)")
