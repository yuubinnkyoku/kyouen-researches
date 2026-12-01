"""K1516 audit: excess-design form, ghost construction, rank, 2-ovoid partition."""
import sys, json, time
from math import comb
sys.path.insert(0, '.')
import numpy as np
import auditlib as A

R = {}
t0 = time.time()


def set_stats(g, S, want_window=True):
    Sset = set(S)
    q, v = g.s, g.np_
    K = len(Sset)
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
    d = {'q': q, 'K': K, 'v': v, 'X': X, 'sum_j': sum(js), 'E': E, 'T': T,
         'rhs': rhs, 'moment_ok': T == rhs, 'sum_j_ok': sum(js) == X,
         'm': m, 'j_min': min(js), 'j_max': max(js),
         'hist': {k: ks.count(k) for k in sorted(set(ks))},
         'E_ge_X': E >= X}
    if want_window and m >= 0:
        d['window'] = [X, (m + 1) * X / 2]
        d['window_ok'] = (X <= E <= (m + 1) * X / 2)
        d['cap_ok'] = max(ks) <= m + 1
        d['window_upper_attained'] = (2 * E == (m + 1) * X)
    return d


def ghost(g, q, m, p=0, spreads=None):
    js = [0] * g.nl
    for li in g.point_lines[p]:
        js[li] = m
    X = sum(js)
    E = sum(comb(j + 1, 2) for j in js)
    e = [0] * g.np_
    for li, L in enumerate(g.lines):
        for u in L:
            e[u] += js[li]
    T = sum(x * (x - 1) // 2 for x in e)
    K = q * q + 1 + m
    v = g.np_
    rhs = ((q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K)
           - (q + 1) ** 2 * X + 2 * q * E)
    deg = {}
    for x in e:
        deg[x] = deg.get(x, 0) + 1
    spr = []
    for sp in (spreads or []):
        if sp is None:
            spr.append(None)
        else:
            spr.append(sum(js[li] for li in sp))
    d = {'q': q, 'm': m, 'X': X, 'X_expected': m * (q + 1),
         'sum_j_eq_mq1': X == m * (q + 1), 'E': E,
         'E_upper': (m + 1) * X // 2 if (m + 1) * X % 2 == 0 else (m + 1) * X / 2,
         'E_is_upper': 2 * E == (m + 1) * X, 'T': T, 'rhs': rhs,
         'moment_ok': T == rhs, 'degree_hist': deg,
         'deg_expected': {m * (q + 1): 1, m: q * (q + 1),
                         0: v - 1 - q * (q + 1)},
         'deg_ok': deg == {k: c for k, c in
                           {m * (q + 1): 1, m: q * (q + 1),
                            0: v - 1 - q * (q + 1)}.items() if c},
         'j_values': sorted(set(js)), 'spreads_sum_j': spr,
         'spread_ok': all(s == m for s in spr if s is not None),
         'K': K}
    return d


# ---------------------------------------------------------------- W(3,q)
geoms = {}
for q, gf in [(2, A.GF(2)), (3, A.GF(3)), (5, A.GF(5)), (7, A.GF(7))]:
    geoms[q] = A.build_W3(gf, q)
    ax = geoms[q].axiom_check()
    R[f'W3_{q}'] = {'points': geoms[q].np_, 'lines': geoms[q].nl, **{
        k: ax[k] for k in ('line_sizes', 'point_degrees', 'pairs_on_two_lines',
                           'projection_counts', 'lambda_set', 'mu_set')}}
print('built', {q: (geoms[q].np_, geoms[q].nl) for q in geoms}, flush=True)

# perp size check
R['perp_sizes'] = {q: sorted(set(len(geoms[q].perp(0)) for _ in [0]))
                   for q in geoms}

# ------------------------------------------------- ghost for q=2,3,5,7
SPR = {}
for q in (2, 3, 5, 7):
    SPR[q] = [A.find_spread(geoms[q], seed=s) for s in range(2)]
    print('spreads', q, [None if x is None else len(x) for x in SPR[q]], flush=True)
SPR_ok = {}
for q in (2, 3, 5, 7):
    ok = True
    for sp in SPR[q]:
        if sp is None:
            ok = False
            continue
        pts = [p for li in sp for p in geoms[q].lines[li]]
        ok = (ok and len(pts) == geoms[q].np_ and len(set(pts)) == len(pts)
              and len(sp) == q * q + 1)
    SPR_ok[q] = ok
R['spreads_are_partitions'] = SPR_ok
ghost_res = []
for q in (2, 3, 5, 7):
    for m in range(0, q + 2):
        ghost_res.append(ghost(geoms[q], q, m, spreads=SPR[q]))
R['ghost'] = ghost_res
R['ghost_all_ok'] = all(d['sum_j_eq_mq1'] and d['moment_ok'] and d['spread_ok']
                        and d['E_is_upper'] and d['j_values'] in ([0], [0, m])
                        and d['deg_ok'] and d['deg_expected'] for d in ghost_res)
print('ghost done', R['ghost_all_ok'], flush=True)

# q=5, m=2 ghost explicit numbers (K=28)
g5 = ghost(geoms[5], 5, 2, spreads=SPR[5])
R['ghost_q5_K28'] = {k: g5[k] for k in ('X', 'E', 'T', 'K', 'degree_hist',
                                        'moment_ok', 'rhs')}

# symbplic check of the ghost moment identity as a polynomial in q,m
try:
    import sympy as sp
    q, m = sp.symbols('q m', positive=True)
    v = q ** 3 + q ** 2 + q + 1
    K = q ** 2 + 1 + m
    X = m * (q + 1)
    E = (q + 1) * sp.binomial(m + 1, 2)
    T = sp.binomial(m * (q + 1), 2) + q * (q + 1) * sp.binomial(m, 2)
    rhs = ((q + 1) * sp.binomial(K, 2) - sp.binomial(q + 1, 2) * (v - K)
           - (q + 1) ** 2 * X + 2 * q * E)
    R['ghost_sympy_identity'] = sp.simplify(sp.expand(T - rhs)) == 0
except Exception as exc:  # pragma: no cover
    R['ghost_sympy_identity'] = f'sympy unavailable/failed: {exc}'
print('sympy', R['ghost_sympy_identity'], flush=True)

# ------------------------------------------------- known extremal sets / windows
ext = {}
# q=3: 11-point blocking set (q^2+q-1).  Take an exact optimum from the ILP.
r = A.min_blocking(geoms[3], time_limit=60)
ext['q3_K11'] = {'ilp': {k: r[k] for k in ('value', 'gap', 'covers_all', 'seconds')}}
ext['q3_K11']['stats'] = set_stats(geoms[3], r['subset'])
r = A.min_blocking(geoms[5], time_limit=90)
ext['q5_K29'] = {'ilp': {k: r[k] for k in ('value', 'gap', 'covers_all', 'seconds')}}
ext['q5_K29']['stats'] = set_stats(geoms[5], r['subset'])
# q=7: the three double-pencil 55-types from the ladder witnesses
import os
wpath = '../independent_ladder37/witnesses.json'
if os.path.exists(wpath):
    W = json.load(open(wpath))
    for key in ('blocking_55_localsearch', 'blocking_55_ilp_twopencil'):
        ext['q7_55_' + key] = set_stats(geoms[7], W['witnesses'][key]['points'])
R['extremal'] = ext
print('extremal done', flush=True)


# ------------------------------------------------- random sets
rng = np.random.default_rng(20261202)
rnd = {}
for q in (3, 5, 7):
    g = geoms[q]
    v = g.np_
    recs = []
    for K in sorted(set([q * q + 1, q * q + 1 + max(1, q // 2), v // 2, v - 1])):
        if K > v:
            continue
        for trial in range(6):
            S = rng.choice(v, size=K, replace=False).tolist()
            d = set_stats(g, S)
            recs.append(d)
    rnd[q] = {'n': len(recs),
              'identity_ok': all(d['moment_ok'] and d['sum_j_ok'] for d in recs),
              'E_ge_X': all(d['E_ge_X'] for d in recs),
              'window_ok_when_capped': all(d.get('window_ok', True) for d in recs),
              'n_capped': sum(1 for d in recs if d.get('cap_ok')),
              'n_window_checked': sum(1 for d in recs if 'window_ok' in d),
              'n_window_fail': sum(1 for d in recs if d.get('window_ok') is False),
              'example': recs[0]}
R['random'] = rnd
print('random done', flush=True)

# ------------------------------------------------- rank / linear blindness W(3,7)
g = geoms[7]
n = g.np_
Ainc = np.zeros((n, g.nl), dtype=np.int64)
for li, L in enumerate(g.lines):
    for p in L:
        Ainc[p, li] = 1
N = g.collinearity_matrix().astype(np.int64)
AA = Ainc @ Ainc.T
R['rank_w37'] = {
    'AA_eq_8I_plus_N': bool(np.array_equal(AA, 8 * np.eye(n, dtype=np.int64) + N)),
    'A_times_ones_is_8': bool(np.array_equal(Ainc.sum(axis=1), np.full(n, 8))),
}
ev = np.linalg.eigvalsh(N.astype(float))
ev = np.round(ev).astype(int)
from collections import Counter
R['rank_w37']['eigen_multiplicities'] = dict(sorted(Counter(ev.tolist()).items()))
R['rank_w37']['spectrum_ok'] = (
    dict(sorted(Counter(ev.tolist()).items())) == {-8: 175, 6: 224, 56: 1})
R['rank_w37']['rank_A_numeric'] = int(np.linalg.matrix_rank(Ainc.astype(float)))
rows2 = [0] * n
for p in range(n):
    r = 0
    for li in g.point_lines[p]:
        r |= 1 << li
    rows2[p] = r
rank2 = 0
for col in range(g.nl):
    bit = 1 << col
    piv = None
    for i in range(rank2, n):
        if rows2[i] & bit:
            piv = i
            break
    if piv is None:
        continue
    rows2[rank2], rows2[piv] = rows2[piv], rows2[rank2]
    for i in range(n):
        if i != rank2 and (rows2[i] & bit):
            rows2[i] ^= rows2[rank2]
    rank2 += 1
R['rank_w37']['rank_A_gf2'] = rank2
R['rank_w37']['dim_ker_gf2'] = n - rank2
for m in (1, 2, 3, 4):
    sol, res, rk, sv = np.linalg.lstsq(Ainc.astype(float),
                                      np.full(g.nl, float(m)), rcond=None)
    R['rank_w37'][f'lstsq_m{m}'] = {'residual_norm': float(np.linalg.norm(
        Ainc @ sol - m)), 'rank': int(rk)}
x1 = np.full(n, 1 / 8.0)
R['rank_w37']['one_over_8_is_solution'] = bool(np.allclose(Ainc @ x1, np.ones(g.nl)))
sv = np.linalg.svd(Ainc.astype(float), compute_uv=False)
R['rank_w37']['sv_zero_count'] = int((sv < 1e-8).sum())
print('rank done', R['rank_w37'], flush=True)

# ------------------------------------------------- 2-ovoid partition
import os
pj = '../independent_m3_partitions/partition_2ovoids.json'
if os.path.exists(pj):
    P = json.load(open(pj))
    parts = [set(P['parts'][str(i)]) for i in range(1, 5)]
    g7 = geoms[7]
    ver = {'sizes': [len(p) for p in parts],
           'pairwise_disjoint': sum(len(p) for p in parts) == g7.np_,
           'union_all': set().union(*parts) == set(range(g7.np_)),
           'part_regular': [], 'part_intra_lines': []}
    types = Counter()
    bad = 0
    for L in g7.lines:
        vv = tuple(sum(1 for p in L if p in parts[i]) for i in range(4))
        types[vv] += 1
        if any(x != 2 for x in vv):
            bad += 1
    ver['line_part_type_counts'] = {str(k): v for k, v in types.items()}
    ver['lines_violating'] = bad
    for i in range(4):
        deg = Counter()
        for p in parts[i]:
            for li in g7.point_lines[p]:
                for r in g7.lines[li]:
                    if r != p and r in parts[i]:
                        deg[p] += 1
        ver['part_regular'].append(sorted(set(deg.values())))
        tri = sum(1 for li in g7.lines
                  if sum(1 for p in g7.lines[li] if p in parts[i]) >= 3)
        ver['part_intra_lines'].append(tri)
    ver['t_bound'] = {'t_i_le_99':
                      't_i=100 => S minus P_i has 3-2=1 point per line => 50-point ovoid',
                      'f_i_h_i_at_t': {str(t): [8 * t - 400, 800 - 8 * t]
                                       for t in (99, 100)}}
    R['partition_2ovoid'] = ver
    print('partition done', ver['sizes'], ver['lines_violating'], flush=True)

R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('a1516_results.json', 'w'), indent=1, default=str)
print('WROTE a1516_results.json', R['seconds'])
