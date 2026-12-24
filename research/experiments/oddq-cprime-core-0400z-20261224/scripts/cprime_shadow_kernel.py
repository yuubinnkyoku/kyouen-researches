"""
E6: shadow-kernel identity.  Theorem SR (this session, universal proof in the
kit notes): for even |S|, the mod-4 shadow system of Theorem M4-L (K3114) is
solvable  <=>  1_S lies in the right kernel of the augmented difference
matrix B(E) = [ones; rows (a_j + a_1)] of the E-matrix (a_j = indicator row
of E = -1).

Reduction (universal): eliminate the same-side (lock) equations
u_{i2_P} = u_{i_P} XOR [u_P = -1] (u_P := Delta_a Delta_b, model data), then
every SS row and every tangent main row reduces to the SAME equation

    sum_{P in S} u~_P  =  m XOR (a_j . 1_S)

so the system is solvable iff a_j . 1_S is constant over rows j, i.e.
(a_j + a_1) . 1_S = 0 for all j and 1_S . 1 = 0 (|S| even), i.e. 1_S in
ker B(E).

Also proves the SNF lemma: v2(det M) >= h-1 + dim ker B(M)) for any h x h
+-1 matrix M (Smith normal form of M' = [m_1; (m_i - m_1)/2], M' mod 2 = B).

This script verifies numerically, per q (from cprime_data JSON):
  K1: build the M4-L shadow system directly from the model data for every
      even S (all 2^h subsets) and check solvable <=> 1_S in ker B.
  K2: dim ker B and the supports of its nonzero vectors.
  K3: v2(det E) = h-1 + dim ker B (det from cprime_gram outputs or recomputed).

Usage: python3 cprime_shadow_kernel.py OUT.json DATA1.json DATA2.json ...
"""
import sys
import json
from fractions import Fraction


def build_Efull(D):
    q = D['q']; h = D['h']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']; sec = D['sec']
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


def gf2_solve(A, b):
    """Solve A x = b over GF(2); return (solvable, rank, cert) where cert is a
    left-kernel vector certifying inconsistency (cert . A = 0, cert . b = 1),
    or None."""
    n = len(A); m = len(A[0]) if n else 0
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    piv = []
    r = 0
    for c in range(m):
        p = None
        for i in range(r, n):
            if M[i][c]:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c]:
                M[i] = [x ^ y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    # inconsistent rows
    for i in range(r, n):
        if M[i][m] == 1:
            # build cert: combination of original rows
            # redo tracking: simpler to recompute with bookkeeping
            return False, r, None
    return True, r, None


def gf2_solve_cert(A, b):
    """Full solve with left-kernel certificate of inconsistency."""
    n = len(A); m = len(A[0]) if n else 0
    # augmented with identity for certificate tracking
    M = [A[i][:] + [b[i]] + [1 if k == i else 0 for k in range(n)] for i in range(n)]
    r = 0
    where = []
    for c in range(m):
        p = None
        for i in range(r, n):
            if M[i][c]:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c]:
                M[i] = [x ^ y for x, y in zip(M[i], M[r])]
        where.append(c)
        r += 1
    for i in range(r, n):
        if M[i][m] == 1:
            cert = M[i][m + 1:]
            return False, r, cert
    return True, r, None


def gf2_kernel(B, h):
    M = [row[:] for row in B]
    piv_cols = []
    r = 0
    for c in range(h):
        p = None
        for i in range(r, h):
            if M[i][c]:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(h):
            if i != r and M[i][c]:
                M[i] = [x ^ y for x, y in zip(M[i], M[r])]
        piv_cols.append(c)
        r += 1
    free = [c for c in range(h) if c not in piv_cols]
    ker = []
    for fc in free:
        v = [0] * h
        v[fc] = 1
        for ri, pc in enumerate(piv_cols):
            s = 0
            for c in free:
                if M[ri][c] and v[c]:
                    s ^= 1
            v[pc] = s
        ker.append(v)
    return ker


def shadow_system(D, S):
    """Build the M4-L shadow GF(2) system for subset S of pair ids.
    Returns (A, b) with 2|S| unknowns u_i indexed by sorted classes of S."""
    q = D['q']; h = D['h']
    pairs = {p['P']: (p['P'], p['i2']) for p in D['pairs']}
    rows = D['rows']; sec = D['sec']
    S = list(S)
    m = len(S) // 2
    cls = sorted({c for P in S for c in pairs[P]})
    cidx = {c: i for i, c in enumerate(cls)}
    nvar = len(cls)
    A = []; b = []
    for r in rows:
        j = r['j']; tau = r['tau']
        if tau not in S:
            # SS row: sum_{P in S} u_{c_P(j)} = m XOR #{delta = -1}
            row = [0] * nvar
            cnt = 0
            for P in S:
                sel, dl = sec[f"{j}_{P}"]
                c = pairs[P][0] if sel == 1 else pairs[P][1]
                row[cidx[c]] ^= 1
                if dl == -1:
                    cnt += 1
            A.append(row)
            b.append(m ^ (cnt % 2))
        else:
            # tangent row: P_t = tau, classes a = tau, b2 = i2
            P_t = tau
            a_cls, b_cls = pairs[P_t]
            Da, Db = r['tang_D']
            # same-side: u_a + u_b = [Da=-1] XOR [Db=-1]
            row = [0] * nvar
            row[cidx[a_cls]] ^= 1
            row[cidx[b_cls]] ^= 1
            A.append(row)
            b.append((1 if Da == -1 else 0) ^ (1 if Db == -1 else 0))
            # main: u_a + sum_{P != P_t} u_{c_P(j)} = m XOR [Da=-1] XOR #{delta=-1}
            row = [0] * nvar
            row[cidx[a_cls]] ^= 1
            cnt = 0
            for P in S:
                if P == P_t:
                    continue
                sel, dl = sec[f"{j}_{P}"]
                c = pairs[P][0] if sel == 1 else pairs[P][1]
                row[cidx[c]] ^= 1
                if dl == -1:
                    cnt += 1
            A.append(row)
            b.append(m ^ (1 if Da == -1 else 0) ^ (cnt % 2))
    return A, b


def det_exact(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    d = Fraction(1)
    for k in range(n):
        piv = None
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            d = -d
        d *= A[k][k]
        inv = A[k][k] ** -1
        for i in range(k + 1, n):
            if A[i][k] != 0:
                f = A[i][k] * inv
                for j in range(k, n):
                    A[i][j] -= f * A[k][j]
    return d


def analyze(D):
    q = D['q']; h = D['h']
    E, pairs, u = build_Efull(D)
    # B and kernel
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)] for i in range(1, h)]
    ker = gf2_kernel(B, h)
    ker_supports = sorted(tuple(sorted(pairs[i] for i in range(h) if v[i])) for v in ker if any(v))
    # K1: exhaustive even-S check
    import itertools
    pair_list = pairs
    nviol = 0
    n_solvable = 0
    solvable_sets = []
    for r in range(2, h + 1, 2):
        for S in itertools.combinations(pair_list, r):
            A, b = shadow_system(D, S)
            ok, rank, cert = gf2_solve_cert(A, b)
            # 1_S in ker B?
            v = [1 if P in S else 0 for P in pair_list]
            inker = all(sum(B[i][c] * v[c] for c in range(h)) % 2 == 0 for i in range(h))
            if ok != inker:
                nviol += 1
                if nviol <= 3:
                    print(f"  VIOLATION q={q} S={S}: shadow_solvable={ok} inker={inker}")
            if ok:
                n_solvable += 1
                solvable_sets.append(tuple(sorted(S)))
    # K3: v2(det E)
    dE = det_exact(E)
    v2 = 0
    dd = dE.numerator
    while dd % 2 == 0:
        dd //= 2
        v2 += 1
    res = {
        'q': q, 'h': h,
        'dim_ker_B': len(ker),
        'ker_supports': [list(s) for s in ker_supports],
        'K1_violations': nviol,
        'K1_n_solvable': n_solvable,
        'K1_solvable_sets': [list(s) for s in solvable_sets],
        'v2_detE': v2,
        'v2_pred_h_minus_1_plus_def': (h - 1) + len(ker),
        'v2_equality': v2 == (h - 1) + len(ker),
        'detE': str(dE.numerator),
    }
    return res


def main():
    args = sys.argv[1:]
    outp = 'outputs/shadow_kernel.json'
    if args and args[0].endswith('.json') and not args[0].startswith('kit'):
        # first json arg = output if it does not exist, else treat all as inputs
        pass
    # simpler: OUT is first arg, rest are inputs
    outp = args[0]
    inputs = args[1:]
    res = []
    for fn in inputs:
        for D in json.load(open(fn)):
            r = analyze(D)
            res.append(r)
            print(f"q={r['q']}: dim ker B={r['dim_ker_B']}, K1 violations={r['K1_violations']}, "
                  f"solvable={r['K1_n_solvable']}, v2(detE)={r['v2_detE']} "
                  f"(= h-1+def: {r['v2_equality']})", flush=True)
    with open(outp, 'w') as f:
        json.dump(res, f, indent=1)
    print("DONE", outp)


if __name__ == '__main__':
    main()
