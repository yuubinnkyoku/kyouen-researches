"""Step 4: independent verification of the LOWER half of theta(H) = q^2.

Explicit primal certificate  (translation invariant, zero on every edge, tr X = 1):

        X = (1/q^3) * ( I + A_{D2} / (q-1) ),      D2 = {(t,u) : t != 0, u != 0}.

Then
  * X_ij = 0 whenever j-i in S (an edge), because S, D1 and D2 are disjoint classes
    and only D2 carries a nonzero coefficient;
  * tr X = 1 since A_D2 has zero diagonal;
  * sum of all entries = 1 + n*|D2|/((q-1) q^3) = 1 + (q^2-1) = q^2, and
    X 1 = (1/q) 1, so tr(JX) = 1'X1 = q^3/q = q^2;
  * X >= 0 and lambda_max(X) = 1/q, because on the Fourier blocks
    rho_m(X) = (1/q^3)(I + rho_m(A_D2)/(q-1)) with lambda_min(rho_m(A_D2)) = -(q-1).

Hence theta(H) >= q^2, and step3 gives theta(H) <= q^2.
"""
import json

import numpy as np

from graph_lib import gmul, ginv, build_graph, classes

out = {}
for q in (3, 5, 7):
    n = q ** 3
    T = gmul(q)
    inv = ginv(q, T)
    A = build_graph(q, T, inv).astype(float)
    e, D1, S, D2 = classes(q)

    def classsum(D):
        idx = [(g[0] * q + g[1]) * q + g[2] for g in D]
        M = np.zeros((n, n))
        for g in range(n):
            M[g] = np.isin(T[inv[g]], idx)
        return M

    AD1, AD2 = classsum(D1), classsum(D2)
    assert np.allclose(np.ones((n, n)) - np.eye(n) - AD1 - AD2, A)

    X = (np.eye(n) + AD2 / (q - 1)) / n
    w = np.linalg.eigvalsh(0.5 * (X + X.T))
    rec = dict(q=q, n=n,
               tr=float(np.trace(X)),
               value=float(X.sum()),
               value_expected=q * q,
               min_eig=float(w.min()),
               max_eig=float(w.max()),
               edge_leak=float(np.abs(X[A.astype(bool)]).max()),
               X1_dev=float(np.abs(X.sum(1) - 1.0 / q).max()),
               lam_min_A_D2_block=float(np.linalg.eigvalsh(AD2).min()))
    out[str(q)] = rec
    print('q=%(q)d n=%(n)d  tr=%(tr).12f  tr(JX)=%(value).9f (want q^2=%(value_expected)d)'
          '  eig [%(min_eig).2e, %(max_eig).9f]  edge_leak=%(edge_leak).2e'
          '  |X1-1/q|max=%(X1_dev).2e' % rec)

with open('step4_primal.json', 'w') as f:
    json.dump(out, f, indent=1)
print('OK')
