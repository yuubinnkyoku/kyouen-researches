r"""SECTOR-IND v2 (1850z): adds the first q = 1 mod 6 sector data
points (q=73, 79: ncls = q-1 divisible by 3, so the S_r/M sector
decomposition exists) and q=89 to the 1730z q=83 check.

SECTOR-IND: the mixed-sector indicator 1_M lies in ker2 B(E_q)
exactly at the shadow exceptions.

Background:
- B(E) = [ones; rows (a_j + a_0)] over GF(2), a_j = indicator of
  E[j] = -1 (cprime_shadow_kernel.py build_Efull / K3138 Theorem SR:
  shadow-solvable <=> 1_S in ker2 B).
- Known elementary criterion (K3163 note): 1_S in ker2 B <=>
  |S| even and sum_{P in S} E[j][P] = sum_{P in S} E[0][P] (mod 4)
  for every row j.
- Sectors (K3199): q = 5 mod 6, pairs split into S_r (preserved,
  |S_r| = h/3) and M (mixed, |M| = 2h/3).

New claim (SECTOR-IND, conjectured, 8/8 + q=67 below):
    dim ker2 B(E_q) > 0  <=>  1_M in ker2 B(E_q)
    <=> sum_{P in M} E[j][P] = 2 (mod 4) for every row j.
The direction (<-) is trivial (1_M != 0); the content is (=>).
Failure at dim-0 primes is a cheap dim-0 certificate (SI1b).

Conditional theorem (proved as an implication, see K item):
    E3K + SECTOR-IND => E3K-S (1) sector purity and (2) triple 1S+2M.
(1_M in ker2 B is constant on the E3K atoms with even per-triple
weight, so M is a union of atoms, exactly 2 per triple by counting
|M| = 2k atom-sizes over k triples; each triple is thus 1 S_r atom
+ 2 M atoms, and S_r = T \ M is a union of atoms.)

Checks per prime (all preserved primes with extraction data):
  SI0: B . 1_M = 0 over GF(2) directly (matvec, independent impl.)
  SI1: 1_M in span(ker basis) (second implementation)
  SI1b: all row sums sum_M E[j] = 2 (mod 4) (third formulation)
  SI2: joint-constancy atoms of ker are sector-pure (dim > 0 only)
"""
# [q=83 extension (K3203 kit): the 1550z script with
#  'cprime_data_q83.json' added to load_q, 83 added to QS, 83 added to the exception list. No other changes.]
import sys, os, json
sys.path.insert(0, 'scripts')
from cprime_shadow_kernel import build_Efull, gf2_kernel

DATA_DIRS = ['data', 'outputs', '.']


def find(name):
    for d in DATA_DIRS:
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    raise FileNotFoundError(name)


def load_q(q):
    for f in ['cprime_small.json', 'cprime_big.json', 'ext_seq.json',
              'cprime_data_q59.json', 'cprime_data_q71.json',
              'cprime_data_q67.json',
              'cprime_data_q83.json', 'cprime_data_q73.json',
              'cprime_data_q79.json', 'cprime_data_q89.json']:
        try:
            d = json.load(open(find(f)))
        except FileNotFoundError:
            continue
        if isinstance(d, list):
            for x in d:
                if x['q'] == q:
                    return x
        elif d.get('q') == q:
            return d
    raise KeyError(q)


def in_span_gf2(basis, v):
    rows = [r[:] for r in basis]
    v = v[:]
    n = len(v)
    for col in range(n):
        piv = None
        for i, r in enumerate(rows):
            if r[col] == 1 and all(r[c] == 0 for c in range(col)):
                piv = i
                break
        if piv is None:
            continue
        for i in range(len(rows)):
            if i != piv and rows[i][col] == 1:
                rows[i] = [(a ^ b) for a, b in zip(rows[i], rows[piv])]
        if v[col] == 1:
            v = [(a ^ b) for a, b in zip(v, rows[piv])]
    return all(x == 0 for x in v)


def check(q):
    D = load_q(q)
    h = D['h']; d = D['d']
    E, pairs, u = build_Efull(D)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]

    def typ(P):
        return 'S' if P % 3 == (d - P) % 3 else 'M'

    Mset = {i for i, P in enumerate(pairs) if typ(P) == 'M'}
    Sset = {i for i, P in enumerate(pairs) if typ(P) == 'S'}
    oneM = [1 if i in Mset else 0 for i in range(h)]
    # SI0: direct GF(2) matvec B . 1_M
    si0 = all(sum(B[i][c] & oneM[c] for c in range(h)) % 2 == 0
              for i in range(h))
    ker = gf2_kernel(B, h)
    dim = len(ker)
    si1 = in_span_gf2(ker, oneM) if dim > 0 else all(x == 0 for x in oneM)
    # SI1b: row sums mod 4
    sums = [sum(E[j][i] for i in Mset) % 4 for j in range(h)]
    si1b = len(set(sums)) == 1 and sums[0] == 2
    # SI2: atoms (joint constancy of kernel basis signatures)
    if dim > 0:
        sig = {}
        for c in range(h):
            s = tuple(k[c] for k in ker)
            sig.setdefault(s, []).append(c)
        atoms = list(sig.values())
        si2 = all(len({typ(pairs[c]) for c in A}) == 1 for A in atoms)
        types = [''.join(sorted({typ(pairs[c]) for c in A})) for A in atoms]
        natoms = len(atoms)
    else:
        si2, types, natoms = None, [], 0
    return {'h': h, 'dim_ker_B': dim, '|M|': len(Mset), '|S_r|': len(Sset),
            'SI0_Bmatvec': si0, 'SI1_span': si1, 'SI1b_rowsums2mod4': si1b,
            'SI1b_sums': sums, 'SI2_atoms_pure': si2, 'atom_types': types,
            'n_atoms': natoms}


QS = [5, 11, 17, 23, 29, 41, 59, 67, 71, 73, 79, 83, 89]
res = {}
for q in QS:
    try:
        r = check(q)
    except KeyError:
        print(f'q={q}: no extraction data yet, skipped', flush=True)
        continue
    res[q] = r
    print(f"q={q}: h={r['h']} dim={r['dim_ker_B']} |M|={r['|M|']} "
          f"SI0={r['SI0_Bmatvec']} SI1={r['SI1_span']} "
          f"SI1b={r['SI1b_rowsums2mod4']} SI2={r['SI2_atoms_pure']} "
          f"types={r['atom_types']}", flush=True)

exc = [11, 17, 41, 59, 83]
QSh = [q for q in QS if q in res]
dim0 = [q for q in QSh if res[q]['dim_ker_B'] == 0]
res['ALL_PASS'] = {
    'SI_at_exceptions': all(res[q]['SI0_Bmatvec'] and res[q]['SI1_span']
                            and res[q]['SI1b_rowsums2mod4'] for q in exc),
    'SI_absent_at_dim0': all(not res[q]['SI0_Bmatvec'] for q in dim0),
    'SI2_purity_at_exceptions': all(res[q]['SI2_atoms_pure'] for q in exc),
    'SI_iff_dim_all': all(res[q]['SI0_Bmatvec'] == (res[q]['dim_ker_B'] > 0)
                          for q in QSh),
    'dim0_primes': dim0,
}
print('ALL_PASS:', json.dumps(res['ALL_PASS']))
out = 'outputs/sector_ind_check_v2.json'
json.dump(res, open(out, 'w'), indent=1)
print('->', out)
