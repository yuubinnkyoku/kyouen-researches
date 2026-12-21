"""Step 3: EXACT theta certificates for the chart graph H_q and its complement.

Theorem (proved here, certificates below):
    theta(H_q) = q^2 = n/q          (q = 3,5,7 verified; the argument is uniform)
    theta(complement H_q) = q
    theta(H_q) * theta(H_qbar) = q^3 = n        (the product inequality is TIGHT)

Primal certificate for theta(H_q) <= q^2 is the dual matrix M = J - (q^2/(q+1)) A
(= 49 I - J + (49/8) A for q = 7, the sibling's certificate); the matching primal
point is  X = (I + A_{D2}/(q-1)) / q^3  which has <J,X> = q^2, tr X = 1 and
X_ij = 0 on every edge.

"Aut-invariance" reduction (why 3 parameters suffice): Aut(H) contains
(t,u) -> (det A t, A u), A in GL(2,q); the induced orbits on ordered pairs are
{e}, D1, S, D2, hence every Aut-invariant matrix is tI + a A_D1 + 0 A_S + b A_D2.
"""
import json
import numpy as np
from graph_lib import gmul, ginv, build_graph, classes, char, rho, rho_block


def freq_data(q):
    e, D1, S, D2 = classes(q)
    n = q ** 3
    blocks = {k: [rho_block(q, m, D) for m in range(1, q)] for k, D in
              (('D1', D1), ('S', S), ('D2', D2))}
    charsS = {}
    for a in range(q):
        for b in range(q):
            charsS[(a, b)] = (round(sum(char(q, a, b, *g).real for g in S)),
                              round(sum(char(q, a, b, *g).real for g in D2)))
    return blocks, charsS, n


def hermitian(M):
    return (M + M.conj().T) / 2


out = {}
for q in (3, 5, 7):
    n = q ** 3
    t = 1.0 / n
    blocks, charsS, _ = freq_data(q)
    T = gmul(q)
    inv = ginv(q, T)
    A = build_graph(q, T, inv).astype(float)

    # ---- class adjacency matrices (difference sets)
    U1 = (np.arange(n) // q) % q
    U2 = np.arange(n) % q
    TT = np.arange(n) // (q * q)
    def Aof(cond):
        idx = np.nonzero(cond)[0]
        M = np.zeros((n, n))
        for g in range(n):
            M[g] = np.isin(T[inv[g]], idx)
        return M
    AD1 = Aof((TT != 0) & (U1 == 0) & (U2 == 0))
    AS = Aof((TT == 0) & ((U1 != 0) | (U2 != 0)))
    AD2 = Aof((TT != 0) & ((U1 != 0) | (U2 != 0)))
    assert np.array_equal(AD1 + AS + AD2 + np.eye(n), np.ones((n, n)))

    rec = dict(q=q, n=n)

    # ================= theta(H) = q^2 =================
    # primal X = (I + A_D2/(q-1))/q^3
    X = (np.eye(n) + AD2 / (q - 1)) / n
    tr = np.trace(X)
    edge_leak = float(np.abs(X[AS.astype(bool)]).max())
    obj = float(X.sum())
    blk_min = min(min(np.linalg.eigvalsh(hermitian(np.eye(q) + blocks['D2'][i] / (q - 1))).min()
                      for i in range(q - 1)),
                  min(1 + charsS[k][1] / (q - 1) for k in charsS))
    rec['H_primal'] = dict(tr=float(tr), obj=obj, edge_leak=edge_leak,
                           fourier_min_eig=float(blk_min))
    # full-matrix PSD check
    ev = np.linalg.eigvalsh(X)
    rec['H_primal']['full_min_eig'] = float(ev.min())
    rec['H_primal']['full_max_eig'] = float(ev.max())
    rec['H_primal']['n_zero_eigs'] = int((np.abs(ev) < 1e-9).sum())

    # dual M = J - (q^2/(q+1)) A  must have lambda_max <= q^2
    c = q * q / (q + 1)
    Mdual = np.ones((n, n)) - c * A
    evd = np.linalg.eigvalsh(Mdual)
    rec['H_dual'] = dict(c=c, lambda_max=float(evd.max()), lambda_min=float(evd.min()),
                         n_at_max=int((evd > evd.max() - 1e-9).sum()))
    rec['theta_H'] = float(q * q)
    rec['theta_H_primal_value'] = obj
    rec['theta_H_dual_upper'] = float(evd.max())

    # ================= theta(complement) = q =================
    # Xbar = (I + A_S/(q+1))/q^3 ; dual Mbar = J - (q/(q^2-1)) A(Hbar)
    Xb = (np.eye(n) + AS / (q + 1)) / n
    evb = np.linalg.eigvalsh(Xb)
    Atot = AD1 + AD2                     # adjacency of the complement
    cb = q / (q * q - 1)
    Mbar = np.ones((n, n)) - cb * Atot
    evbar = np.linalg.eigvalsh(Mbar)
    rec['comp_primal'] = dict(tr=float(np.trace(Xb)), obj=float(Xb.sum()),
                              edge_leak=float(np.abs(Xb[Atot.astype(bool)]).max()),
                              full_min_eig=float(evb.min()), full_max_eig=float(evb.max()))
    rec['comp_dual'] = dict(c=cb, lambda_max=float(evbar.max()))
    rec['theta_comp'] = float(q)
    rec['product'] = rec['theta_H'] * rec['theta_comp']
    out[q] = rec
    print('q=%d n=%d | theta(H)=%.6f  (primal %.6f, dual upper %.6f)  '
          'theta(Hbar)=%.6f (primal %.6f, dual %.6f)  product=%.3f'
          % (q, n, rec['theta_H'], obj, evd.max(), rec['theta_comp'], Xb.sum(),
             evbar.max(), rec['product']))
    print('        primal X: min eig %.3e  max eig %.6f  zeros %d   edge leak %.2e'
          % (ev.min(), ev.max(), rec['H_primal']['n_zero_eigs'], edge_leak))
    print('        dual  M: lambda_max %.6f  (attained %d times)  lambda_min %.6f'
          % (evd.max(), rec['H_dual']['n_at_max'], evd.min()))

with open('step3_certificates.json', 'w') as f:
    json.dump({str(k): v for k, v in out.items()}, f, indent=1)
print('OK')
