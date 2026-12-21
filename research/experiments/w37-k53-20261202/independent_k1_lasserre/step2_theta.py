"""Step 2: the EXACT Lovasz theta of the chart graph, using the full automorphism
group G x GL(2,q)  (G = Heisenberg group of order q^3).

Aut(H) contains  (t,u) -> (det(A) t, A u)  for A in GL(2,q)  (S is invariant since
it only constrains u != 0).  Its orbits on ordered pairs of vertices are the four
difference classes  {e}, D1 = {(t,0): t!=0}, S = edges, D2 = {(t,u): t!=0, u!=0},
so an Aut-invariant matrix has exactly the form

        X = t I + a A_{D1} + 0 * A_S + b A_{D2},     q^3 t = 1

and by convexity+invariance an optimal theta matrix may be taken of this form.
Then theta = q^3 (t + (q-1) a + (q-1)(q^2-1) b) = 1 + q^3((q-1)a + (q-1)(q^2-1)b).

The PSD condition X >= 0 is block-diagonalised by the Fourier transform of G:
    * q^2 characters  chi_{p,r}(t,u) = omega^{p u1 + r u2}   -> scalar constraints
    * q-1 irreps rho_m of dimension q (Schroedinger rep)      -> q x q PSD blocks
"""
import json
import numpy as np
from graph_lib import gmul, ginv, build_graph, classes, char, rho, rho_block


def fourier_data(q, verbose=False):
    e, D1, S, D2 = classes(q)
    Mhat = []
    for m in range(1, q):
        M = rho_block(q, m, D2)                       # sum_{g in D2} rho_m(g)
        Mhat.append((m, (M + M.conj().T) / 2, np.abs(M - M.conj().T).max()))
    D1_block = rho_block(q, 1, D1)                    # must be -(1) * I
    ch = {}
    for a0 in range(q):
        for b0 in range(q):
            v1 = sum(char(q, a0, b0, *g).real for g in D1)
            v2 = sum(char(q, a0, b0, *g).real for g in D2)
            ch[(a0, b0)] = (round(v1), round(v2))
    return Mhat, D1_block, ch


def theta_exact(q, ngrid=400001, bmax=None, verbose=False):
    """max over the 3-parameter family; the problem is concave in b for fixed
    structure, so grid + local refinement is safe (objective is piecewise linear
    concave in b)."""
    Mhat, D1_block, ch = fourier_data(q)
    n = q ** 3
    t = 1.0 / n
    # sanity: D1 block is -I
    assert np.abs(D1_block - (-np.eye(q))).max() < 1e-12, np.abs(D1_block + np.eye(q)).max()
    # character values must be the same for all nontrivial chars
    vals = {v for k, v in ch.items() if k != (0, 0)}
    assert vals == {(q - 1, -(q - 1))}, vals
    assert ch[(0, 0)] == (q - 1, (q - 1) * (q * q - 1))
    # eigenvalues needed: for b>0 we need lambda_min of each Mhat, for b<0 lambda_max
    lmin = np.array([np.linalg.eigvalsh(M).min() for _, M, _ in Mhat])
    lmax = np.array([np.linalg.eigvalsh(M).max() for _, M, _ in Mhat])
    Lm, LP = lmin.min(), lmax.max()
    if verbose:
        print('   lambda_min(Mhat_m) =', lmin, ' lambda_max =', lmax)

    def amax(b):
        return t + (b * Lm if b >= 0 else b * LP)

    def low1(b):      # nontrivial characters
        return b - t / (q - 1)

    def low2(b):      # trivial character
        return (-t - (q - 1) * (q * q - 1) * b) / (q - 1)

    def F(b):
        a = amax(b)
        if a < max(low1(b), low2(b)) - 1e-15:
            return -np.inf
        return n * (t + (q - 1) * a + (q - 1) * (q * q - 1) * b)

    if bmax is None:
        bmax = 4.0 * q
    bs = np.linspace(-bmax, bmax, ngrid)
    Fs = np.array([F(b) for b in bs])
    i = int(np.nanargmax(Fs))
    # local golden refinement
    lo, hi = bs[max(i - 2, 0)], bs[min(i + 2, ngrid - 1)]
    gr = (np.sqrt(5) - 1) / 2
    for _ in range(200):
        c = hi - gr * (hi - lo)
        d = lo + gr * (hi - lo)
        if F(c) > F(d):
            hi = d
        else:
            lo = c
    bstar = (lo + hi) / 2
    astar = amax(bstar)
    best = max(Fs[i], F(bstar))
    arg = bstar if F(bstar) >= Fs[i] else bs[i]
    return dict(q=q, n=n, theta=float(max(best, Fs[i])), a=float(amax(arg)), b=float(arg),
                lam_min=float(Lm), lam_max=float(LP), t=t,
                theta_by_formula=float(n * (t + (q - 1) * amax(arg) + (q - 1) * (q * q - 1) * arg)),
                ch_nontriv=(q - 1, -(q - 1)), ch_triv=ch[(0, 0)])


if __name__ == '__main__':
    res = {}
    for q in (3, 5, 7):
        r = theta_exact(q, verbose=True)
        res[q] = r
        print('q=%d  n=%d  theta = %.12f   (b*=%.6f, a*=%.6f, lam_min=%.6f, lam_max=%.6f)'
              % (q, r['n'], r['theta'], r['b'], r['a'], r['lam_min'], r['lam_max']))
    with open('step2_theta.json', 'w') as f:
        json.dump({str(k): v for k, v in res.items()}, f, indent=1)
