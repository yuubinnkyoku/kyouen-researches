"""Independent verification of the published q=89 results (K3206) from
the published extraction data JSON alone.

This session (1915z fastlane) did NOT re-extract q=89.  The q=89 numbers
(dim ker B = 6, det C = 2^8*5^3*71^2*16111^2, SNF nonunit
[2,2,2,2,22877620,114388100], e2 = [1,1,1,1,2,2], 15 atoms of size 3,
CR3-K / E3K-atom-formula / GF(2)-P2 falsifications) all rest on the single
1730z fast5 extraction.  This script re-derives every one of those claims
from the published cprime_data_q89.json with FRESH implementations
(no import of the extraction/analysis stack):

  - E reconstruction from the data spec (rows/pairs/sec/tang_D)
  - GF(2) kernel dimension via fresh bitmask Gaussian elimination
  - membership + rank check of the published ker_supports_P basis
  - core C (Lemma CR normalization) + exact determinant via Fraction
    Gaussian elimination (the published det used Bareiss)
  - integer Smith normal form via the classic repeated-gcd algorithm
    (the published SNF used local Smith elimination over Z/p^E)
  - column-class atoms, sector purity, s action, SZ4, GF(2) P1/P2/P3,
    TAU TS0/TS2/TS4, ATOM-ORBIT mod-6 blocks, DIVISOR-ORBIT sweep

The fresh SNF / kernel / det implementations are first validated against
PUBLISHED values at q = 11, 13, 17, 19, 59, 67, 71, 73, 79, 83
(dim ker B, det C, SNF nonunit lists), then applied to q = 89.

Usage:  python3 scripts/verify_q89_independent.py
Inputs (see MANIFEST-dependencies.txt):
  outputs/cprime_small.json                      (q=3..19, published)
  outputs/cprime_data_q59/67/71/83.json          (published extractions)
  outputs/cprime_data_q73.json                   (published 1850z stack4)
  outputs/cprime_data_q79.json                   (published 1850z stack4)
  outputs/cprime_data_q89.json                   (published 1730z fast5)
  outputs/cprime_core_q89.json                   (published expected values)
  outputs/q89_post.json                          (published expected values)
  outputs/atoms_all.json                         (published expected atoms)
Writes outputs/verify_q89.json.
"""
import json
from fractions import Fraction
from itertools import combinations

# ---------------------------------------------------------------- fresh core


def rebuild_E(D):
    """E[j][P] = tang_D[0] if P == tau_j else dl * (1 if sel == 1 else u[P]),
    u[P] = D1*D2 of the row whose tau == P.  (Spec of the extraction data.)"""
    h = D['h']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    row_of_tau = {r['tau']: r for r in rows}
    u = {P: row_of_tau[P]['tang_D'][0] * row_of_tau[P]['tang_D'][1]
         for P in pairs}
    E = []
    for r in rows:
        j, tau = r['j'], r['tau']
        d1 = r['tang_D'][0]
        row = []
        for P in pairs:
            if P == tau:
                row.append(d1)
            else:
                sel, dl = sec[f'{j}_{P}']
                row.append(dl * (1 if sel == 1 else u[P]))
        E.append(row)
    assert all(x in (1, -1) for row in E for x in row), 'non-pm1 entry'
    assert len(E) == h and all(len(r) == h for r in E)
    return E, pairs


def gf2_kernel(B):
    """Fresh GF(2) right-kernel via bitmask row reduction.

    B: list of rows (lists of 0/1).  Returns (dim, basis) where basis is
    a list of bitmasks over column positions."""
    h = len(B[0])
    rows = []
    for r in B:
        m = 0
        for i, x in enumerate(r):
            if x:
                m |= 1 << i
        rows.append(m)
    pivots = []
    r0 = 0
    for c in range(h):
        mask = 1 << c
        p = None
        for i in range(r0, len(rows)):
            if rows[i] & mask:
                p = i
                break
        if p is None:
            continue
        rows[r0], rows[p] = rows[p], rows[r0]
        for i in range(len(rows)):
            if i != r0 and (rows[i] & mask):
                rows[i] ^= rows[r0]
        pivots.append(c)
        r0 += 1
        if r0 == len(rows):
            break
    free = [c for c in range(h) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for ridx, c in enumerate(pivots):
            if (rows[ridx] >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return len(free), basis


def gf2_rank(vecs):
    """Rank of a list of bitmasks (fresh, highest-set-bit elimination)."""
    pivot = {}
    rank = 0
    for v in vecs:
        w = v
        while w:
            hb = w.bit_length() - 1
            if hb in pivot:
                w ^= pivot[hb]
            else:
                pivot[hb] = w
                rank += 1
                break
    return rank


def core_C(E):
    """Lemma CR core: normalize E so row 0 and column 0 are +1, then
    C[i][j] = (1 - Enorm[i+1][j+1]) / 2, size (h-1)x(h-1)."""
    h = len(E)
    F = [[E[i][j] * E[i][0] * E[0][j] * E[0][0] for j in range(h)]
         for i in range(h)]
    assert all(F[0][j] == 1 for j in range(h))
    assert all(F[i][0] == 1 for i in range(h))
    return [[(1 - F[i + 1][j + 1]) // 2 for j in range(h - 1)]
            for i in range(h - 1)]


def build_Mp(E):
    """M' = [E[0]; (E[i] - E[0]) / 2]."""
    h = len(E)
    return [E[0][:]] + [[(E[i][c] - E[0][c]) // 2 for c in range(h)]
                        for i in range(1, h)]


def det_fraction(M):
    """Exact determinant via Fraction Gaussian elimination (independent
    of the published Bareiss implementation)."""
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        p = None
        for i in range(c, n):
            if A[i][c] != 0:
                p = i
                break
        if p is None:
            return 0
        if p != c:
            A[c], A[p] = A[p], A[c]
            det = -det
        det *= A[c][c]
        for i in range(c + 1, n):
            if A[i][c]:
                f = A[i][c] / A[c][c]
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    assert det.denominator == 1
    return int(det)


def snf_diag(M, max_iter=200000):
    """Classic integer Smith normal form via repeated gcd pivoting
    (independent of the published local-elimination-over-Z/p^E method).

    Returns the diagonal invariants d_0 | d_1 | ... (padded with zeros to
    min(n, m))."""
    A = [row[:] for row in M]
    n, m = len(A), len(A[0])
    it = 0
    for k in range(min(n, m)):
        while True:
            it += 1
            if it > max_iter:
                raise RuntimeError('snf: iteration cap')
            piv = None
            for i in range(k, n):
                for j in range(k, m):
                    if A[i][j] != 0 and (piv is None
                                         or abs(A[i][j])
                                         < abs(A[piv[0]][piv[1]])):
                        piv = (i, j)
            if piv is None:
                break
            i0, j0 = piv
            if i0 != k:
                A[k], A[i0] = A[i0], A[k]
            if j0 != k:
                for r in range(n):
                    A[r][k], A[r][j0] = A[r][j0], A[r][k]
            # gcd-eliminate column k below the pivot
            for i in range(k + 1, n):
                guard = 0
                while A[i][k]:
                    q = A[i][k] // A[k][k]
                    if q:
                        A[i] = [a - q * b for a, b in zip(A[i], A[k])]
                    if A[i][k] == 0:
                        break
                    A[k], A[i] = A[i], A[k]
                    guard += 1
                    if guard > 200:
                        raise RuntimeError('snf: gcd loop')
            # eliminate row k to the right
            for j in range(k + 1, m):
                guard = 0
                while A[k][j]:
                    q = A[k][j] // A[k][k]
                    if q:
                        for r in range(n):
                            A[r][j] -= q * A[r][k]
                    if A[k][j] == 0:
                        break
                    for r in range(n):
                        A[r][k], A[r][j] = A[r][j], A[r][k]
                    guard += 1
                    if guard > 200:
                        raise RuntimeError('snf: gcd loop')
            p = A[k][k]
            if p == 0:
                break
            if all(A[i][j] % p == 0
                   for i in range(k + 1, n) for j in range(k + 1, m)):
                break
            # pivot does not divide some submatrix entry: fold that
            # entry's row into row k and restart the gcd loop
            folded = False
            for i in range(k + 1, n):
                for j in range(k + 1, m):
                    if A[i][j] % p:
                        A[k] = [a + b for a, b in zip(A[k], A[i])]
                        folded = True
                        break
                if folded:
                    break
            assert folded
        if A[k][k] < 0:
            A[k] = [-x for x in A[k]]
    return [A[i][i] for i in range(min(n, m))]


def nonunit(diag):
    return [d for d in diag if d not in (0, 1)]


def v2(x):
    v = 0
    x = abs(x)
    while x and x % 2 == 0:
        x //= 2
        v += 1
    return v


# ------------------------------------------------------- structural probes


def B_of_E(E):
    """B = M' mod 2 (all-ones row + [E[i] != E[0]] rows)."""
    h = len(E)
    return [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                        for i in range(1, h)]


def typ_of(d):
    def typ(P):
        return 'S' if P % 3 == (d - P) % 3 else 'M'
    return typ


def s_map(P, h, d, ncls):
    i1 = (P + h) % ncls
    i2 = (d - P - h) % ncls
    return min(i1, i2)


def cycle_type(perm):
    """perm[i] = image of i.  Sorted list of cycle lengths."""
    n = len(perm)
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        ln = 0
        j = i
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            ln += 1
        out.append(ln)
    return sorted(out)


def divisor_sweep(D, pairs, tP):
    """Fresh DIVISOR-ORBIT check: for each M in 1..ncls-1, group pairs by
    the unordered residue pair (P mod M, (d-P) mod M); M passes iff every
    block has tP-sum == 0 mod q."""
    q, d, ncls = D['q'], D['d'], D['ncls']
    pass_set = []
    for M in range(1, ncls):
        blocks = {}
        for P in pairs:
            a, b = P % M, (d - P) % M
            key = (min(a, b), max(a, b))
            blocks.setdefault(key, []).append(P)
        if all(sum(tP[P] for P in blk) % q == 0
               for blk in blocks.values()):
            pass_set.append(M)
    expected = [M for M in range(1, ncls) if ncls % M == 0]
    return {'pass_set': pass_set, 'expected_set': expected,
            'converse_ok': pass_set == expected}


# ------------------------------------------------------------------- main

def load(q):
    if q in (3, 5, 7, 11, 13, 17, 19):
        for e in json.load(open('outputs/cprime_small.json')):
            if e['q'] == q:
                return e
        raise KeyError(q)
    if q in (73, 79):
        # the PUBLISHED 1850z stack4 extractions (not this session's
        # fast5 re-extractions) so the implementation validation is
        # independent of this session's own runs
        return json.load(open(f'outputs/pub1850_cprime_data_q{q}.json'))
    return json.load(open(f'outputs/cprime_data_q{q}.json'))


def analyze_q(D, want_atoms=False):
    """Fresh full analysis of one extraction data JSON."""
    q, h, d, ncls = D['q'], D['h'], D['d'], D['ncls']
    pairs = [p['P'] for p in D['pairs']]
    tP = {p['P']: p['tP'] for p in D['pairs']}
    E, _ = rebuild_E(D)
    B = B_of_E(E)
    dim, basis = gf2_kernel(B)
    C = core_C(E)
    detC = det_fraction(C)
    Mp = build_Mp(E)
    detMp = det_fraction(Mp)
    snfC = nonunit(snf_diag(C))
    snfMp = nonunit(snf_diag(Mp))
    res = {
        'q': q, 'h': h, 'd': d, 'ncls': ncls,
        'dim_ker_B': dim,
        'detC': detC,
        'detMp': detMp,
        'detMp_eq_pm_detC': abs(detMp) == abs(detC),
        'snf_C_nonunit': snfC,
        'snf_Mp_nonunit': snfMp,
        'snf_Mp_e2': [v2(x) for x in snfMp],
        'v2_detC': v2(detC),
        'CR3': dim == v2(detC),
    }
    if not want_atoms:
        return res, E, pairs, tP, basis, dim
    # ---- atoms: column classes of the fresh kernel basis ----
    cols = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        cols.setdefault(c, []).append(P)
    atoms = [sorted(v) for c, v in cols.items() if any(c)]
    res['atoms'] = {
        'atom_sets': sorted(atoms),
        'n_atoms': len(atoms),
        'sizes': sorted(len(a) for a in atoms),
        'zero_columns': sorted(cols.get((0,) * dim, [])),
        'partition_T': sorted(P for a in atoms for P in a) == sorted(pairs),
        'atom_tsums': [sum(tP[P] for P in a) % q for a in atoms],
        'all_zero_sum': all(sum(tP[P] for P in a) % q == 0 for a in atoms),
    }
    typ = typ_of(d)
    types = []
    for a in atoms:
        ts = {typ(P) for P in a}
        types.append(ts.pop() if len(ts) == 1 else 'MIXED')
    res['atoms']['sector_types'] = types
    res['atoms']['all_pure'] = all(t != 'MIXED' for t in types)
    res['atoms']['n_S_atoms'] = types.count('S')
    res['atoms']['n_M_atoms'] = types.count('M')
    # s action on atoms (fresh labels)
    asets = [set(a) for a in atoms]
    s_atom = []
    s_ok = True
    for a in atoms:
        sb = {s_map(P, h, d, ncls) for P in a}
        tgt = next((i for i, a2 in enumerate(asets) if sb == a2), None)
        if tgt is None:
            s_ok = False
        s_atom.append(tgt)
    res['atoms']['s_is_atom_permutation'] = s_ok
    res['atoms']['s_cycle_type'] = cycle_type(s_atom) if s_ok else None
    # kernel supports: all nonzero combos
    sups = []
    for r in range(1, dim + 1):
        for comb in combinations(range(dim), r):
            v = 0
            for kk in comb:
                v ^= basis[kk]
            sups.append(frozenset(pairs[j] for j in range(h)
                                  if (v >> j) & 1))
    sizes = sorted(len(s) for s in sups)
    res['ker'] = {
        'n_supports': len(sups),
        'support_sizes': sizes,
        'all_zero_sum': all(sum(tP[P] for P in s) % q == 0 for s in sups),
    }
    # SZ4 (mod-3 iota orbits, fresh)
    if ncls % 3 == 0:
        orbs = []
        for r in range(3):
            o = tuple(sorted((r, (d - r) % 3)))
            if o not in orbs:
                orbs.append(o)
        oidx = {}
        for kk, (a, b) in enumerate(orbs):
            oidx[a] = kk
            oidx[b] = kk
        mem = {kk: [] for kk in range(len(orbs))}
        for P in pairs:
            mem[oidx[P % 3]].append(P)
        fixed = [kk for kk, (a, b) in enumerate(orbs) if a == b]
        fk = fixed[0]
        res['SZ4'] = {
            'r_star': orbs[fk][0],
            'S_size': len(mem[fk]),
            'M_size': len(mem[1 - fk]),
            'S_sum': sum(tP[P] for P in mem[fk]) % q,
            'M_sum': sum(tP[P] for P in mem[1 - fk]) % q,
            'sizes_h_over_3': (len(mem[fk]) == h // 3
                               and len(mem[1 - fk]) == 2 * h // 3),
            'both_zero_sum': (sum(tP[P] for P in mem[fk]) % q == 0
                              and sum(tP[P] for P in mem[1 - fk]) % q == 0),
        }
    # GF(2) P1/P2/P3 + SI0 (fresh)
    taus = [r['tau'] for r in D['rows']]
    rows_S = [j for j in range(h) if typ(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ(taus[j]) == 'M']
    a = [[1 if E[j][i] == -1 else 0 for i in range(h)] for j in range(h)]
    Mset = [i for i, P in enumerate(pairs) if typ(P) == 'M']
    Sset = [i for i, P in enumerate(pairs) if typ(P) == 'S']
    fM = [sum(a[j][i] for i in Mset) % 2 for j in range(h)]
    fS_cls = sorted({fM[j] for j in rows_S})
    fM_cls = sorted({fM[j] for j in rows_M})
    res['GF2'] = {
        'P1_factorization': len(fS_cls) == 1 and len(fM_cls) == 1,
        'S_r_size': len(Sset),
        'f_S': fS_cls[0] if fS_cls else None,
        'f_M': fM_cls[0] if fM_cls else None,
        'P2_pinned_S': (fS_cls[0] == (len(Sset) - 1) % 2)
                       if fS_cls and q >= 11 else None,
        'P3_dim_flip': ((fM_cls[0] - fS_cls[0]) % 2
                        == (1 if dim == 0 else 0))
                       if fS_cls and fM_cls else None,
        'SI0_1M_in_kernel': (
            all(sum(B[r][i] for i in Mset) % 2 == 0 for r in range(h))
            and len(Mset) % 2 == 0),
    }
    # TAU TS0/TS2/TS4 (fresh)
    A = [sum(E[j][i] for i in Mset) for j in range(h)]
    gS = sorted({A[j] % 4 for j in rows_S})
    gM = sorted({A[j] % 4 for j in rows_M})
    if gS and gM:
        delta = (gS[0] - gM[0]) % 4
        res['TAU'] = {
            'g_S': gS[0], 'g_M': gM[0], 'delta_mod4': delta,
            'TS0_factorization': len(gS) == 1 and len(gM) == 1,
            'TS2_delta_dichotomy': ((delta == 2) == (dim == 0)),
        }
        M1 = [i for i, P in enumerate(pairs) if typ(P) == 'M'
              and (d - P) % 3 == (P + 1) % 3]
        M2 = [i for i, P in enumerate(pairs) if typ(P) == 'M'
              and (d - P) % 3 == (P + 2) % 3]
        m1S = sorted({sum(E[j][i] for i in M1) % 4 for j in rows_S})
        m1M = sorted({sum(E[j][i] for i in M1) % 4 for j in rows_M})
        m2S = sorted({sum(E[j][i] for i in M2) % 4 for j in rows_S})
        m2M = sorted({sum(E[j][i] for i in M2) % 4 for j in rows_M})
        res['TAU']['TS4_subsectors_dont_factor'] = (
            len(m1S) > 1 or len(m1M) > 1 or len(m2S) > 1 or len(m2M) > 1)
    # ATOM-ORBIT mod-6 blocks (fresh)
    if ncls % 6 == 0 and ncls // 6 > 1:
        orbs6 = []
        for r in range(6):
            o = tuple(sorted((r, (d - r) % 6)))
            if o not in orbs6:
                orbs6.append(o)
        oidx6 = {}
        for kk, (x, y) in enumerate(orbs6):
            oidx6[x] = kk
            oidx6[y] = kk
        blocks = [[] for _ in orbs6]
        for P in pairs:
            blocks[oidx6[P % 6]].append(P)
        blocks = [sorted(b) for b in blocks]
        sums6 = [sum(tP[P] for P in b) % q for b in blocks]
        rec = {
            'orbits_mod6': [list(o) for o in orbs6],
            'block_sizes': [len(b) for b in blocks],
            'block_sums': sums6,
            'all_zero_sum': all(s == 0 for s in sums6),
        }
        asets = [set(x) for x in atoms]
        contained = True
        apb = [0] * len(blocks)
        for atom in asets:
            hit = [bi for bi, b in enumerate(blocks) if atom <= set(b)]
            if len(hit) != 1:
                contained = False
                break
            apb[hit[0]] += 1
        rec['atom_block_containment'] = contained
        if contained:
            rec['atoms_per_block'] = apb
            blk_of_P = {P: oidx6[P % 6] for P in pairs}
            induced = {}
            consistent = True
            for bi in range(len(orbs6)):
                tgt = {blk_of_P[s_map(P, h, d, ncls)] for P in blocks[bi]}
                if len(tgt) != 1:
                    consistent = False
                    break
                induced[bi] = tgt.pop()
            pred = {}
            for bi, (x, y) in enumerate(orbs6):
                t = tuple(sorted(((x + h) % 6, (y + h) % 6)))
                for bj, o in enumerate(orbs6):
                    if tuple(sorted(o)) == t:
                        pred[bi] = bj
            rec['s_block_induced'] = induced
            rec['s_block_predicted'] = pred
            rec['s_block_consistent'] = consistent and induced == pred
        res['ATOM_ORBIT'] = rec
    # DIVISOR sweep (fresh)
    res['DIVISOR'] = divisor_sweep(D, pairs, tP)
    return res, E, pairs, tP, basis, dim


def main():
    out = {'validation': [], 'q89': None, 'checks': {}}
    ok_all = True

    # ---- 1. validate the fresh implementations on published values ----
    expected = {
        11: {'dim': 2, 'detC': -4, 'snfC': [2, 2]},
        13: {'dim': 0, 'detC': -3, 'snfC': [3]},
        17: {'dim': 2, 'detC': 4, 'snfC': [2, 2]},
        19: {'dim': 0, 'detC': -9, 'snfC': [3, 3]},
        59: {'dim': 4, 'detC': 1281640000, 'snfMp': [2, 2, 17900, 17900]},
        67: {'dim': 0, 'detC': 10644356479761,
             'snfC': [3262569, 3262569]},
        71: {'dim': 0, 'detC': 434050380625,
             'snfMp': [95, 95, 6935, 6935]},
        73: {'dim': 0, 'detC': 154128346707, 'snfC': [226663, 679989]},
        79: {'dim': 0, 'detC': -269177278264129,
             'snfC': [16406623, 16406623]},
        83: {'dim': 2, 'detC': 4622783804356,
             'snfC': [2150066, 2150066], 'snfMp': [2150066, 2150066]},
    }
    for q, exp in expected.items():
        D = load(q)
        r, _, _, _, _, _ = analyze_q(D)
        entry = {'q': q}
        entry['dim_match'] = r['dim_ker_B'] == exp['dim']
        entry['detC_match'] = r['detC'] == exp['detC']
        if 'snfC' in exp:
            entry['snfC_match'] = r['snf_C_nonunit'] == exp['snfC']
        if 'snfMp' in exp:
            entry['snfMp_match'] = r['snf_Mp_nonunit'] == exp['snfMp']
        entry['ok'] = all(v for k, v in entry.items()
                          if k.endswith('_match'))
        ok_all &= entry['ok']
        out['validation'].append(entry)
        print(f"V q={q}: dim={r['dim_ker_B']} detC={r['detC']} "
              f"snfC={r['snf_C_nonunit']} snfMp={r['snf_Mp_nonunit']} "
              f"-> {'OK' if entry['ok'] else 'MISMATCH'}", flush=True)

    # ---- 2. q=89 full fresh analysis ----
    D89 = json.load(open('outputs/cprime_data_q89.json'))
    pub_post = json.load(open('outputs/q89_post.json'))
    pub_core = json.load(open('outputs/cprime_core_q89.json'))
    pub_atoms = json.load(open('outputs/atoms_all.json'))['89']
    r89, E, pairs, tP, basis, dim = analyze_q(D89, want_atoms=True)
    out['q89'] = r89
    print('q89 fresh: dim', r89['dim_ker_B'], 'detC', r89['detC'],
          'snfC', r89['snf_C_nonunit'], 'snfMp', r89['snf_Mp_nonunit'],
          flush=True)

    q, h, d, ncls = D89['q'], D89['h'], D89['d'], D89['ncls']
    chk = out['checks']
    chk['dim_ker_B_eq_6'] = r89['dim_ker_B'] == 6
    chk['detC_eq_published'] = r89['detC'] == int(pub_post['detC'])
    chk['detMp_eq_pm_published'] = (abs(r89['detMp'])
                                    == abs(int(pub_post['detMp'])))
    chk['snfC_eq_published'] = (r89['snf_C_nonunit']
                                == pub_post['snf_C_nonunit'])
    chk['snfMp_eq_published'] = (r89['snf_Mp_nonunit']
                                 == pub_post['snf_Mp_nonunit'])
    chk['e2_eq_111122'] = r89['snf_Mp_e2'] == [1, 1, 1, 1, 2, 2]
    chk['v2_detC_eq_8'] = r89['v2_detC'] == 8
    chk['CR3_false'] = r89['CR3'] is False
    # CR3-K k=3 predictions fail (falsification independently confirmed)
    k = 3
    chk['CR3K_v2_pred_fails'] = r89['v2_detC'] != k * (k + 1)
    chk['CR3K_gap_pred_fails'] = (r89['v2_detC'] - r89['dim_ker_B']
                                  != k * (k - 1))
    chk['CR3K_e2_pred_fails'] = (r89['snf_Mp_e2'] != [1, 1, 2, 2, 3, 3])

    # published kernel supports: membership + rank
    pos = {P: j for j, P in enumerate(pairs)}
    pub_vecs = []
    for sup in pub_core['ker_supports_P']:
        v = 0
        for P in sup:
            v |= 1 << pos[P]
        pub_vecs.append(v)
    B = B_of_E(E)
    rowmasks = []
    for r in range(h):
        m = 0
        for i in range(h):
            if B[r][i]:
                m |= 1 << i
        rowmasks.append(m)
    chk['published_supports_in_kernel'] = all(
        bin(v & m).count('1') % 2 == 0
        for v in pub_vecs for m in rowmasks)
    chk['published_supports_rank_6'] = gf2_rank(pub_vecs) == 6

    # atoms
    chk['atoms_partition_eq_published'] = (
        r89['atoms']['atom_sets']
        == sorted(sorted(a) for a in pub_atoms['atoms']))
    chk['atoms_15_size3'] = (r89['atoms']['n_atoms'] == 15
                             and r89['atoms']['sizes'] == [3] * 15)
    chk['atoms_all_zero_sum'] = r89['atoms']['all_zero_sum']
    chk['atoms_partition_T'] = r89['atoms']['partition_T']
    chk['sector_purity_5S_10M'] = (r89['atoms']['all_pure']
                                   and r89['atoms']['n_S_atoms'] == 5
                                   and r89['atoms']['n_M_atoms'] == 10)
    chk['s_is_atom_permutation'] = r89['atoms']['s_is_atom_permutation']
    chk['s_cycle_type_eq_published'] = (
        r89['atoms']['s_cycle_type']
        == cycle_type(pub_atoms['s_action_on_atoms']))
    # published s_action_on_atoms is consistent with the published sets
    pub_sets = [set(a) for a in pub_atoms['atoms']]
    pub_s_ok = all(
        {s_map(P, h, d, ncls) for P in pub_sets[ai]}
        == pub_sets[pub_atoms['s_action_on_atoms'][ai]]
        for ai in range(len(pub_sets)))
    chk['published_s_action_consistent'] = pub_s_ok

    # kernel supports
    chk['ker_63_supports'] = r89['ker']['n_supports'] == 63
    chk['ker_all_zero_sum'] = r89['ker']['all_zero_sum']
    chk['ker_size_histogram_eq'] = (r89['ker']['support_sizes']
                                    == pub_post['ker']['support_sizes'])

    # SZ4 / GF(2) / TAU
    chk['SZ4'] = (r89['SZ4']['S_size'] == 15
                  and r89['SZ4']['M_size'] == 30
                  and r89['SZ4']['both_zero_sum']
                  and r89['SZ4']['sizes_h_over_3'])
    chk['GF2_P1'] = r89['GF2']['P1_factorization'] is True
    chk['GF2_fS_fM_eq_1'] = (r89['GF2']['f_S'] == 1
                             and r89['GF2']['f_M'] == 1)
    chk['GF2_P2_falsified'] = r89['GF2']['P2_pinned_S'] is False
    chk['GF2_P3'] = r89['GF2']['P3_dim_flip'] is True
    chk['SI0_1M_in_kernel'] = r89['GF2']['SI0_1M_in_kernel'] is True
    chk['TAU_gS_gM_eq_0'] = (r89['TAU']['g_S'] == 0
                             and r89['TAU']['g_M'] == 0)
    chk['TAU_TS0'] = r89['TAU']['TS0_factorization'] is True
    chk['TAU_TS2'] = r89['TAU']['TS2_delta_dichotomy'] is True
    chk['TAU_TS4'] = r89['TAU']['TS4_subsectors_dont_factor'] is True

    # ATOM-ORBIT / DIVISOR
    ao = r89['ATOM_ORBIT']
    chk['ATOM_ORBIT_blocks_15_zerosum'] = (ao['block_sizes']
                                          == [15, 15, 15]
                                          and ao['all_zero_sum'])
    chk['ATOM_ORBIT_atoms_per_block_555'] = (ao.get('atoms_per_block')
                                             == [5, 5, 5])
    chk['ATOM_ORBIT_s_block'] = ao.get('s_block_consistent') is True
    chk['DIVISOR_pass_eq_proper_divisors'] = r89['DIVISOR']['converse_ok']
    chk['DIVISOR_pass_eq_published'] = (r89['DIVISOR']['pass_set']
                                        == pub_post['DIVISOR']['pass_set'])

    # det E (fresh) and CR2 ratio
    detE = det_fraction(E)
    chk['detE_eq_published'] = detE == int(pub_core['detE'])
    chk['CR2_ratio'] = abs(detE) == (2 ** (h - 1)) * abs(r89['detC'])

    # functional triples {f, g, f+g}: predicted 0 at k=3
    colints = set()
    for P in pairs:
        c = tuple((b >> pos[P]) & 1 for b in basis)
        if any(c):
            colints.add(sum(bb << i for i, bb in enumerate(c)))
    ints = sorted(colints)
    intset = set(ints)
    n_triples = 0
    for i1 in range(len(ints)):
        for i2 in range(i1 + 1, len(ints)):
            s12 = ints[i1] ^ ints[i2]
            if s12 in intset and s12 not in (ints[i1], ints[i2]):
                n_triples += 1
    chk['functional_triples_eq_0'] = n_triples == 0

    out['all_validation_ok'] = ok_all
    out['n_checks_pass'] = sum(1 for v in chk.values() if v)
    out['n_checks_total'] = len(chk)
    with open('outputs/verify_q89.json', 'w') as f:
        json.dump(out, f, indent=1)
    print()
    for kk, v in chk.items():
        print(f"  {'PASS' if v else 'FAIL'}  {kk}")
    print(f"\nvalidation: {'ALL OK' if ok_all else 'MISMATCH'}; "
          f"q89 checks: {out['n_checks_pass']}/{out['n_checks_total']}")


if __name__ == '__main__':
    main()
