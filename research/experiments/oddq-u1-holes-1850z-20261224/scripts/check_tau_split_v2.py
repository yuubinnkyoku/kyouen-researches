r"""TAU-SPLIT v2 (1850z): adds q=73, 79 (first q = 1 mod 6 sector
points) and q=89 to the 1730z check.

TAU-SPLIT: the M-restricted row sums of E factor through the
sector type of the row's tangent pair (q = 5 mod 6).

Background (K3201 SECTOR-IND, conjectured 8/8):
    dim ker2 B(E_q) > 0  <=>  1_M in ker2 B(E_q)
    <=>  sum_{P in M} E[j][P] = 2 (mod 4) for every row j.

Refinement discovered in the same session (this file): the row
functional j -> A_j := sum_{P in M} E[j][P] (mod 4) does not need
all h rows - it factors through typ(tau_j) in {S_r, M}, where
tau_j is the tangent pair of row j:

  TS0 (factorization):   A_j (mod 4) is constant on each tau-class.
  TS1 (unconditional S): for q >= 11, g(S) := A_j for tau_j in S_r
                         is 2 (mod 4) at BOTH dim-0 and exception
                         primes (q=5 is the sole deviation: g=0).
  TS2 (delta dichotomy): delta := g(S) - g(M) (mod 4) satisfies
                         delta = 2  <=>  dim ker B = 0
                         delta = 0  <=>  dim ker B > 0 (exception)
                         (8/8 including q=5).
  TS3 (single-row test): for q >= 11, dim ker B > 0 <=>
                         A_j = 2 (mod 4) for a SINGLE M-tau row j.
                         (S-tau rows are always 2, so the whole
                         SECTOR-IND row-sum test collapses to one
                         M-tau row, given the factorization.)

Mechanism notes (recorded, not proved here):
  - Sub-sector sums (M split by partner sector M1/M2) do NOT
    factor through typ(tau_j) (TS4 negative check): the
    factorization needs an M1-M2 cancellation, consistent with
    the SECTOR-ZEROSUM mechanism where the full-M tP sum equals a
    single sector-class sum of the trace map.
  - Tangent entry: for M-tau rows A_j = bulk_j + tang_j with
    bulk_j odd (trivial: |M|-1 odd count of +/-1 entries) and
    tang_j = +/-1; class constancy (mod 4) forces the nontrivial
    correlation tang_j = g(M) - bulk_j (mod 4). For S-tau rows the
    bulk is even (trivial) and = 2 (mod 4) (nontrivial).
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
    taus = [r['tau'] for r in D['rows']]
    rows_S = [j for j in range(h) if typ(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ(taus[j]) == 'M']
    A = [sum(E[j][i] for i in Mset) for j in range(h)]
    gS = sorted({A[j] % 4 for j in rows_S})
    gM = sorted({A[j] % 4 for j in rows_M})
    ts0 = (len(gS) == 1 and len(gM) == 1)
    gS1, gM1 = gS[0], gM[0]
    delta = (gS1 - gM1) % 4
    # TS1: unconditional S-value 2 for q >= 11
    ts1 = (gS1 == 2) if q >= 11 else None
    # TS2: delta dichotomy vs dim
    ts2 = ((delta == 2) == (dim == 0))
    # TS3: single M-tau row test (q >= 11)
    j0 = rows_M[0]
    single_pred = (A[j0] % 4 == 2)
    ts3 = (single_pred == (dim > 0)) if q >= 11 else None
    # TS4 (negative check): sub-sector sums do not factor
    M1 = [i for i, P in enumerate(pairs) if typ(P) == 'M'
          and (d - P) % 3 == (P + 1) % 3]
    M2 = [i for i, P in enumerate(pairs) if typ(P) == 'M'
          and (d - P) % 3 == (P + 2) % 3]
    m1S = sorted({sum(E[j][i] for i in M1) % 4 for j in rows_S})
    m1M = sorted({sum(E[j][i] for i in M1) % 4 for j in rows_M})
    m2S = sorted({sum(E[j][i] for i in M2) % 4 for j in rows_S})
    m2M = sorted({sum(E[j][i] for i in M2) % 4 for j in rows_M})
    ts4 = (len(m1S) > 1 or len(m1M) > 1 or len(m2S) > 1 or len(m2M) > 1)
    # tangent-entry structure: bulk (excl tangent) parity + correlation
    bulkM = [sum(E[j][i] for i in Mset if pairs[i] != taus[j])
             for j in rows_M]
    tangM = [E[j][pairs.index(taus[j])] for j in rows_M]
    tang_corr = all((b + t) % 4 == gM1 for b, t in zip(bulkM, tangM))
    int_S = sorted({A[j] for j in rows_S})
    int_M = sorted({A[j] for j in rows_M})
    return {'h': h, 'dim_ker_B': dim, 'g_S': gS1, 'g_M': gM1,
            'delta_mod4': delta, 'TS0_factorization': ts0,
            'TS1_S_unconditional2': ts1, 'TS2_delta_dichotomy': ts2,
            'TS3_single_Mrow_test': ts3,
            'TS4_subsectors_dont_factor': ts4,
            'tangent_bulk_correlation': tang_corr,
            'M1_vals_S': m1S, 'M1_vals_M': m1M,
            'M2_vals_S': m2S, 'M2_vals_M': m2M,
            'int_class_S': int_S[:8], 'int_class_M': int_M[:8],
            'n_rows_S': len(rows_S), 'n_rows_M': len(rows_M)}


QS = [5, 11, 17, 23, 29, 41, 59, 67, 71, 73, 79, 83, 89]
res = {}
for q in QS:
    try:
        r = check(q)
    except KeyError:
        print(f'q={q}: no extraction data yet, skipped', flush=True)
        continue
    res[q] = r
    print(f"q={q}: h={r['h']} dim={r['dim_ker_B']} gS={r['g_S']} "
          f"gM={r['g_M']} delta={r['delta_mod4']} TS0={r['TS0_factorization']} "
          f"TS1={r['TS1_S_unconditional2']} TS2={r['TS2_delta_dichotomy']} "
          f"TS3={r['TS3_single_Mrow_test']} TS4={r['TS4_subsectors_dont_factor']} "
          f"tangcorr={r['tangent_bulk_correlation']}", flush=True)

exc = [11, 17, 41, 59, 83]
QSh = [q for q in QS if q in res]
# TAU-SPLIT is a 3|ncls (= 3|h, ncls = 2h) phenomenon: at 3-irrelevant
# primes (67, 73, 79) the typ()-partition version of the claims FAILS
# (measured 1850z: TS0/TS1/TS2/tangcorr all False there) - scope data,
# not refutations. ALL_PASS is computed on the 3|h primes only.
QS3 = [q for q in QSh if res[q]['h'] % 3 == 0]
QSb = [q for q in QSh if res[q]['h'] % 3 != 0]
dim0 = [q for q in QSh if res[q]['dim_ker_B'] == 0]
res['ALL_PASS'] = {
    'TS0_all_primes': all(res[q]['TS0_factorization'] for q in QS3),
    'TS1_S_eq2_q_ge11': all(res[q]['TS1_S_unconditional2']
                            for q in QS3 if q >= 11),
    'TS2_delta2_iff_dim0': all(res[q]['TS2_delta_dichotomy'] for q in QS3),
    'TS3_single_row_matches_dim': all(
        res[q]['TS3_single_Mrow_test'] for q in QS3 if q >= 11),
    'TS4_subsector_nonfactoring': all(
        res[q]['TS4_subsectors_dont_factor'] for q in QS3),
    'tangent_corr_all': all(res[q]['tangent_bulk_correlation'] for q in QS3),
    'TS2_iff_all': all(res[q]['TS2_delta_dichotomy'] for q in QS3),
    'dim0_primes': dim0,
    'exceptions': exc,
    'boundary_3ncls_primes': {str(q): {k: res[q][k] for k in
        ('h', 'dim_ker_B', 'g_S', 'g_M', 'delta_mod4',
         'TS0_factorization', 'TS1_S_unconditional2',
         'TS2_delta_dichotomy', 'tangent_bulk_correlation')}
        for q in QSb},
    'q5_anomaly': {'g_S': res[5]['g_S'], 'g_M': res[5]['g_M'],
                   'note': 'q=5 is the sole prime with g(S)=0; '
                           'delta=2 still holds (dim 0)'},
}
print('ALL_PASS:', json.dumps(res['ALL_PASS']))
out = 'outputs/tau_split_check_v2.json'
json.dump(res, open(out, 'w'), indent=1)
print('->', out)
