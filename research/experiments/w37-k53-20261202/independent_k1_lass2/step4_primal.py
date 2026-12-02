"""Step 4: independent verification of the LOWER half of theta(H) = q^2.

X = (1/n) I + a A_D1 + b A_D2   (translation invariant, zero on every edge,
tr X = 1).  Choose (a,b) so that X 1 = (1/q) 1; then tr(JX) = 1'X1 = n/q = q^2,
so any PSD such X proves  theta(H) >= q^2,  and step3 gives theta(H) <= q^2.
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
    target = 1.0 / q - 1.0 / n                  # value of X1 needed
    best = None
    for b in np.linspace(0.0, 4.0 / n, 4001):
        a = (target - (q - 1) * (q * q - 1) * b) / (q - 1)
        X = np.eye(n) / n + a * AD1 + b * AD2
        w = np.linalg.eigvalsh(0.5 * (X + X.T))
        if w.min() >= -1e-10:
            val = float(X.sum())
            if best is None or val > best[0]:
                best = (val, float(a), float(b), float(w.min()), float(w.max()))
    rec = dict(q=q, n=n, value=best[0], a=best[1], b=best[2],
               min_eig=best[3], max_eig=best[4],
               theta_upper=q * q, expected_value=q * q)
    out[str(q)] = rec
    print('q=%(q)d  X PSD with X1=(1/q)1: value tr(JX)=%(value).9f  (should be q^2=%(expected_value)d)'
          '  a=%(a).6f b=%(b).6f  eig in [%(min_eig).2e, %(max_eig).6f]' % rec)

with open('step4_primal.json', 'w') as f:
    json.dump(out, f, indent=1)
print('OK')
