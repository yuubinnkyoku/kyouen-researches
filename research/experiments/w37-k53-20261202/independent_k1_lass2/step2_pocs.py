"""Step 2: theta of the neighbourhood-complement graph, by POCS + bisection.

theta(G) = min { lambda_max(M) : M symmetric, M_ij = 1 for i = j or i !~ j }.
Any such M certifies alpha(G) <= lambda_max(M).  POCS (alternate projection on the
affine pattern and on {0 <= M <= lam I}) converges into the intersection when
lam >= theta, so bisection locates theta from above.  Every returned matrix is
feasible, so the printed bounds are valid upper bounds regardless of convergence.

Calibration target (sibling's exact Fourier computation, independent of this code):
  theta(H) = q^2  for q = 3,5,7  ->  9, 25, 49.
"""
import json
import sys
import time

import numpy as np

from graph_lib import gmul, ginv, build_graph


def lmax(X):
    return float(np.linalg.eigvalsh(X)[-1])


class ThetaSDP:
    def __init__(self, A):
        self.n = A.shape[0]
        self.fixed = ~A.astype(bool)          # diagonal + non-edges -> forced to 1
        self.J = np.ones((self.n, self.n))

    def PA(self, X):
        Y = X.copy()
        Y[self.fixed] = 1.0
        return Y

    def PC(self, X, lam):
        w, V = np.linalg.eigh(X)
        np.clip(w, 0.0, lam, out=w)
        return (V * w) @ V.T

    def pocs(self, lam, iters, X):
        for _ in range(iters):
            X = self.PA(self.PC(X, lam))
        Y = self.PA(self.PC(X, lam))
        return Y, 0.5 * (Y + Y.T)

    def bound(self, iters=60, steps=9, X=None):
        """shrink lam while the projection still lands in the ball of radius lam"""
        X = self.J.copy() if X is None else X
        lam = float(self.n)
        best = lam
        for _ in range(steps):
            target = best * 0.97
            X, Y = self.pocs(target, iters, X)
            l = lmax(Y)
            if l < best:
                best = l
            else:
                break
        # final polish at the incumbent value
        X, Y = self.pocs(best, iters, X)
        l = lmax(Y)
        best = min(best, l)
        return best, Y


def nbar(A, v=0):
    nb = A[v].astype(bool)
    idx = np.nonzero(~nb)[0]
    return idx[idx != v]


out = {}
for q in (3, 5, 7):
    t0 = time.time()
    A = build_graph(q, gmul(q), ginv(q, gmul(q)))
    n = q ** 3
    sdp = ThetaSDP(A)
    # cheap warm start: the exact Hoffman-type matrix  J - c A,  c = n/(d - lam_min)
    th, _ = sdp.bound(iters=40, steps=6)
    idx = nbar(A)
    A1 = A[np.ix_(idx, idx)]
    sdp1 = ThetaSDP(A1)
    th1, _ = sdp1.bound(iters=40, steps=10)
    rec = dict(q=q, n=n, nbar=int(A1.shape[0]), theta_H=th, theta_H_theory=q * q,
               theta_nbar=th1, bound_alpha=1.0 + th1, secs=round(time.time() - t0, 1))
    out[str(q)] = rec
    print('q=%(q)d  n=%(n)d  |NBar|=%(nbar)d  theta(H)=%(theta_H).4f (theory %(theta_H_theory)d)'
          '  theta(NBar)=%(theta_nbar).4f  =>  alpha <= %(bound_alpha).4f   [%(secs).1fs]'
          % rec, flush=True)

with open('step2_pocs.json', 'w') as f:
    json.dump(out, f, indent=1)
print('OK')
