"""q-parametric post-extraction analysis (1850z session; derived
from analyze_q83_post.py of the 1730z kit: q from argv, filenames
parametrized, and the ker_analysis ncls hardcode (q+1, valid only
for q = 5 mod 6) replaced by D["ncls"] so q = 1 mod 6 works).

Runs on outputs/cprime_data_q83.json (produced by extract_q83.py):
  1. det C exact, factorization, square test
     (1630z measured: det C = 4622783804356 = 2150066^2 = (2*251*4283)^2).
  2. SNF(C_83) by the corank-profile method (analyze_q67_post.py,
     rigorous: det exponents all <= 2, chain enumeration + exact
     coranks). Expected [1^39, 2150066, 2150066].
  3. M'_83 = [E[0]; (E[i]-E[0])/2] (K3178): det M' exact (Lemma CR:
     +-det C), SNF(M'_83) by corank-profile, e2 2-adic exponents,
     CR3-K check (k=1 -> v2(det C)=2, gap=0, CR3 equality 2=2).
     Expected SNF(M'_83) = [1^40, 2150066, 2150066], e2=[1,1].
  4. kernel/atom structure (ker_analysis copied from the 1550z
     analyze_q71_post.py, unchanged logic): dim 2 -> k=1 atoms,
     zero-sums, E3K-S sector typing, s action.
     Expected: 3 atoms of size 14 = h/3, types [M,S,M],
     s action [0,1,2] (h=42 = 0 mod 6 -> identity).
  5. writes outputs/atoms_q83.json (1550z atoms_all format) and
     extends outputs/atoms_all.json with the "83" entry for
     mod6_orbits.py MO3/MO4/MO5.
  6. SZ4-style M=3 sector data for q=83 (S_r / M blocks, sizes
     h/3 = 14 and 2h/3 = 28, zero sums) - extends the published
     SZ4 table (q=5,11,17,23,29,59) to q=83.

Usage: python3 scripts/analyze_q83_post.py
"""
import sys, json, itertools
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel
from cprime_core import core_C, det_exact


def factorize(n):
    facs = {}
    x = 2
    while x * x <= n:
        while n % x == 0:
            facs[x] = facs.get(x, 0) + 1
            n //= x
        x += 1
    if n > 1:
        facs[n] = facs.get(n, 0) + 1
    return facs


def corank_mod_p(M, p):
    m = len(M)
    A = [[x % p for x in row] for row in M]
    rank = 0
    for col in range(m):
        piv = None
        for i in range(rank, m):
            if A[i][col] % p:
                piv = i
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        for i in range(rank + 1, m):
            if A[i][col] % p:
                f = (A[i][col] * inv) % p
                for c2 in range(m):
                    A[i][c2] = (A[i][c2] - f * A[rank][c2]) % p
        rank += 1
    return m - rank


def snf_from_profile(det_facs, coranks):
    """Nonunit Smith factors from det factorization + per-prime coranks
    (analyze_q67_post.py, rigorous for exponents <= 2)."""
    ps = sorted(det_facs)
    e = [det_facs[p] for p in ps]
    assert all(x <= 2 for x in e), 'method covers e <= 2'
    cands = [[tuple(e)]]
    for v1 in itertools.product(*[range(x + 1) for x in e]):
        if all(x == 0 for x in v1):
            continue
        v2 = tuple(e[k] - v1[k] for k in range(len(e)))
        if all(v2[k] >= v1[k] for k in range(len(e))):
            cands.append([v1, v2])
    for c in cands:
        prof = tuple(sum(1 for v in c if v[k] >= 1) for k in range(len(e)))
        if prof == tuple(coranks):
            return c, prof
    return None, None


def profile_snf(M, name, res):
    detM = det_exact(M)
    detM = int(detM) if isinstance(detM, int) else detM.numerator
    facs = factorize(abs(detM))
    coranks = [corank_mod_p(M, p) for p in sorted(facs)]
    cand, prof = snf_from_profile(facs, coranks)
    ps = sorted(facs)
    vals = []
    for v in (cand or []):
        x = 1
        for k, p in enumerate(ps):
            x *= p ** v[k]
        vals.append(x)
    out = {
        'det': str(detM),
        'factorization': {str(k): v for k, v in facs.items()},
        'coranks': {str(p): c for p, c in zip(ps, coranks)},
        'snf_nonunit': vals,
        'snf_vectors': [list(v) for v in cand] if cand else None,
        'e2': [v2_of(x) for x in vals],
        'method': 'corank-profile (rigorous)',
    }
    res[name] = out
    print(f"{name}: det={detM} snf_nonunit={vals} e2={out['e2']}", flush=True)
    return out


def v2_of(x):
    v = 0
    while x and x % 2 == 0:
        x //= 2
        v += 1
    return v


def sector_of_pair(P, d, ncls):
    m1, m2 = P % 3, ((d - P) % ncls) % 3
    return 'S' if m1 == m2 else 'M'


def ker_analysis(D):
    """Copied unchanged from analyze_q71_post.py (1550z kit)."""
    q = D['q']; h = D['h']; d = D['d']; ncls = D['ncls']
    pairs = [p['P'] for p in D['pairs']]
    tP = {p['P']: p['tP'] for p in D['pairs']}
    E, _, _ = build_Efull(D)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    dim = len(ker)
    out = {'q': q, 'h': h, 'dim_ker_B': dim}
    if dim == 0:
        out['note'] = 'trivial kernel; no atom structure'
        return out
    if dim % 2 or dim > 4:
        out['note'] = f'dim {dim} outside generalized k<=2 analysis'
        return out
    k = dim // 2

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    ker_sets = []
    for r0 in range(0, dim + 1):
        for comb in itertools.combinations(range(dim), r0):
            v = [0] * h
            for kk in comb:
                for j in range(h):
                    v[j] ^= ker[kk][j]
            supp = frozenset(pairs[j] for j in range(h) if v[j])
            if supp:
                ker_sets.append(supp)
    atom_size = h // (3 * k)
    # Minimal kernel supports have size (k+1)*atom_size: k=1 -> 2h/3
    # (3 supports; atoms = complements), k=2 -> h/2 (the K1..K4
    # algebra below; q=59 record).
    # [erratum vs the 1550z analyze_q71_post.py: its filter 3*atom_size
    #  is correct for k=2 (q=59 structure) but empty for k=1 (where the
    #  minimal supports are 2*atom_size); the k=1 branch was never
    #  exercised there (q=71 has dim 0), so no published result is
    #  affected. Fixed here; recorded in notes-1730z.md.]
    minsupp = sorted((S for S in ker_sets
                      if len(S) == (k + 1) * atom_size),
                     key=sorted)
    out['support_sizes'] = sorted(len(S) for S in ker_sets)
    out['all_nonzero_zero_sum'] = all(
        sum(tP[p] for p in S) % q == 0 for S in ker_sets)
    out['n_minimal_supports'] = len(minsupp)
    out['atom_size'] = atom_size
    if k == 1:
        atoms = []
        for S in minsupp:
            atoms.append(frozenset(p for p in pairs if p not in S))
        blocks = atoms
    else:
        K1 = minsupp[0]
        K4 = next(S for S in minsupp if len(S & K1) == 2 * atom_size)
        K2 = next(S for S in minsupp
                  if S not in (K1, K4) and not (S & K1))
        K3 = next(S for S in minsupp
                  if S not in (K1, K2, K4) and len(S & K2) == 2 * atom_size)
        B1, B2, B3 = K1 & K4, K1 - K4, K4 - K1
        B4, B5, B6 = K2 & K3, K2 - K3, K3 - K2
        blocks = [B1, B2, B3, B4, B5, B6]
    out['atoms_partition_T'] = (sorted(x for b in blocks for x in b)
                               == sorted(pairs))
    out['atom_tsums'] = [sum(tP[p] for p in b) % q for b in blocks]
    if ncls % 3 == 0:
        r_sec = next(a for a in range(3) if (2 * a - d) % 3 == 0)
        types = []
        for b in blocks:
            ts = {sector_of_pair(P, d, ncls) for P in b}
            types.append(ts.pop() if len(ts) == 1 else 'MIXED')
        out['sector_r'] = r_sec
        out['atom_sector_types'] = types
        out['triple_composition_1S_2M'] = all(
            sorted(types[3 * i:3 * i + 3]) == ['M', 'M', 'S']
            for i in range(k))
    s_action = []
    for b in blocks:
        sb = set(s(p) for p in b)
        tgt = next((j for j, b2 in enumerate(blocks) if sb == b2), None)
        s_action.append(tgt)
    out['s_action_on_atoms'] = s_action
    out['s_is_atom_permutation'] = all(x is not None for x in s_action)
    out['atoms'] = [sorted(b) for b in blocks]
    return out


def main():
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 83
    D = json.load(open(f'outputs/cprime_data_q{q}.json'))
    h, d, ncls = D['h'], D['d'], D['ncls']
    res = {'q': q, 'h': h, 'd': d, 'ncls': ncls}

    # 1-2. det C + SNF(C_83)
    E, pairs, u = build_Efull(D)
    C = core_C(E)
    detC = det_exact(C)
    detC = int(detC) if isinstance(detC, int) else detC.numerator
    facs = factorize(abs(detC))
    res['detC'] = str(detC)
    res['detC_factorization'] = {str(k): v for k, v in facs.items()}
    res['detC_is_square'] = all(v % 2 == 0 for v in facs.values())
    profile_snf(C, 'snf_C', res)

    # 3. M'_83
    Mp = [E[0][:]] + [[(E[i][c] - E[0][c]) // 2 for c in range(h)]
                      for i in range(1, h)]
    detMp = det_exact(Mp)
    res['detMp'] = str(detMp)
    res['detMp_eq_pm_detC'] = abs(int(detMp)) == abs(detC)
    profile_snf(Mp, 'snf_Mp', res)
    # CR3 / CR3-K
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    dim = len(gf2_kernel(B, h))
    v2C = facs.get(2, 0)
    res['dim_ker_B'] = dim
    res['v2_detC'] = v2C
    res['CR3'] = (dim == v2C)
    res['CR3K_k'] = dim // 2
    res['CR3K_v2_pred'] = (dim // 2) * (dim // 2 + 1)
    res['CR3K_gap'] = v2C - dim
    res['CR3K_gap_pred'] = (dim // 2) * (dim // 2 - 1)

    # 4. kernel/atom structure
    res['ker'] = ker_analysis(D)
    print(f"ker: {json.dumps(res['ker'])[:400]}", flush=True)

    # 5. atoms_all-format output + merge into outputs/atoms_all.json
    ker = res['ker']
    if dim > 0:
        atoms_rec = {
            'q': q, 'h': h, 'dim_ker_B': dim,
            'atoms': ker['atoms'],
            'atom_sums': [ker['atom_tsums']],
            's_action_on_atoms': ker['s_action_on_atoms'],
            'pairs': sorted(p['P'] for p in D['pairs']),
            'tP': {str(p['P']): p['tP'] for p in D['pairs']},
            'd': d,
        }
    else:
        # dim 0 (q=67/71-style): no atom structure; record the
        # minimal atoms_all entry so mod6_orbits MO3/MO4 skip it.
        atoms_rec = {
            'q': q, 'h': h, 'dim_ker_B': 0,
            'atoms': [], 'atom_sums': [],
            's_action_on_atoms': [],
            'pairs': sorted(p['P'] for p in D['pairs']),
            'tP': {str(p['P']): p['tP'] for p in D['pairs']},
            'd': d,
        }
    json.dump(atoms_rec, open(f'outputs/atoms_q{q}.json', 'w'), indent=1)
    try:
        atoms_all = json.load(open('outputs/atoms_all.json'))
    except FileNotFoundError:
        atoms_all = {}
    atoms_all[str(q)] = atoms_rec
    json.dump(atoms_all, open('outputs/atoms_all.json', 'w'), indent=1)

    # 6. SZ4-style M=3 sector data
    if ncls % 3 == 0:
        r_sec = next(a for a in range(3) if (2 * a - d) % 3 == 0)
        tP = {p['P']: p['tP'] for p in D['pairs']}
        S = sorted(p['P'] for p in D['pairs'] if sector_of_pair(p['P'], d, ncls) == 'S')
        Mx = sorted(p['P'] for p in D['pairs'] if sector_of_pair(p['P'], d, ncls) == 'M')
        res[f'SZ4_q{q}'] = {
            'r_preserved': r_sec,
            'S_size': len(S), 'M_size': len(Mx),
            'S_sum': sum(tP[p] for p in S) % q,
            'M_sum': sum(tP[p] for p in Mx) % q,
            'sizes_h_over_3': (len(S) == h // 3 and len(Mx) == 2 * h // 3),
        }
        print(f"SZ4 q{q}: r={r_sec} |S|={len(S)} |M|={len(Mx)} "
              f"sums={res[f'SZ4_q{q}']['S_sum']},{res[f'SZ4_q{q}']['M_sum']}",
              flush=True)

    with open(f'outputs/q{q}_post.json', 'w') as f:
        json.dump(res, f, indent=1)
    print(f'saved outputs/q{q}_post.json')


main()
