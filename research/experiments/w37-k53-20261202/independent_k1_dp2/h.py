"""H(q): chart of W(3,q). points (t,u2,u3) in F_q^3, adjacency
   t - s + w(u,v) = 0, w(u,v) = u2 v3 - u3 v2.
Also exposes fibre/pencil structure and exact MIS via HiGHS (scipy.milp).
"""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
import itertools, json, sys, time

def build(q):
    pts = [(t, a, b) for a in range(q) for b in range(q) for t in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    E = []
    for i in range(n):
        t, a, b = pts[i]
        for j in range(i + 1, n):
            s, c, d = pts[j]
            if (t - s + a * d - b * c) % q == 0:
                E.append((i, j))
    return pts, idx, E

def fib(pts, q):
    return (pts[0] % q) * 0 + ((pts[1] * q + pts[2]))  # fibre id a*q+b

def mis(pts, E, q, time_limit=60.0, fix0=False, extra=(), verbose=True):
    n = len(pts)
    rows = []
    rhs = []
    for (i, j) in E:
        rows.append((i, 1.0)); rows.append((j, 1.0))
        rhs.append(1.0)
    A = lil_matrix((len(E), n))
    for k, (i, j) in enumerate(E):
        A[k, i] = 1.0; A[k, j] = 1.0
    c = -np.ones(n)
    lo = np.zeros(n); hi = np.ones(n)
    if fix0:
        lo[0] = 1.0
    cons = [LinearConstraint(A.tocsr(), -np.inf, 1.0)]
    t0 = time.time()
    res = milp(c, constraints=cons, integrality=np.ones(n), bounds=Bounds(lo, hi),
               options={'time_limit': time_limit, 'mip_rel_gap': 0.0, 'disp': False})
    dt = time.time() - t0
    x = res.x
    S = [i for i in range(n) if x is not None and x[i] > 0.5]
    # verify
    bad = [(i, j) for (i, j) in E if i in set(S) and j in set(S)]
    out = dict(status=int(res.status), message=str(res.message), objective=None if res.fun is None else -res.fun,
               size=len(S), wall=round(dt, 3), bad_edges=len(bad))
    if verbose:
        print(json.dumps(out))
    return S, out

if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    pts, idx, E = build(q)
    print(json.dumps(dict(q=q, points=len(pts), edges=len(E), degree=sum(1 for (i,j) in E if i==0)+sum(1 for (i,j) in E if j==0))))
    S, out = mis(pts, E, q, tl, fix0=True)
    print("witness", [pts[i] for i in S])
