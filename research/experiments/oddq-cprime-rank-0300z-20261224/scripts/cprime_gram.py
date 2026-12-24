"""
Gram matrix analysis for the C' reduction (this session).

Setup (see cprime_reduce.py): Efull is the h x h +-1 matrix,
  Efull[j][P] = tang_D0 of row j        if P == tau_j  (tangent diagonal)
              = dl(P,j) * w(P,j)         otherwise, w = 1 if sel=+1 else u_P.
E_S = (all h rows) x (columns S).  rank(E_S) = |S| for every S follows at once
from: columns of Efull linearly independent  <=>  G = Efull^T Efull positive
definite (det G = det(Efull)^2).

This script:
  GA1: builds G, checks G[j][j] = h and G[j][k] = h - 2*hamming(col_j, col_k).
  GA2: Cholesky (exact, fractions) -> positive definite?  Records pivots.
  GA3: det(Efull) via exact fraction elimination (should be nonzero, = sqrt(det G)).
  GA4: min/max eigenvalue (numpy if available) and condition number, for structure study.

Usage: python3 cprime_gram.py OUT.json DATA1.json DATA2.json ...
"""
import json
import sys
from fractions import Fraction


def build_Efull(D):
    q = D['q']; h = D['h']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    row_by_tau = {r['tau']: idx for idx, r in enumerate(rows)}
    u = {}
    for P in pairs:
        ridx = row_by_tau[P]
        D1, D2 = rows[ridx]['tang_D']
        u[P] = D1 * D2
    Efull = []
    for r in rows:
        j = r['j']; tau = r['tau']
        rowE = []
        for P in pairs:
            if P == tau:
                rowE.append(r['tang_D'][0])
            else:
                v = sec.get(f"{j}_{P}")
                sel, dl = (v[0], v[1]) if v else None
                w = 1 if sel == 1 else u[P]
                rowE.append(dl * w)
        Efull.append(rowE)
    return Efull, pairs, u


def cholesky_pd(G):
    # exact Cholesky(-like) with Fractions; returns (is_pd, pivots)
    n = len(G)
    A = [[Fraction(G[i][j]) for j in range(n)] for i in range(n)]
    piv = []
    for k in range(n):
        p = A[k][k]
        piv.append(p)
        if p <= 0:
            return False, [str(x) for x in piv]
        ip = Fraction(1) / p
        for i in range(k + 1, n):
            f = A[i][k] * ip
            if f != 0:
                for j in range(k, n):
                    A[i][j] -= f * A[k][j]
    return True, [str(x) for x in piv]


def det_exact(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        pv = A[c][c]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c] / pv
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    return det


def analyze(D):
    Efull, pairs, u = build_Efull(D)
    h = D['h']
    # columns of Efull
    cols = [[Efull[j][p] for j in range(h)] for p in range(h)]
    G = [[sum(cols[a][j] * cols[b][j] for j in range(h)) for b in range(h)]
         for a in range(h)]
    # GA1: structure
    ga1 = all(G[a][a] == h for a in range(h))
    for a in range(h):
        for b in range(h):
            if a != b:
                hd = sum(1 for j in range(h) if cols[a][j] != cols[b][j])
                if G[a][b] != h - 2 * hd:
                    ga1 = False
    # GA2: positive definite
    pd, piv = cholesky_pd(G)
    # GA3: det
    detE = det_exact(Efull)
    out = {'q': D['q'], 'h': h, 'GA1_structure': ga1, 'GA2_pd': pd,
           'GA2_pivots': piv, 'GA3_detEfull': str(detE),
           'GA3_detE_nonzero': detE != 0}
    # GA4: eigenvalues (numpy optional)
    try:
        import numpy as np
        w = np.linalg.eigvalsh(np.array(G, dtype=float))
        out['GA4_eig_min'] = float(w[0])
        out['GA4_eig_max'] = float(w[-1])
        out['GA4_cond'] = float(w[-1] / w[0]) if w[0] > 0 else None
    except Exception:
        pass
    return out, G, cols


def main():
    args = sys.argv[1:]
    outp = 'outputs/gram.json'
    if args and args[0].endswith('.json'):
        outp = args[0]; args = args[1:]
    paths = args or ['outputs/cprime_small.json', 'outputs/cprime_big.json']
    res = []
    Gdump = {}
    for path in paths:
        with open(path) as f:
            data = json.load(f)
        for D in data:
            out, G, cols = analyze(D)
            res.append(out)
            if D['q'] <= 13:
                Gdump[str(D['q'])] = G
            print(f"q={D['q']}: GA1={out['GA1_structure']} PD={out['GA2_pd']} "
                  f"detE!=0={out['GA3_detE_nonzero']} "
                  f"eig=[{out.get('GA4_eig_min'):.3f},{out.get('GA4_eig_max'):.3f}]"
                  if out.get('GA4_eig_min') is not None else
                  f"q={D['q']}: GA1={out['GA1_structure']} PD={out['GA2_pd']} "
                  f"detE!=0={out['GA3_detE_nonzero']}")
    with open(outp, 'w') as f:
        json.dump({'results': res, 'G_small': Gdump}, f, indent=1)
    print("DONE", outp)


if __name__ == '__main__':
    main()
