"""
Odd-full case of C': |S| = h odd (q = 1 mod 4, S = all pairs).

Derivation (this session): for S = full with |S| = h odd, every row j has
tau_j in S, so row j has ONE tangent term pair + (h-1) secant terms.
Row sum s_j = D1_j z1 + D2_j z2 + sum_{P != tau_j} 2 dl(P,j) z_sel(P,j).
mod 4: secant count h-1 is even => secant sum = 0 mod 4; s_j = 0 forces the
tangent sum = 0, i.e. the NEGATIVE lock  z1 z2 = -u_P  (u_P = D1 D2).
Under the lock, z2 = -u_P z1 and the tangent sum vanishes EXACTLY:
  D1 z1 + D2 z2 = D1 z1 - D2 u_P z1 = D1 z1 (1 - D2^2) = 0.
So s_j = 0  <=>  (lock_{tau_j}) AND (F-row_j = 0), where
  F[j][tau_j] = 0,   F[j][P] = dl(P,j) * c(P,j)  (P != tau_j),
  c(P,j) = 1 if sel(P,j) = +1 else -u_P.
Hence: the odd-full system is solvable  <=>  exists z in {+-1}^h with F z = 0
(z_P := z_{i_P} free sign per pair).  det(F) != 0 => killed.

Checks:
  OF1: per-row exact equivalence s_j = 0 <=> lock & Frow_j = 0,
       by enumerating all 2^{2h} sign assignments per row (h <= 6).
  OF2: det(F) exact (fractions), q = 3 mod 4 up to 31.
  OF3: full-system brute force: no +-1 solution of the original odd-full
       system (h <= 6), and no z in {+-1}^h with F z = 0 (h <= 10).

Usage: python3 cprime_full.py OUT.json DATA1.json [DATA2.json ...]
"""
import json
import sys
from fractions import Fraction
from itertools import product


def build_F(D):
    q = D['q']; h = D['h']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    row_by_tau = {r['tau']: idx for idx, r in enumerate(rows)}
    u = {}
    for P in pairs:
        D1, D2 = rows[row_by_tau[P]]['tang_D']
        u[P] = D1 * D2
    # row order = rows list; column order = pairs list
    F = []
    for r in rows:
        j = r['j']; tau = r['tau']
        rowF = []
        for P in pairs:
            if P == tau:
                rowF.append(0)
            else:
                sel, dl = sec[f"{j}_{P}"]
                c = 1 if sel == 1 else -u[P]
                rowF.append(dl * c)
        F.append(rowF)
    return F, pairs, u, rows, sec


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


def analyze(D, do_of1=True, do_of3=True):
    q = D['q']; h = D['h']
    if h % 2 == 0:
        return None  # odd-full case only for h odd (q = 3 mod 4)
    F, pairs, u, rows, sec = build_F(D)
    out = {'q': q, 'h': h}
    # OF2: det(F)
    detF = det_exact(F)
    out['OF2_detF'] = str(detF)
    out['OF2_nonzero'] = detF != 0
    # OF1: per-row equivalence, two parts:
    #  (a) necessity: s_j = 0  =>  lock_{tau_j}   (mod-4 argument)
    #  (b) under ALL locks: s_j = 0  <=>  Frow_j . z = 0
    if do_of1 and h <= 9:
        of1a_ok = True; of1b_ok = True
        pair_idx = {P: k for k, P in enumerate(pairs)}
        for rj, r in enumerate(rows):
            j = r['j']; tau = r['tau']
            D1, D2 = r['tang_D']
            # (a) over all 2^{2h} assignments (h <= 8 for cost)
            for zz in range(1 << (2 * h)) if h <= 8 else []:
                z1 = [1 if zz >> (2 * k) & 1 else -1 for k in range(h)]
                z2 = [1 if zz >> (2 * k + 1) & 1 else -1 for k in range(h)]
                s = D1 * z1[pair_idx[tau]] + D2 * z2[pair_idx[tau]]
                for P in pairs:
                    if P == tau:
                        continue
                    sel, dl = sec[f"{j}_{P}"]
                    s += 2 * dl * (z1[pair_idx[P]] if sel == 1 else z2[pair_idx[P]])
                lock = z1[pair_idx[tau]] * z2[pair_idx[tau]] == -u[tau]
                if s == 0 and not lock:
                    of1a_ok = False
            # (b) over lock-satisfying assignments (z2 = -u z1)
            for zz in range(1 << h):
                z1 = [1 if zz >> k & 1 else -1 for k in range(h)]
                z2 = [-u[P] * z1[k] for k, P in enumerate(pairs)]
                s = D1 * z1[pair_idx[tau]] + D2 * z2[pair_idx[tau]]
                for P in pairs:
                    if P == tau:
                        continue
                    sel, dl = sec[f"{j}_{P}"]
                    s += 2 * dl * (z1[pair_idx[P]] if sel == 1 else z2[pair_idx[P]])
                frow = sum(F[rj][k] * z1[k] for k in range(h))
                if (s == 0) != (frow == 0):
                    of1b_ok = False
        out['OF1a_lock_necessity'] = of1a_ok
        out['OF1b_lock_equiv'] = of1b_ok
    # OF3: brute force
    if do_of3 and h <= 9:
        sol_orig = 0
        for zz in range(1 << (2 * h)):
            z1 = [1 if zz >> (2 * k) & 1 else -1 for k in range(h)]
            z2 = [1 if zz >> (2 * k + 1) & 1 else -1 for k in range(h)]
            ok = True
            for r in rows:
                j = r['j']; tau = r['tau']
                D1, D2 = r['tang_D']
                s = D1 * z1[pairs.index(tau)] + D2 * z2[pairs.index(tau)]
                for P in pairs:
                    if P == tau:
                        continue
                    sel, dl = sec[f"{j}_{P}"]
                    s += 2 * dl * (z1[pairs.index(P)] if sel == 1 else z2[pairs.index(P)])
                if s != 0:
                    ok = False
                    break
            if ok:
                sol_orig += 1
        out['OF3_orig_solutions'] = sol_orig
    if do_of3 and h <= 16:
        sol_F = 0
        for zz in range(1 << h):
            z = [1 if zz >> k & 1 else -1 for k in range(h)]
            ok = True
            for rj in range(h):
                if sum(F[rj][k] * z[k] for k in range(h)) != 0:
                    ok = False
                    break
            if ok:
                sol_F += 1
        out['OF3_F_solutions'] = sol_F
    return out


def main():
    args = sys.argv[1:]
    outp = 'outputs/full_odd.json'
    if args and args[0].endswith('.json'):
        outp = args[0]; args = args[1:]
    paths = args or ['outputs/cprime_small.json', 'outputs/cprime_big.json']
    res = []
    for path in paths:
        with open(path) as f:
            data = json.load(f)
        for D in data:
            r = analyze(D)
            if r is None:
                continue
            res.append(r)
            print(f"q={r['q']}: detF!=0={r['OF2_nonzero']} detF={r['OF2_detF'][:30]} "
                  f"OF1a={r.get('OF1a_lock_necessity')} OF1b={r.get('OF1b_lock_equiv')} "
                  f"orig_sol={r.get('OF3_orig_solutions')} "
                  f"F_sol={r.get('OF3_F_solutions')}", flush=True)
    with open(outp, 'w') as f:
        json.dump(res, f, indent=1)
    print("DONE", outp)


if __name__ == '__main__':
    main()
