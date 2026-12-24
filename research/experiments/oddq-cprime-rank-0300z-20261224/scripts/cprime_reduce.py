"""
Reduced linear system for C' (even |S|).

Derivation (this session): for even |S|, every row j with tau_j in S forces,
by a mod-4 parity argument (each secant term is +-2 = 2 mod 4, |S|-1 of them),
the tangent pair product  z_{i_P} z_{i2_P} = u_P  with
    u_P = Delta_{j_P}(i_P) Delta_{j_P}(i2_P)   (tangent half-bit product),
and the whole system becomes EXACTLY equivalent to the +-1 linear system
    E_S z = 0,   z in {+-1}^{|S|},
    E_S[j][P] = delta_{P,j} * w_{P,j}  (P != tau_j),   E_S[j][tau_j] = Delta_j(i_tau),
    w_{P,j} = 1 if sel(P,j) = +1 else u_P.

This script:
  R1: verifies the equivalence (reduced system killed <=> original killed)
      by direct enumeration for small q.
  R2: computes rank(E_S) over Q for all even S — is it always |S| (trivial kernel)?
  R3: if rank deficient somewhere, records the witnesses.
"""
import json
import sys
from itertools import combinations
from fractions import Fraction


def rank_rational(mat):
    # mat: list of rows of ints; returns rank over Q
    m = [[Fraction(x) for x in row] for row in mat]
    if not m:
        return 0
    nr = len(m); nc = len(m[0])
    r = 0
    for c in range(nc):
        piv = None
        for i in range(r, nr):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(nr):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
        if r == nr:
            break
    return r


def kernel_pm1(mat, k):
    # enumerate +-1 vectors z with mat z = 0 (k = ncols); returns count found (capped)
    cnt = 0
    for zz in range(1 << k):
        z = [1 if zz >> i & 1 else -1 for i in range(k)]
        ok = True
        for row in mat:
            s = sum(a * b for a, b in zip(row, z))
            if s != 0:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def analyze(D, verbose=True):
    q = D['q']; h = D['h']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    tau_of_row = [r['tau'] for r in rows]
    row_by_tau = {r['tau']: idx for idx, r in enumerate(rows)}

    def get_sec(j, P):
        v = sec.get(f"{j}_{P}")
        return (v[0], v[1]) if v else None

    # u_P: tangent half-bit product per pair (from the tangent-owner row)
    u = {}
    for P in pairs:
        ridx = row_by_tau[P]
        D1, D2 = rows[ridx]['tang_D']
        u[P] = D1 * D2

    # full E matrix (h x h): E[j][P] for all pairs P (columns), all rows j
    Efull = []
    for r in rows:
        j = r['j']; tau = r['tau']
        rowE = []
        for P in pairs:
            if P == tau:
                rowE.append(r['tang_D'][0])
            else:
                sel, dl = get_sec(j, P)
                w = 1 if sel == 1 else u[P]
                rowE.append(dl * w)
        Efull.append(rowE)

    out = {'q': q, 'h': h}
    # R2: rank of E_S for all even S
    rank_def = []
    all_full = True
    n_even = 0
    for k in range(2, h + 1, 2):
        for S in combinations(range(h), k):
            # columns = pairs in S (by index), rows = ALL h rows
            mat = [[Efull[j][p] for p in S] for j in range(h)]
            rk = rank_rational(mat)
            n_even += 1
            if rk < k:
                all_full = False
                rank_def.append((list(S), rk))
    out['R2_even_sets'] = n_even
    out['R2_all_full_rank'] = all_full
    out['R2_deficient'] = rank_def[:10]
    # also odd S for completeness
    odd_def = []
    for k in range(1, h + 1, 2):
        for S in combinations(range(h), k):
            mat = [[Efull[j][p] for p in S] for j in range(h)]
            rk = rank_rational(mat)
            if rk < k:
                odd_def.append((list(S), rk))
    out['R2_odd_deficient'] = odd_def[:10]
    out['R2_odd_all_full'] = len(odd_def) == 0
    # R1: equivalence check for small systems (2k <= 12)
    eq_ok = True
    eq_bad = []
    for k in range(2, min(h, 6) + 1, 2):
        for S in combinations(range(h), k):
            if k > 6:
                break
            mat = [[Efull[j][p] for p in S] for j in range(h)]
            red_killed = kernel_pm1(mat, k) == 0
            # original system enumeration
            Sset = {pairs[p] for p in S}
            orig_killed = True
            for zz in range(1 << (2 * k)):
                z = {}
                for i, p in enumerate(S):
                    z[pairs[p]] = (1 if zz >> (2 * i) & 1 else -1,
                                   1 if zz >> (2 * i + 1) & 1 else -1)
                allzero = True
                for r in rows:
                    s = 0
                    for p in S:
                        P = pairs[p]
                        if P == r['tau']:
                            D1, D2 = r['tang_D']
                            s += D1 * z[P][0] + D2 * z[P][1]
                        else:
                            sel, dl = get_sec(r['j'], P)
                            s += 2 * dl * z[P][0 if sel == 1 else 1]
                    if s != 0:
                        allzero = False
                        break
                if allzero:
                    orig_killed = False
                    break
            if red_killed != orig_killed:
                eq_ok = False
                eq_bad.append((list(S), red_killed, orig_killed))
    out['R1_equivalence_ok'] = eq_ok
    out['R1_bad'] = eq_bad[:5]
    if verbose:
        print(f"q={q}: R2 even sets={n_even} all_full_rank={all_full} "
              f"def={rank_def[:3]} | odd_all_full={out['R2_odd_all_full']} "
              f"| R1 equiv={eq_ok}")
    return out


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'outputs/cprime_data.json'
    with open(path) as f:
        data = json.load(f)
    res = []
    for D in data:
        if D['q'] > 19:
            continue
        res.append(analyze(D))
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
