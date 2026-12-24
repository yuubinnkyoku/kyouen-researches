"""Kernel structure analysis at q = 59 (0830z fastlane).

dim ker2 B(E_59) = 4 (first dim-4 case; shadow exception #4).
This script recovers the full structure from the saved extraction:

  - all 15 nonzero kernel vectors: 6 with support size 10 (= h/3),
    9 with support size 20; ALL are zero-sum (t-sum = 0 mod q).
  - the 6 minimal supports decompose T into 6 ATOMS B1..B6 of size
    h/6 = 5 (pairwise disjoint, partition of T), each individually
    zero-sum, grouped into 2 triples {B1,B2,B3}, {B4,B5,B6};
  - ker2 B(E) = E_3 (+) E_3 exactly: the even-weight selections on
    each triple (16 vectors);
  - the half-period involution s (K3177 NEG-pair) exchanges the two
    triples block-by-block: B1<->B6, B2<->B5, B3<->B4; hence
    s(ker2 B(E)) = ker2 B(E) (4th case, first with dim 4).

Unified conjecture (recorded, not proved): ker2 B(E_q) = (E_3)^k for
some k >= 0 (dim ker B = 2k), with T partitioned into 3k zero-sum
blocks of size h/(3k) grouped into k triples; k=1 for q=11,17,41
(dim 2, blocks h/3), k=2 for q=59 (blocks h/6). Necessarily 3k | h.

Run: python3 scripts/analyze_ker_q59.py   (needs outputs/cprime_data_q59.json)
"""
import sys, json, itertools
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel


def analyze(D):
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    pairs = [p['P'] for p in D['pairs']]
    tP = {p['P']: p['tP'] for p in D['pairs']}
    E, _, _ = build_Efull(D)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    assert len(ker) == 4

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    # all kernel vectors and their supports / t-sums
    ker_sets = []
    for r in range(0, 5):
        for comb in itertools.combinations(range(4), r):
            v = [0] * h
            for k in comb:
                for j in range(h):
                    v[j] ^= ker[k][j]
            supp = frozenset(pairs[j] for j in range(h) if v[j])
            ker_sets.append(supp)
    minsupp = sorted((S for S in ker_sets if len(S) == h // 3),
                     key=sorted)
    zero_sum = all(sum(tP[p] for p in S) % q == 0
                   for S in ker_sets if S)
    sizes = sorted(len(S) for S in ker_sets if S)

    # atoms: pick overlapping / disjoint minimal supports
    K1 = minsupp[0]
    K4 = next(S for S in minsupp if len(S & K1) == h // 6)
    K2 = next(S for S in minsupp
              if S not in (K1, K4) and not (S & K1))
    K3 = next(S for S in minsupp
              if S not in (K1, K2, K4) and len(S & K2) == h // 6)
    B1, B2, B3 = K1 & K4, K1 - K4, K4 - K1
    B4, B5, B6 = K2 & K3, K2 - K3, K3 - K2
    blocks = [B1, B2, B3, B4, B5, B6]
    is_partition = sorted(x for b in blocks for x in b) == sorted(pairs)
    block_sums = [sum(tP[p] for p in b) % q for b in blocks]

    # ker == E3 + E3?
    even3 = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    struct_sets = set()
    for a in even3:
        for b in even3:
            S = set()
            for i, flag in enumerate(a):
                if flag:
                    S |= blocks[i]
            for i, flag in enumerate(b):
                if flag:
                    S |= blocks[3 + i]
            struct_sets.add(frozenset(S))
    ker_equals_struct = set(ker_sets) == struct_sets

    # s action on blocks
    s_action = []
    for b in blocks:
        sb = set(s(p) for p in b)
        tgt = next(j for j, b2 in enumerate(blocks) if sb == b2)
        s_action.append(tgt)
    s_is_block_perm = all(set(s(p) for p in blocks[i]) == blocks[s_action[i]]
                          for i in range(6))

    return {
        'q': q, 'h': h, 'dim_ker_B': len(ker),
        'nonzero_kernel_vectors': len(ker_sets) - 1,
        'support_sizes': sizes,
        'all_nonzero_zero_sum': zero_sum,
        'minimal_supports': [sorted(S) for S in minsupp],
        'atoms': [sorted(b) for b in blocks],
        'atom_size': h // 6,
        'atoms_partition_T': is_partition,
        'atom_tsums': block_sums,
        'ker_equals_E3_plus_E3': ker_equals_struct,
        's_action_on_atoms': s_action,
        's_is_atom_permutation': s_is_block_perm,
        's_swaps_triples': s_action == [5, 4, 3, 2, 1, 0],
    }


def main():
    D = json.load(open('outputs/cprime_data_q59.json'))
    res = analyze(D)
    print(json.dumps(res, indent=1))
    with open('outputs/ker_structure_q59.json', 'w') as f:
        json.dump(res, f, indent=1)
    print('saved outputs/ker_structure_q59.json')


main()
