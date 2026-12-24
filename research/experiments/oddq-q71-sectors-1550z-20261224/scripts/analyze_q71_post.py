"""Post-extraction analysis at q = 71 (1550z fastlane).

Runs on outputs/cprime_data_q71.json (produced by extract_q71.py):
  1. cprime_full.analyze  -> det F (U2 certificate data), OF checks
  2. SNF of C_71 (snf_int + snf_fraction, cross-impl agreement)
  3. if dim ker2 B > 0: generalized kernel/atom structure analysis
     (dim 2k, k = 1 or 2) + sector typing of atoms (E3K-S check)

Usage: python3 scripts/analyze_q71_post.py
"""
import sys, json, itertools
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel
from cprime_core import core_C, det_exact
from cprime_full import analyze as full_analyze, build_F
from cprime_snf_core import snf_int, snf_fraction


def sector_of_pair(P, d, ncls, r):
    m1, m2 = P % 3, ((d - P) % ncls) % 3
    if m1 == m2:
        return 'S'
    return 'M'


def ker_analysis(D):
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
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
    minsupp = sorted((S for S in ker_sets if len(S) == 3 * atom_size),
                     key=sorted)
    out['support_sizes'] = sorted(len(S) for S in ker_sets)
    out['all_nonzero_zero_sum'] = all(
        sum(tP[p] for p in S) % q == 0 for S in ker_sets)
    out['n_minimal_supports'] = len(minsupp)
    out['atom_size'] = atom_size
    if k == 1:
        # dim 2: 3 minimal supports of size 2h/3 -> atoms = complements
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
    # sector typing (E3K-S): needs 3 | ncls
    if ncls % 3 == 0:
        r_sec = next(a for a in range(3) if (2 * a - d) % 3 == 0)
        types = []
        for b in blocks:
            ts = {sector_of_pair(P, d, ncls, r_sec) for P in b}
            types.append(ts.pop() if len(ts) == 1 else 'MIXED')
        out['sector_r'] = r_sec
        out['atom_sector_types'] = types
        out['triple_composition_1S_2M'] = all(
            sorted(types[3 * i:3 * i + 3]) == ['M', 'M', 'S']
            for i in range(k))
    # s action
    s_action = []
    for b in blocks:
        sb = set(s(p) for p in b)
        tgt = next((j for j, b2 in enumerate(blocks) if sb == b2), None)
        s_action.append(tgt)
    out['s_action_on_atoms'] = s_action
    out['s_is_atom_permutation'] = all(x is not None for x in s_action)
    return out


def main():
    D = json.load(open('outputs/cprime_data_q71.json'))
    q = D['q']
    res = {'q': q, 'h': D['h'], 'd': D['d']}

    # 1. full analysis (det F etc.)
    fr = full_analyze(D)
    if fr is None:
        res['full'] = None
        print('full: not applicable (h even; odd-full is h-odd only)', flush=True)
    else:
        res['full'] = {kk: fr[kk] for kk in fr if kk not in ('E', 'F')}
        print(f"full: detF!=0={fr['OF2_nonzero']}", flush=True)

    # 2. SNF of C
    E, pairs, u = build_Efull(D)
    C = core_C(E)
    s1 = snf_int(C)
    s2 = snf_fraction(C)
    detC = det_exact(C)
    prod = 1
    for x in s1:
        prod *= x
    nonone = [x for x in s1 if x != 1]
    res['snf'] = {
        'snf_nonone': nonone,
        'agree_two_impls': s1 == s2,
        'detC': str(detC),
        'product_eq_absdet': (prod == abs(detC.numerator)) if detC != 0
                             else (len(s1) < len(C)),
        'paired_last_two': (len(nonone) >= 2 and nonone[-1] == nonone[-2]),
    }
    print(f"snf: nonone={nonone} agree={s1 == s2}", flush=True)

    # 3. kernel structure if nontrivial
    res['ker'] = ker_analysis(D)
    print(f"ker: {json.dumps(res['ker'])[:300]}", flush=True)

    with open('outputs/q71_post.json', 'w') as f:
        json.dump(res, f, indent=1)
    print('saved outputs/q71_post.json')


main()
