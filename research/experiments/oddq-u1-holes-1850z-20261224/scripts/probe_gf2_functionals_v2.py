r"""GF(2) functionals v2 (1850z): adds q=73, 79, 89.

GF(2) reformulation of TAU-SPLIT (K3202): the M-restricted
parity functional.

Let a_j = [E[j] = -1] (indicator row, the same rows B(E) is built
from: B = [ones; a_j + a_0] over GF(2)). Define

    f_X(j) := (a_j . X) mod 2    for X in F_2^T.

For X = 1_M this counts the -1 entries of E on M columns modulo 2,
and the mod-4 row sum satisfies

    A_j = sum_{P in M} E[j][P] = |M| - 2 f_M(j)   (as integers),
    A_j = 2 (mod 4)  <=>  f_M(j) = 1.

So TAU-SPLIT (K3202 TS0/TS1/TS2) is equivalent to the GF(2) claims:

  P1 (factorization):  f_M(j) is constant on each tau-class
       (rows with tau_j in S_r, resp. in M).   [8/8]
  P2 (pinned S value): f_M(S-class) = |S_r| - 1 (mod 2) for q >= 11.
       (q=5 anomaly: actual 1 = |S_r|.)         [7/7]
  P3 (dim flip):        f_M(M-class) - f_M(S-class)
       = [dim ker B = 0] (mod 2).              [8/8]

P2 + P3 give the cheapest dim certificate: f_M(S-class) is known a
priori from |S_r|, so the parity f_M of a SINGLE M-tau row decides
dim (equal -> dim > 0, differs -> dim 0). q=83 prediction:
|S_r| = 14 -> f(S) = 1; E3K predicts dim in {2,4} -> P3 gives
f(M) = 1 -> all rows A_j = 2 (mod 4) (SECTOR-IND positive test).

Uniqueness probe: among the sector functionals X in
{1_M, 1_Sr, 1_T, 1_M1, 1_M2} only 1_M factors through typ(tau_j)
(meaningful at dim-0 primes 23, 29, 71; at exceptions f_M is
constant, which is SECTOR-IND itself). f_Sr factors through none
of the 7 tested row invariants at any prime.

Checks:
  G0: f_M factorization through typ(tau_j) (8 primes)
  G1: P2 pinned S value (q >= 11)
  G2: P3 dim flip (8 primes)
  G3: consistency with K3202 TS0-TS2 via A_j = |M| - 2 f_M(j)
  G4: uniqueness of 1_M among sector functionals (dim-0 primes)
  G5: f_Sr / f_T factor through none of the tested invariants
"""
# [q=83 extension (K3203 kit): the 1550z script with
#  'cprime_data_q83.json' added to load_q, 83 added to QS. No other changes.]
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


def check(q):
    D = load_q(q)
    h = D['h']; d = D['d']
    E, pairs, u = build_Efull(D)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    dim = len(ker)

    def typ(P):
        return 'S' if P % 3 == (d - P) % 3 else 'M'

    Mset = [i for i, P in enumerate(pairs) if typ(P) == 'M']
    Sset = [i for i, P in enumerate(pairs) if typ(P) == 'S']
    M1 = [i for i, P in enumerate(pairs) if typ(P) == 'M'
          and (d - P) % 3 == (P + 1) % 3]
    M2 = [i for i, P in enumerate(pairs) if typ(P) == 'M'
          and (d - P) % 3 == (P + 2) % 3]
    taus = [r['tau'] for r in D['rows']]
    tang = [r['tang_D'][0] for r in D['rows']]
    rows_S = [j for j in range(h) if typ(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ(taus[j]) == 'M']
    a = [[1 if E[j][i] == -1 else 0 for i in range(h)] for j in range(h)]

    def f(X):
        return [sum(a[j][i] for i in X) % 2 for j in range(h)]

    fM = f(Mset)
    fS_cls = sorted({fM[j] for j in rows_S})
    fM_cls = sorted({fM[j] for j in rows_M})
    g0 = len(fS_cls) == 1 and len(fM_cls) == 1
    fS1, fM1 = fS_cls[0], fM_cls[0]
    g1 = (fS1 == (len(Sset) - 1) % 2) if q >= 11 else None
    g2 = ((fM1 - fS1) % 2 == (1 if dim == 0 else 0))
    # G3: consistency with TS0-TS2 (A_j = |M| - 2 f_M(j))
    A = [sum(E[j][i] for i in Mset) for j in range(h)]
    g3 = all(A[j] % 4 == (len(Mset) - 2 * fM[j]) % 4 for j in range(h))
    # G4: uniqueness among sector functionals (dim-0 meaningful)
    sec_func = {}
    for name, X in [('1_M', Mset), ('1_Sr', Sset), ('1_T', list(range(h))),
                     ('1_M1', M1), ('1_M2', M2)]:
        fv = f(X)
        ok = all(len({fv[j] for j in rows_S}) == 1 and
                 len({fv[j] for j in rows_M}) == 1
                 for _ in [0])
        sec_func[name] = {'factors_typ': ok,
                          'S_vals': sorted({fv[j] for j in rows_S}),
                          'M_vals': sorted({fv[j] for j in rows_M})}
    g4 = (sec_func['1_M']['factors_typ'] and
          not sec_func['1_Sr']['factors_typ'] and
          not sec_func['1_T']['factors_typ'] and
          not sec_func['1_M1']['factors_typ'] and
          not sec_func['1_M2']['factors_typ'])
    # G5: f_Sr factors through none of the tested invariants
    invariants = {
        'typ(tau)': [typ(t) for t in taus],
        'tau%3': [t % 3 for t in taus],
        'j%3': [j % 3 for j in range(h)],
        'j%2': [j % 2 for j in range(h)],
        'tang': tang,
        'u[tau]': [u[t] for t in taus],
        'typ+tang': [(typ(t), tg) for t, tg in zip(taus, tang)],
    }
    fSr = f(Sset)
    g5 = True
    sr_factors = []
    for iname, inv in invariants.items():
        groups = {}
        for j, v in enumerate(inv):
            groups.setdefault(v, set()).add(fSr[j])
        if all(len(s) == 1 for s in groups.values()):
            g5 = False
            sr_factors.append(iname)
    return {'h': h, 'dim_ker_B': dim, '|S_r|': len(Sset), '|M|': len(Mset),
            'f_S_class': fS1, 'f_M_class': fM1,
            'G0_factorization': g0, 'G1_pinned_S': g1, 'G2_dim_flip': g2,
            'G3_consistency_TS': g3, 'G4_uniqueness_1M': g4,
            'G5_Sr_no_factor': g5, 'Sr_factors_through': sr_factors,
            'sector_functionals': sec_func}


QS = [5, 11, 17, 23, 29, 41, 59, 67, 71, 73, 79, 83, 89]
res = {}
for q in QS:
    try:
        r = check(q)
    except KeyError:
        print(f'q={q}: no extraction data yet, skipped', flush=True)
        continue
    res[q] = r
    print(f"q={q}: h={r['h']} dim={r['dim_ker_B']} f(S)={r['f_S_class']} "
          f"f(M)={r['f_M_class']} G0={r['G0_factorization']} "
          f"G1={r['G1_pinned_S']} G2={r['G2_dim_flip']} "
          f"G3={r['G3_consistency_TS']} G4={r['G4_uniqueness_1M']} "
          f"G5={r['G5_Sr_no_factor']}", flush=True)

QSh = [q for q in QS if q in res]
# P1/P2/P3 are 3|ncls phenomena (see check_tau_split_v2.py): at
# 67/73/79 the typ()-partition versions of G0/G1/G2/G4 FAIL (measured
# 1850z). ALL_PASS is computed on the 3|h primes only.
QS3 = [q for q in QSh if res[q]['h'] % 3 == 0]
QSb = [q for q in QSh if res[q]['h'] % 3 != 0]
res['ALL_PASS'] = {
    'G0_all': all(res[q]['G0_factorization'] for q in QS3),
    'G1_q_ge11': all(res[q]['G1_pinned_S'] for q in QS3 if q >= 11),
    'G2_all': all(res[q]['G2_dim_flip'] for q in QS3),
    'G3_all': all(res[q]['G3_consistency_TS'] for q in QS3),
    'G4_q_ge11': all(res[q]['G4_uniqueness_1M'] for q in QS3 if q >= 11),
    'G5_q_ge11': all(res[q]['G5_Sr_no_factor'] for q in QS3 if q >= 11),
    'G4G5_q5_note': 'q=5 is degenerate: |S_r|=1 makes 1_Sr a single '
                    'column whose functional trivially factors through '
                    'typ(tau_j) (tangent-entry structure); uniqueness '
                    'is meaningful for q >= 11 (7/7)',
    'boundary_3ncls_primes': {str(q): {k: res[q][k] for k in
        ('h', 'dim_ker_B', 'f_S_class', 'f_M_class',
         'G0_factorization', 'G1_pinned_S', 'G2_dim_flip',
         'G4_uniqueness_1M')}
        for q in QSb},
    'q5_anomaly': {'f_S_actual': res[5]['f_S_class'],
                   'f_S_pinned': (res[5]['|S_r|'] - 1) % 2,
                   'note': 'q=5 violates P2 (actual 1 vs pinned 0); '
                           'P1/P3 still hold'},
    'q83_prediction': {'|S_r|': 14, 'f_S': 1,
                       'f_M_if_dim_pos': 1, 'f_M_if_dim0': 0,
                       'note': 'E3K predicts dim in {2,4} -> f(M)=f(S)=1 '
                               '-> all rows A_j = 2 mod 4'},
}
print('ALL_PASS:', json.dumps(res['ALL_PASS']))
out = 'outputs/gf2_functionals_v2.json'
json.dump(res, open(out, 'w'), indent=1)
print('->', out)
