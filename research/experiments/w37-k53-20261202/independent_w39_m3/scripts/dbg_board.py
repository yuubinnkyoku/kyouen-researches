"""debug the spread / line-class structure"""
import itertools, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"

ADD = np.zeros((9, 9), dtype=np.int64)
MUL = np.zeros((9, 9), dtype=np.int64)
NEG = np.zeros(9, dtype=np.int64)
for x in range(9):
    a, b = x % 3, x // 3
    NEG[x] = (-a) % 3 + 3 * ((-b) % 3)
    for y in range(9):
        c, d = y % 3, y // 3
        ADD[x, y] = (a + c) % 3 + 3 * ((b + d) % 3)
        MUL[x, y] = (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)

vecs = np.array(list(itertools.product(range(9), repeat=4)), dtype=np.int64)


def fmul(a, b):
    return int(MUL[a, b])


def canon(v):
    v = [int(x) for x in v]
    j = next(i for i in range(4) if v[i] != 0)
    inv = next(e for e in range(1, 9) if fmul(v[j], e) == 1)
    return tuple(fmul(x, inv) for x in v)


nz = vecs[~np.all(vecs == 0, axis=1)]
reps = sorted({canon(v) for v in nz})
NP = len(reps)
REP = np.array(reps, dtype=np.int64)
pt_index = {r: i for i, r in enumerate(reps)}


def B_matrix(X, Y):
    out = np.zeros((len(X), len(Y)), dtype=np.int64)
    for (i, j, s) in ((0, 1, 1), (1, 0, -1), (2, 3, 1), (3, 2, -1)):
        t = MUL[X[:, i][:, None], Y[:, j][None, :]]
        out = ADD[out, t] if s == 1 else ADD[out, NEG[t]]
    return out


Bpp = B_matrix(REP, REP)
lines = set()
for p in range(NP):
    up = REP[p]
    js = [j for j in range(4) if up[j] != 0]
    j0 = js[0]
    inv = next(e for e in range(1, 9) if fmul(int(up[j0]), e) == 1)
    S = [q for q in range(NP) if q != p and Bpp[p, q] == 0]
    groups = {}
    for q in S:
        uq = REP[q]
        phi = fmul(int(uq[j0]), inv)
        w = [ADD[int(uq[i]) % 9, NEG[fmul(phi, int(up[i]))]] for i in range(4)]
        k = next(i for i in range(4) if w[i] != 0)
        iv = next(e for e in range(1, 9) if fmul(w[k], e) == 1)
        w = tuple(fmul(x, iv) for x in w)
        groups.setdefault(w, []).append(q)
    if len(groups) != 10 or any(len(g) != 9 for g in groups.values()):
        print("BAD group at p", p, len(groups), [len(g) for g in groups.values()])
        raise SystemExit
    for g in groups.values():
        lines.add(tuple(sorted([p] + g)))
lines = sorted(lines)
print("lines", len(lines), "sizes", {len(L) for L in lines})
# duplicate check / GQ check: do two lines share >=2 points?
pts_of = {}
for li, L in enumerate(lines):
    for p in L:
        pts_of.setdefault(p, []).append(li)
print("lines per point", {len(v) for v in pts_of.values()})
# pairwise intersections
import collections
share = collections.Counter()
for p in range(NP):
    ls = pts_of[p]
    for a in range(len(ls)):
        for b in range(a + 1, len(ls)):
            share[(ls[a], ls[b])] += 1
print("max pair sharing", max(share.values()), "num pairs", len(share))
print("expected pairs C(820,2)=", 820 * 819 // 2)
