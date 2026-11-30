"""Build and verify the board W(3,9) = GQ(9,9).

Points  = 1-dimensional subspaces of F_9^4.
Form    = B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2, alternating nondegenerate.
Lines   = totally isotropic 2-spaces (q+1 = 10 points each).

GF(9) = GF(3)[t]/(t^2+1); -1 is a nonsquare mod 3, so t^2+1 is irreducible
(checked below).  Field elements encoded as a0 + 3*a1  (a0,a1 in {0,1,2}),
i.e. componentwise GF(3) vector addition and the rule t^2 = -1 = 2.
"""
import json
import time
from itertools import product

T0 = time.time()

# ---------------- GF(9) arithmetic ----------------
def fadd(x, y):
    return ((x % 3 + y % 3) % 3) + 3 * (((x // 3) + (y // 3)) % 3)

def fneg(x):
    return ((-(x % 3)) % 3) + 3 * ((-(x // 3)) % 3)

def fmul(x, y):
    a0, a1 = x % 3, x // 3
    b0, b1 = y % 3, y // 3
    return ((a0 * b0 - a1 * b1) % 3) + 3 * ((a0 * b1 + a1 * b0) % 3)

def fsub(x, y):
    return fadd(x, fneg(y))

INV = {}
for _x in range(1, 9):
    for _y in range(1, 9):
        if fmul(_x, _y) == 1:
            INV[_x] = _y
assert len(INV) == 8, INV

# irreducibility of t^2 + 1 over GF(3): no root, degree 2 => irreducible
T_ELEM = 3  # coefficient vector (0,1) = t
assert fmul(T_ELEM, T_ELEM) == fneg(1), "t^2 != -1"
for c in (0, 1, 2):
    val = fadd(fmul(c, c), 1)  # c^2 + 1
    assert val != 0, f"t^2+1 has root {c}"
assert fmul(T_ELEM, T_ELEM) == 2  # t^2 = -1 = 2 in GF(3)

# ---------------- vectors over F_9 ----------------
def vadd(u, v):
    return tuple(fadd(u[i], v[i]) for i in range(4))

def vsmul(a, u):
    return tuple(fmul(a, u[i]) for i in range(4))

def vnorm(u):
    """Canonical representative of a nonzero 1D subspace: first nonzero
    coordinate scaled to 1."""
    for c in u:
        if c:
            inv = INV[c]
            return tuple(fmul(inv, x) for x in u)
    raise ValueError("zero vector")

def B(x, y):
    return fadd(fadd(fmul(x[0], y[1]), fneg(fmul(x[1], y[0]))),
                fadd(fmul(x[2], y[3]), fneg(fmul(x[3], y[2]))))

# ---------------- points ----------------
point_set = set()
for v in product(range(9), repeat=4):
    if v == (0, 0, 0, 0):
        continue
    point_set.add(vnorm(v))
pts = sorted(point_set)
n = len(pts)
assert n == 820, n
idx = {p: i for i, p in enumerate(pts)}

# ---------------- lines ----------------
lines = {}
for i in range(n):
    pi = pts[i]
    for j in range(i + 1, n):
        pj = pts[j]
        if B(pi, pj) != 0:
            continue
        L = [i]
        for a in range(9):
            # a*pi + pj ; a in F_9, never zero, not in span(pi)
            L.append(idx[vnorm(vadd(vsmul(a, pi), pj))])
        key = tuple(sorted(L))
        lines.setdefault(key, None)
line_list = sorted(lines.keys())
nl = len(line_list)
assert nl == 820, nl

# ---------------- verification ----------------
errors = []
for li, L in enumerate(line_list):
    if len(set(L)) != 10:
        errors.append(f"line {li} has {len(set(L))} distinct points")
        continue
    for a in range(10):
        for b in range(a + 1, 10):
            if B(pts[L[a]], pts[L[b]]) != 0:
                errors.append(f"line {li} not isotropic")
                break

deg = [0] * n
for L in line_list:
    for p in L:
        deg[p] += 1
assert min(deg) == 10 and max(deg) == 10, (min(deg), max(deg))

# pairs on at most one line, total collinear pairs
pair_set = set()
dup_pairs = 0
for L in line_list:
    for a in range(10):
        for b in range(a + 1, 10):
            pr = (L[a], L[b]) if L[a] < L[b] else (L[b], L[a])
            if pr in pair_set:
                dup_pairs += 1
            pair_set.add(pr)
collinear_pairs = len(pair_set)
assert dup_pairs == 0, dup_pairs
assert collinear_pairs == 820 * 45, collinear_pairs
assert collinear_pairs == nl * 45

# incidence graph connectivity
import collections
adj = [[] for _ in range(n)]
for L in line_list:
    for p in L:
        adj[p].extend([x for x in L if x != p])
seen = [False] * n
dq = collections.deque([0])
seen[0] = True
while dq:
    u = dq.popleft()
    for v in adj[u]:
        if not seen[v]:
            seen[v] = True
            dq.append(v)
assert all(seen), "incidence graph disconnected"

# ---------------- write board ----------------
with open("board.txt", "w") as f:
    f.write(f"{n} {nl}\n")
    for L in line_list:
        f.write(" ".join(map(str, L)) + "\n")

meta = {
    "field": "GF(9) = GF(3)[t]/(t^2+1), t^2 = -1",
    "form": "x0*y1 - x1*y0 + x2*y3 - x3*y2",
    "points": n,
    "lines": nl,
    "points_per_line": 10,
    "lines_per_point": 10,
    "collinear_pairs": collinear_pairs,
    "expected_collinear_pairs": 820 * 45,
    "duplicate_pairs": dup_pairs,
    "isotropic_line_errors": len(errors),
    "connected": True,
    "build_seconds": round(time.time() - T0, 3),
}
with open("board_meta.json", "w") as f:
    json.dump(meta, f, indent=2)
print(json.dumps(meta, indent=2))
print("points[:3] =", pts[:3])
print("line lengths ok; first line:", line_list[0])
