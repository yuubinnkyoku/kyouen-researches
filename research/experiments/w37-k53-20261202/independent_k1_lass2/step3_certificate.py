"""Step 3: exact certificates.

CLAIM A.  theta(H) = q^2 exactly (9, 25, 49), so the level-1 SDP bound is 49 at q=7.
   Upper: Aut-invariant dual certificate  cI - J + cA >= 0  with c = q^2/(q+1)
          (= 49/8 at q=7); equivalently lambda_max(J - cA) = q^2, using
          lambda_min(A) = -(q+1).
   Lower: Aut-invariant 3-parameter primal (sibling's coefficients)
          X = tI + a A_D1 + b A_D2,  t = 1/q^3,  X >= 0, X = 0 on edges, tr X = 1
          =>  theta >= tr(JX) = q^2.
   Hence theta(H) = q^2.  The "43" in the task statement is not the theta value:
   343/43 is only a valid lower bound for theta(complement), and the true value is
   theta(complement) = q = 7 (>= omega(complement) = q, fibre = clique of size q).

CLAIM B.  alpha(H) = 1 + alpha(H[NBar(P)]) for every vertex P (H is vertex
   transitive: all q^3 left translations are automorphisms).  Consequence:
   alpha(H) <= 1 + theta(H[NBar(P)]).

CLAIM C.  calibration: for q=3 the refined bound gives alpha <= 7 (true 6)
   while theta(H) = 9.
"""
import json

import numpy as np

from graph_lib import gmul, ginv, build_graph, classes

AB = {3: (7.703703703648007e-05, 0.018480000000000274),
      5: (0.00039999999998929087, 0.0019000000000026773),
      7: (0.00039545189505385504, 0.0004199999999983106)}

out = {}
for q in (3, 5, 7):
    n = q ** 3
    T = gmul(q)
    inv = ginv(q, T)
    A = build_graph(q, T, inv).astype(float)
    d = float(A.sum(1)[0])
    e, D1, S, D2 = classes(q)

    def classsum(D):
        idx = [(g[0] * q + g[1]) * q + g[2] for g in D]
        M = np.zeros((n, n))
        for g in range(n):
            M[g] = np.isin(T[inv[g]], idx)
        return M

    AD1, AD2 = classsum(D1), classsum(D2)
    assert np.allclose(np.ones((n, n)) - np.eye(n) - AD1 - AD2, A), "classes wrong"

    perm_bad = 0
    for g in range(n):
        P = np.zeros((n, n))
        P[T[g], np.arange(n)] = 1.0
        if not np.allclose(P @ A, A @ P):
            perm_bad += 1

    c = n / (d + q + 1)                      # q^2/(q+1) = 49/8 at q=7
    cert = (q * q) * np.eye(n) - np.ones((n, n)) + c * A     # the dual certificate
    lmax_JcA = float(np.linalg.eigvalsh(np.ones((n, n)) - c * A).max())
    cert_min = float(np.linalg.eigvalsh(0.5 * (cert + cert.T)).min())

    a, b = AB[q]
    t = 1.0 / n
    X = t * np.eye(n) + a * AD1 + b * AD2
    w = np.linalg.eigvalsh(0.5 * (X + X.T))
    val = float(X.sum())
    leak = float(np.abs(X[A.astype(bool)]).max())
    tr = float(np.trace(X))

    out[str(q)] = dict(q=q, n=n, d=d,
                       lambda_min_A=float(np.linalg.eigvalsh(A).min()),
                       dual_c=float(c), dual_cert_min_eig=cert_min,
                       lmax_J_minus_cA=lmax_JcA,
                       primal_tr=tr, primal_value=val,
                       primal_min_eig=float(w.min()), primal_edge_leak=leak,
                       translations_failing=perm_bad, omega_complement=q)
    print('q=%d n=%d d=%g  lam_min(A)=%.9f  dual c=%.6f: min eig(q^2 I - J + cA)=%.2e, '
          'lam_max(J-cA)=%.9f' % (q, n, d, np.linalg.eigvalsh(A).min(), c, cert_min, lmax_JcA))
    print('     primal: tr=%.12f value=%.9f min_eig=%.2e edge_leak=%.2e'
          % (tr, val, w.min(), leak))
    print('     vertex-transitive: %s   omega(complement) >= q = %d'
          % (perm_bad == 0, q))

with open('step3_certificate.json', 'w') as f:
    json.dump(out, f, indent=1)
print('OK')
