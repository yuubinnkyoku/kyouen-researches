"""Build W(3,9) = W(3,q) with q=9 from coordinates.

points   = 1-dim subspaces of F_9^4
form     B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2
lines    = totally isotropic 2-spaces (q+1 = 10 points each)

F_9 = F_3[t]/(t^2+1), t^2 = -1 = 2.  Element a+bt encoded as 3a+b.
Verifies 820 points / 820 lines / 10 per line / 10 per point / srg(820,90,8,10).
Writes w39.npz with points, lines (as padded index array), incidence.
"""
import itertools
import json
import time

import numpy as np

t0 = time.time()

# ---------------- F_9 arithmetic ----------------
Q = 9


def pr(e):
    return (e // 3, e % 3)


MUL = np.zeros((Q, Q), dtype=np.int16)
ADD = np.zeros((Q, Q), dtype=np.int16)
NEG = np.zeros(Q, dtype=np.int16)
for e1 in range(Q):
    a1, b1 = pr(e1)
    NEG[e1] = 3 * ((-a1) % 3) + ((-b1) % 3)
    for e2 in range(Q):
        a2, b2 = pr(e2)
        # (a1+b1 t)(a2+b2 t) = a1a2 + (a1b2+a2b1) t + b1b2 t^2,  t^2=2
        ADD[e1, e2] = 3 * ((a1 + a2) % 3) + ((b1 + b2) % 3)
        MUL[e1, e2] = 3 * ((a1 * a2 + 2 * b1 * b2) % 3) + ((a1 * b2 + a2 * b1) % 3)
SUB = ADD[:, NEG]

INV = np.zeros(Q, dtype=np.int16)
for e in range(1, Q):
    hits = np.nonzero(MUL[e] == 3)[0]  # 3 = 3*1+0 = 1 in F_9
    assert len(hits) == 1, (e, hits)
    INV[e] = hits[0]
# field sanity: no zero divisors, every nonzero invertible
assert all(len(set(MUL[e])) == Q for e in range(1, Q))
# t^2 = 2 :  t = 1 (3*0+1),  t^2 = -1 = 2 -> 3*2+0 = 6
assert MUL[1, 1] == 6 and ADD[MUL[1, 1], 3] == 0  # t^2 + 1 = 0

# ---------------- points ----------------
pts = []
for v in itertools.product(range(Q), repeat=4):
    if v == (0, 0, 0, 0):
        continue
    i = next(j for j in range(4) if v[j] != 0)
    c = INV[v[i]]
    w = tuple(int(MUL[c, x]) for x in v)
    pts.append(w)
pts = sorted(set(pts))
P = np.array(pts, dtype=np.int16)
n = len(P)
assert n == 820, n
idx = {tuple(int(x) for x in P[i]): i for i in range(n)}


def bilin(A, B):
    """B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 for rows of A x rows of B (broadcast (n,1,4)x(1,m,4))."""
    t1 = MUL[A[:, None, 0], B[None, :, 1]]
    t2 = MUL[A[:, None, 1], B[None, :, 0]]
    t3 = MUL[A[:, None, 2], B[None, :, 3]]
    t4 = MUL[A[:, None, 3], B[None, :, 2]]
    return ADD[SUB[t1, t2], SUB[t3, t4]]


GRAM = bilin(P, P)  # (n,n) values in F_9
assert np.all(np.diag(GRAM) == 0), "form must be alternating"
iso = GRAM == 0  # iso[i,j] : B(P_i,P_j)=0  <=> P_j in perp(P_i)
assert np.all(iso == iso.T)

# ---------------- lines ----------------
lines = {}
used_global = set()
for p in range(n):
    cand = np.nonzero(iso[p])[0]
    cand = [int(q) for q in cand if int(q) != p]
    # partition perp(p)\{p} into the 10 lines through p
    local = set(cand)
    got = 0
    while local:
        q = min(local)
        # line = span(p,q) = {a*p + b*q}, 10 points
        s = set()
        for a in range(Q):
            for b in range(Q):
                if a == 0 and b == 0:
                    continue
                w = tuple(int(ADD[MUL[a, P[p][k]], MUL[b, P[q][k]]]) for k in range(4))
                i = next(j for j in range(4) if w[j] != 0)
                c = INV[w[i]]
                w = tuple(int(MUL[c, x]) for x in w)
                s.add(idx[w])
        assert len(s) == Q + 1, (p, q, len(s))
        assert p in s and q in s
        key = tuple(sorted(s))
        if key not in lines:
            lines[key] = None
        local -= s
        got += 1
    assert got == 10, (p, got)
    used_global.add(p)

line_list = sorted(lines.keys())
L = np.array(line_list, dtype=np.int32)
m = len(L)
print(f"points {n}  lines {m}   ({time.time()-t0:.1f}s)")
assert n == 820 and m == 820, (n, m)

# ---------------- incidence ----------------
A = np.zeros((m, n), dtype=np.int8)
for i, ln in enumerate(line_list):
    A[i, ln] = 1
assert A.sum() == m * 10 == n * 10, (A.sum(),)
assert np.all(A.sum(axis=1) == 10), "10 points per line"
assert np.all(A.sum(axis=0) == 10), "10 lines per point"

# ---------------- srg(820,90,8,10) ----------------
# point graph: adjacent iff collinear (B=0, distinct)
Adj = (iso & ~np.eye(n, dtype=bool)).astype(np.int32)
assert np.all(Adj.sum(axis=1) == 90), "k=90"
G2 = Adj @ Adj
off = ~np.eye(n, dtype=bool)
lam = G2[off & (Adj == 1)]
mu = G2[off & (Adj == 0)]
assert set(np.unique(lam)) == {8}, np.unique(lam)
assert set(np.unique(mu)) == {10}, np.unique(mu)
print(f"srg({n},90,8,10) verified; lam={np.unique(lam)} mu={np.unique(mu)}")

# line graph / collinearity of points also determines: any two lines meet in <=1 point
AA = A @ A.T
assert np.all(np.diag(AA) == 10)
assert set(np.unique(AA[np.triu_indices(m, 1)])) == {0, 1}

# ---------------- pencils ----------------
perp = [np.nonzero(iso[i])[0] for i in range(n)]
assert all(len(x) == 91 for x in perp)
perp_mask = iso.copy()

np.savez_compressed(
    "w39.npz",
    P=P,
    L=L,
    A=np.packbits(A, axis=1),
    perp=np.packbits(perp_mask, axis=1),
    n=n,
    m=m,
)

meta = {
    "q": 9,
    "points": int(n),
    "lines": int(m),
    "points_per_line": 10,
    "lines_per_point": 10,
    "srg": [820, 90, 8, 10],
    "field": "F_3[t]/(t^2+1)",
    "form": "x0y1 - x1y0 + x2y3 - x3y2",
    "pairs_per_line": 45,
    "build_seconds": round(time.time() - t0, 2),
}
with open("w39_meta.json", "w") as f:
    json.dump(meta, f, indent=1)
print(json.dumps(meta))
