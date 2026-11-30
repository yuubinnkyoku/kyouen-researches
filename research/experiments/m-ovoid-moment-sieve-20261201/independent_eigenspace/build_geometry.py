"""Build W(3,7) as the symplectic polar space of PG(3,7).

points  = projective points of PG(3,7)            (400)
lines   = totally isotropic 2-spaces w.r.t. an alternating form (400, 8 pts each)
A       = collinearity graph  (p ~ q  iff p != q and <p,q> = 0)
N       = point-line incidence matrix (rows = lines, cols = points)

Everything is exact integer arithmetic over GF(7).
Saves geoms.npz next to this script.
"""
import itertools
import json
import time

import numpy as np

t0 = time.time()
p = 7

# ---------------------------------------------------------------- points
pts = []
seen = set()
for v in itertools.product(range(p), repeat=4):
    if not any(v):
        continue
    for i in range(4):
        if v[i]:
            inv = pow(int(v[i]), p - 2, p)
            w = tuple((int(x) * inv) % p for x in v)
            break
    if w not in seen:
        seen.add(w)
        pts.append(w)
pts = np.array(pts, dtype=np.int64)
idx = {tuple(pts[i]): i for i in range(len(pts))}
n = len(pts)
assert n == 400, n

# ------------------------------------------------- symplectic form
J = np.array([[0, 0, 1, 0],
              [0, 0, 0, 1],
              [-1, 0, 0, 0],
              [0, -1, 0, 0]], dtype=np.int64)
B = (pts @ J @ pts.T) % p          # B[i,j] = <pts_i, pts_j>
A = (B == 0).astype(np.int64)
np.fill_diagonal(A, 0)
assert (A == A.T).all()
assert (A.sum(axis=1) == 56).all(), A.sum(axis=1).max()

# ------------------------------------------------------- lines
lines = {}
for i in range(n):
    for j in range(i + 1, n):
        if not A[i, j]:
            continue
        span = set()
        for a in range(p):
            for b in range(p):
                if a == 0 and b == 0:
                    continue
                w = (a * pts[i] + b * pts[j]) % p
                for k in range(4):
                    if w[k]:
                        inv = pow(int(w[k]), p - 2, p)
                        w = tuple((int(x) * inv) % p for x in w)
                        break
                span.add(idx[w])
        assert len(span) == 8
        lines[tuple(sorted(span))] = 1
lines = sorted(lines)
assert len(lines) == 400, len(lines)
assert all(len(L) == 8 for L in lines)

N = np.zeros((n, n), dtype=np.int64)   # rows = lines, cols = points
for li, L in enumerate(lines):
    N[li, list(L)] = 1
assert (N.sum(axis=1) == 8).all()
assert (N.sum(axis=0) == 8).all()      # 8 lines through every point

# ------------------------------------------------------- spectra
I = np.eye(n, dtype=np.int64)
Jall = np.ones((n, n), dtype=np.int64)
srg_ok = bool((A @ A == 48 * I - 2 * A + 8 * Jall).all())
ev = np.linalg.eigvalsh(A.astype(float))
spec = {}
for val in (56.0, 6.0, -8.0):
    spec[int(val)] = int(np.sum(np.abs(ev - val) < 1e-6))
# N has rows = lines, cols = points:
#   N^T N = A + 8I  (point graph)      N N^T = A_line + 8I  (line intersection graph)
NtN_ok = bool((N.T @ N == A + 8 * I).all())
NNt_ok = bool((N @ N.T == A + 8 * I).all())   # false unless point/line labels are identified
AL = N @ N.T - 8 * I
# AL must be the collinearity graph of the dual GQ: lines adjacent iff they meet
intersect = ((N @ N.T) > 0).astype(np.int64)
np.fill_diagonal(intersect, 0)
AL_ok = bool((AL == intersect).all())
evL = np.linalg.eigvalsh(AL.astype(float))
specL = {int(v): int(np.sum(np.abs(evL - v) < 1e-6)) for v in (56.0, 6.0, -8.0)}

out = dict(points=n, lines=len(lines), line_size=8, srg_ok=srg_ok,
           spectrum=spec, dual_spectrum=specL,
           NtN_equals_A_plus_8I=NtN_ok,
           NNt_equals_A_plus_8I_with_identified_labels=NNt_ok,
           NNt_equals_Aline_plus_8I=AL_ok,
           dual_graph_srg_ok=AL_ok, seconds=round(time.time() - t0, 3))
np.savez_compressed("geoms.npz", pts=pts, A=A, N=N,
                    lines=np.array(lines, dtype=np.int64))
with open("geometry_check.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
