"""Atom structure of ker2 B(E_q) at the shadow exceptions q=11,17,41,59.

For dim ker B = 2 (k=1): the 3 nonzero kernel vectors have supports of
size h/3; the canonical zero-sum 3-partition atoms are recovered as
  B1 = supp(v1) & supp(v3), B2 = supp(v1) & supp(v2), B3 = supp(v2) & supp(v3)
(up to labeling; supp(v1+v2)=supp(v3) etc.).
For q=59 (dim 4, k=2) the published 6 atoms (ker_structure_q59.json)
are used. This script then looks for REGULARITY of the atoms in class
space: s-compatibility, arithmetic structure, and the action of the
half-period involution on the atom indices.
"""
import sys, os, json, itertools
DATA_DIRS = ['data', 'outputs', '.']


def find(name):
    for d in DATA_DIRS:
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    raise FileNotFoundError(name)


def out(name):
    return os.path.join('outputs' if os.path.isdir('outputs') else 'verify', name)
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel


def load_q(q):
    for f in [find('cprime_small.json'), find('cprime_big.json'),
              find('ext_seq.json'), find('cprime_data_q59.json')]:
        d = json.load(open(f))
        if isinstance(d, list):
            for x in d:
                if x['q'] == q:
                    return x
        elif d.get('q') == q:
            return d
    raise KeyError(q)


def s_of(P, q, h, d, ncls):
    i1 = (P + h) % ncls
    i2 = (d - P - h) % ncls
    return min(i1, i2)


def atoms_q(D):
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    pairs = [p['P'] for p in D['pairs']]
    tP = {p['P']: p['tP'] for p in D['pairs']}
    E, _, _ = build_Efull(D)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    return q, h, d, ncls, pairs, tP, ker


def analyze_dim2(D):
    q, h, d, ncls, pairs, tP, ker = atoms_q(D)
    assert len(ker) == 2, (q, len(ker))
    v1, v2 = ker
    v3 = [(a ^ b) for a, b in zip(v1, v2)]
    s1 = frozenset(pairs[j] for j in range(h) if v1[j])
    s2 = frozenset(pairs[j] for j in range(h) if v2[j])
    s3 = frozenset(pairs[j] for j in range(h) if v3[j])
    # E_3 structure: the 3 nonzero vectors are the even-weight selections
    # on the 3 atoms, so their supports have size 2h/3 and the ATOMS are
    # the complements T \ supp(v_i), each of size h/3.
    assert all(len(s) == 2 * (h // 3) for s in (s1, s2, s3)), (q, len(s1))
    assert all(sum(tP[p] for p in s) % q == 0 for s in (s1, s2, s3)), q
    T = set(pairs)
    B1 = T - s1; B2 = T - s2; B3 = T - s3
    assert B1 | B2 | B3 == T and not (B1 & B2) and not (B1 & B3) \
        and not (B2 & B3), q
    assert all(len(b) == h // 3 for b in (B1, B2, B3)), q
    assert all(sum(tP[p] for p in b) % q == 0 for b in (B1, B2, B3)), q
    blocks = [B1, B2, B3]
    # s action on blocks
    sact = []
    for b in blocks:
        sb = set(s_of(p, q, h, d, ncls) for p in b)
        tgt = [j for j, b2 in enumerate(blocks) if sb == b2]
        assert len(tgt) == 1, (q, sb)
        sact.append(tgt[0])
    return {
        'q': q, 'h': h, 'dim_ker_B': 2,
        'atoms': [sorted(b) for b in blocks],
        'atom_sums': [sorted(sum(tP[p] for p in b) % q for b in blocks)],
        's_action_on_atoms': sact,
        'pairs': pairs,
        'tP': {str(p): tP[p] for p in pairs},
        'd': d,
    }


res = {}
for q in (11, 17, 41):
    D = load_q(q)
    res[q] = analyze_dim2(D)
    print(f"q={q}: atoms={res[q]['atoms']} s_action={res[q]['s_action_on_atoms']}"
          f" d={res[q]['d']}", flush=True)

k59 = json.load(open(find('ker_structure_q59.json')))
res[59] = {
    'q': 59, 'h': 30, 'dim_ker_B': 4,
    'atoms': k59['atoms'],
    's_action_on_atoms': k59['s_action_on_atoms'],
    'minimal_supports': k59['minimal_supports'],
}
D59 = load_q(59)
res[59]['pairs'] = [p['P'] for p in D59['pairs']]
res[59]['tP'] = {str(p['P']): p['tP'] for p in D59['pairs']}
res[59]['d'] = D59['d']
print("q=59: atoms=", k59['atoms'], "s_action=", k59['s_action_on_atoms'],
      "d=", D59['d'], flush=True)

json.dump(res, open(out('atoms_all.json'), 'w'), indent=1)
print("saved", out("atoms_all.json"))
