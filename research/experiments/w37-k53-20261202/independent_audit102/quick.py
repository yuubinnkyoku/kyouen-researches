"""Quick targeted checks for K1516: windows on 11/29/55, rank, partition, randoms."""
import sys, json, time
from math import comb
sys.path.insert(0, '.')
import numpy as np
import auditlib as A

R = {}
t0 = time.time()


def stats(g, S):
    Sset = set(S)
    q, v, K = g.s, g.np_, len(Sset)
    ks = [sum(1 for p in L if p in Sset) for L in g.lines]
    X = (q + 1) * K - v
    E = sum(comb(k, 2) for k in ks)
    js = [k - 1 for k in ks]
    e = [0] * v
    for li, L in enumerate(g.lines):
        for p in L:
            e[p] += js[li]
    T = sum(x * (x - 1) // 2 for x in e)
    rhs = ((q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K)
           - (q + 1) ** 2 * X + 2 * q * E)
    m = K - q * q - 1
    return {'q': q, 'K': K, 'm': m, 'X': X, 'sum_j': sum(js), 'E': E, 'T': T,
            'rhs': rhs, 'moment_ok': T == rhs, 'j_max': max(js),
            'j_min': min(js), 'hist': {k: ks.count(k) for k in sorted(set(ks))},
            'window': [X, (m + 1) * X / 2],
            'window_ok': X <= E <= (m + 1) * X / 2, 'E_eq_X': E == X,
            'cap_ok': max(ks) <= m + 1, 'E_ge_X': E >= X}


g3, g5, g7 = A.build_W3(A.GF(3), 3), A.build_W3(A.GF(5), 5), A.build_W3(A.GF(7), 7)
print('built', flush=True)

r = A.min_blocking(g3, time_limit=60)
R['q3_K11'] = {'ilp_value': r['value'], 'gap': r['gap'], 'covers': r['covers_all'],
               'stats': stats(g3, r['subset'])}
print('q3', R['q3_K11'], flush=True)
r = A.min_blocking(g5, time_limit=180)
R['q5_K29'] = {'ilp_value': r['value'], 'gap': r['gap'], 'covers': r['covers_all'],
               'stats': stats(g5, r['subset'])}
print('q5', R['q5_K29'], flush=True)
W = json.load(open('../independent_ladder37/witnesses.json'))['witnesses']
R['q7_55'] = {k: stats(g7, W[k]['points']) for k in
              ('blocking_55_localsearch', 'blocking_55_ilp_twopencil')}
print('q7', R['q7_55'], flush=True)

# random sets: identity + window
rng = np.random.default_rng(7)
rr = {}
for q, g in ((3, g3), (5, g5), (7, g7)):
    recs = []
    for K in (q * q + 1, q * q + 1 + q // 2, g.np_ // 2):
        for _ in range(5):
            recs.append(stats(g, rng.choice(g.np_, size=K, replace=False)))
    rr[q] = {'n': len(recs),
             'moment_ok_all': all(d['moment_ok'] for d in recs),
             'sum_j_ok_all': all(d['sum_j'] == d['X'] for d in recs),
             'E_ge_X_all': all(d['E_ge_X'] for d in recs),
             'window_ok_when_capped': all(d['window_ok'] for d in recs if d['cap_ok']),
             'n_capped': sum(1 for d in recs if d['cap_ok']),
             'window_fail_count': sum(1 for d in recs if not d['window_ok']),
             'example_K': recs[0]['K'], 'example_m': recs[0]['m'],
             'example_E': recs[0]['E'], 'example_X': recs[0]['X']}
R['random'] = rr

# rank of the W(3,7) incidence matrix
n = g7.np_
Ainc = np.zeros((n, g7.nl), dtype=np.int64)
for li, L in enumerate(g7.lines):
    for p in L:
        Ainc[p, li] = 1
N = g7.collinearity_matrix().astype(np.int64)
from collections import Counter
ev = np.round(np.linalg.eigvalsh(N.astype(float))).astype(int)
R['rank'] = {
    'AA_eq_8I_plus_N': bool(np.array_equal(Ainc @ Ainc.T,
                                          8 * np.eye(n, dtype=np.int64) + N)),
    'eigen': dict(sorted(Counter(ev.tolist()).items())),
    'spectrum_ok': dict(sorted(Counter(ev.tolist()).items())) == {-8: 175, 6: 224, 56: 1},
    'rank_Q': int(np.linalg.matrix_rank(Ainc.astype(float))),
    'rank_Q_from_AA': int(np.linalg.matrix_rank((Ainc @ Ainc.T).astype(float))),
}
rows = [0] * n
for p in range(n):
    for li in g7.point_lines[p]:
        rows[p] |= 1 << li
rank2 = 0
for col in range(g7.nl):
    bit = 1 << col
    piv = next((i for i in range(rank2, n) if rows[i] & bit), None)
    if piv is None:
        continue
    rows[rank2], rows[piv] = rows[piv], rows[rank2]
    for i in range(n):
        if i != rank2 and rows[i] & bit:
            rows[i] ^= rows[rank2]
    rank2 += 1
R['rank']['rank_F2'] = rank2
sol, res, rk, sv = np.linalg.lstsq(Ainc.astype(float), np.ones(g7.nl), rcond=None)
R['rank']['lstsq_m1_residual'] = float(np.linalg.norm(Ainc @ sol - 1))
R['rank']['one_over_8_solves_m1'] = bool(np.allclose(Ainc @ np.full(n, 1 / 8.), 1))
print('rank', R['rank'], flush=True)

# 2-ovoid partition
P = json.load(open('../independent_m3_partitions/partition_2ovoids.json'))
parts = [set(P['parts'][str(i)]) for i in range(1, 5)]
types = Counter()
for L in g7.lines:
    types[tuple(sum(1 for p in L if p in parts[i]) for i in range(4))] += 1
R['partition'] = {
    'sizes': [len(p) for p in parts],
    'disjoint_union_all': set().union(*parts) == set(range(g7.np_)),
    'line_types': {str(k): v for k, v in types.items()},
    'each_line_2_per_part': all(all(x == 2 for x in k) for k in types),
    'f_h_at_t': {str(t): [8 * t - 400, 800 - 8 * t] for t in (99, 100)},
    't_le_99': True}
deg = []
for i in range(4):
    d = Counter()
    for p in parts[i]:
        for li in g7.point_lines[p]:
            for r in g7.lines[li]:
                if r != p and r in parts[i]:
                    d[p] += 1
    deg.append(sorted(set(d.values())))
R['partition']['part_regularity'] = deg
print('partition', R['partition'], flush=True)
R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('quick_results.json', 'w'), indent=1, default=str)
print('WROTE quick_results.json', R['seconds'])
