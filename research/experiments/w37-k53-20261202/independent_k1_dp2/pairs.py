"""Exact MIS of the subgraph induced by k pencils (lines through 0 in F_q^2).
Pencil direction mu=(1,0): fibres (x,0); lambda=(0,1): fibres (0,y).  k pencils:
k-1 arbitrary other directions plus mu.  Prints exact maxima for the root."""
import sys, json, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def induced(q, dirs):
    pts = []
    for (a, b) in dirs:                        # direction vector
        for x in range(q):
            u2, u3 = (x * a) % q, (x * b) % q
            if x == 0 and (a, b) != dirs[0]:
                continue                       # fibre 0 only once
            for t in range(q):
                pts.append((t, u2, u3))
    idx = {p: i for i, p in enumerate(pts)}
    E = []
    for i in range(len(pts)):
        t, a, b = pts[i]
        for j in range(i + 1, len(pts)):
            s, c, d = pts[j]
            if (t - s + a * d - b * c) % q == 0:
                E.append((i, j))
    return pts, E

def mis(pts, E, tl=120.0):
    n = len(pts)
    A = lil_matrix((len(E), n))
    for k, (i, j) in enumerate(E):
        A[k, i] = 1.0; A[k, j] = 1.0
    res = milp(-np.ones(n), constraints=[LinearConstraint(A.tocsr(), -np.inf, 1.0)],
               integrality=np.ones(n), bounds=Bounds(np.zeros(n), np.ones(n)),
               options={'time_limit': tl, 'mip_rel_gap': 0.0})
    S = [i for i in range(n) if res.x is not None and res.x[i] > 0.5]
    return S, (-res.fun if res.fun is not None else None), int(res.status)

if __name__ == '__main__':
    q = int(sys.argv[1])
    # dirs: (1,0),(0,1),(1,1),(1,2)...
    cand = [(1, 0), (0, 1)] + [(1, y) for y in range(1, q)] + [(y, 1) for y in range(2, q)] + [(1, 0)]
    seen = set()
    dirs = []
    for d in cand:
        if d not in seen:
            seen.add(d); dirs.append(d)
    for k in range(1, min(q + 1, len(dirs)) + 1):
        pts, E = induced(q, dirs[:k])
        S, val, st = mis(pts, E)
        print(json.dumps(dict(q=q, k=k, pts=len(pts), edges=len(E), alpha_pair=val, status=st)))
