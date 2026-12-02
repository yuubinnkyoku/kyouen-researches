"""Step 2b: direct minimisation of lambda_max over the theta affine pattern.

    M(c) = J - A + sum_{(i,j) in E} c_ij E_ij ,   M_ij = 1 on the diagonal and on
    non-edges, free on edges.   alpha(G) <= lambda_max(M(c)) for EVERY c.

We minimise lambda_max by subgradient descent (grad = v v^T at a top eigenvector).
Keep-best guarantees a valid certificate.  Calibration: theta(H) = q^2 = 9, 25, 49.
"""
import json
import time

import numpy as np

from graph_lib import gmul, ginv, build_graph


def lmax(X):
    return float(np.linalg.eigvalsh(X)[-1])


def theta_subgrad(A, iters=400, eta=0.6, seed=0):
    n = A.shape[0]
    E = np.argwhere(np.triu(A.astype(bool)))
    ne = len(E)
    rng = np.random.default_rng(seed)
    x = np.zeros(ne)
    M0 = np.ones((n, n)) - A.astype(float)

    def build(x):
        M = M0.copy()
        M[E[:, 0], E[:, 1]] = x
        M[E[:, 1], E[:, 0]] = x
        return M

    best, bestx = np.inf, x.copy()
    for k in range(iters):
        M = build(x)
        w, V = np.linalg.eigh(M)
        l = w[-1]
        if l < best:
            best, bestx = l, x.copy()
        v = V[:, -1]
        g = 2.0 * v[E[:, 0]] * v[E[:, 1]]
        gn = np.linalg.norm(g)
        if gn < 1e-14:
            break
        step = eta * (l - 0.90 * best + 1e-3) / gn
        x = x - step * g
    M = build(bestx)
    return min(best, lmax(M)), M


def nbar(A, v=0):
    nb = A[v].astype(bool)
    idx = np.nonzero(~nb)[0]
    return idx[idx != v]


out = {}
for q in (3, 5, 7):
    t0 = time.time()
    A = build_graph(q, gmul(q), ginv(q, gmul(q)))
    n = q ** 3
    th, _ = theta_subgrad(A, iters=250)
    idx = nbar(A)
    A1 = A[np.ix_(idx, idx)]
    th1, M1 = theta_subgrad(A1, iters=500)
    rec = dict(q=q, n=n, nbar=int(A1.shape[0]), theta_H=th, theta_H_theory=q * q,
               theta_nbar=th1, bound_alpha=min(1.0 + th1, th),
               secs=round(time.time() - t0, 1))
    out[str(q)] = rec
    print('q=%(q)d n=%(n)d |NBar|=%(nbar)d  theta(H)>=... solver: %(theta_H).4f (theory %(theta_H_theory)d)'
          '  theta(NBar)=%(theta_nbar).4f  => alpha <= %(bound_alpha).4f  [%(secs).1fs]' % rec,
          flush=True)

with open('step2b_subgrad.json', 'w') as f:
    json.dump(out, f, indent=1)
print('OK')
