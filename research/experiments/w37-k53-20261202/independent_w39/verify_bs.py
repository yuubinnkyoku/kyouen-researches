"""Independent verifier for a blocking set of W(3,9).

Rebuilds F_9, the points of PG(3,9) and the bilinear form from scratch (not using
w39.npz) and checks the geometric criterion: S is a blocking set iff the complement
C = points \\ S contains no totally isotropic 2-space.  For every collinear pair
u,v in C the full 10-point span span(u,v) is tested; one span inside C refutes S.

usage: python verify_bs.py witness_k88_x.json
"""
import itertools
import json
import sys

Q = 9


def pr(e):
    return (e // 3, e % 3)


MUL = [[0] * Q for _ in range(Q)]
ADD = [[0] * Q for _ in range(Q)]
for e1 in range(Q):
    a1, b1 = pr(e1)
    for e2 in range(Q):
        a2, b2 = pr(e2)
        ADD[e1][e2] = 3 * ((a1 + a2) % 3) + ((b1 + b2) % 3)
        MUL[e1][e2] = 3 * ((a1 * a2 + 2 * b1 * b2) % 3) + ((a1 * b2 + a2 * b1) % 3)
INV = [0] * Q
for e in range(1, Q):
    for x in range(1, Q):
        if MUL[e][x] == 3:
            INV[e] = x


def add(u, v):
    return 3 * ((u // 3 + v // 3) % 3) + ((u % 3 + v % 3) % 3)


def neg(u):
    return 3 * ((-(u // 3)) % 3) + ((-(u % 3)) % 3)


def B(x, y):
    t1 = MUL[x[0]][y[1]]
    t2 = MUL[x[1]][y[0]]
    t3 = MUL[x[2]][y[3]]
    t4 = MUL[x[3]][y[2]]
    return add(add(t1, neg(t2)), add(t3, neg(t4)))


def canon(v):
    i = next(j for j in range(4) if v[j] != 0)
    c = INV[v[i]]
    return tuple(MUL[c][x] for x in v)


pts = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
assert len(pts) == 820, len(pts)
pidx = {p: i for i, p in enumerate(pts)}

fn = sys.argv[1]
W = json.load(open(fn))
S = [tuple(int(c) for c in p) for p in W["point_coordinates_F9"]]
Sidx = set()
for p in S:
    assert p in pidx, f"not a point: {p}"
    Sidx.add(pidx[p])
assert len(Sidx) == len(S), "duplicate points"
assert Sidx == set(W["point_indices"]), "index/coordinate mismatch"
print(f"witness {fn}: {len(Sidx)} points, coordinates valid, indices consistent")

C = [p for i, p in enumerate(pts) if i not in Sidx]
Cset = set(C)
print(f"complement size {len(C)}")
# every line must meet S: no totally isotropic 2-space inside C
bad = 0
tested = 0
for i in range(len(C)):
    for j in range(i + 1, len(C)):
        if B(C[i], C[j]) != 0:
            continue
        tested += 1
        inside = True
        for a in range(Q):
            for b in range(Q):
                if a == 0 and b == 0:
                    continue
                w = tuple(add(MUL[a][C[i][k]], MUL[b][C[j][k]]) for k in range(4))
                if canon(w) not in Cset:
                    inside = False
                    break
            if not inside:
                break
        if inside:
            bad += 1
            print("  line fully inside complement through", C[i], C[j])
print(f"collinear pairs tested inside complement: {tested}")
print(f"totally isotropic 2-spaces found in complement: {bad}")
print("RESULT:", "BLOCKING SET VERIFIED" if bad == 0 else "NOT A BLOCKING SET")
