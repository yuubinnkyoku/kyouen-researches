"""Fast construction of the double-pencil extremal sets + rank + partition."""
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
            'hist': {k: ks.count(k) for k in sorted(set(ks))},
            'window': [X, (m + 1) * X / 2],
            'window_ok': X <= E <= (m + 1) * X / 2,
            'blocking': min(ks) >= 1, 'cap_ok': max(ks) <= m + 1}


def dp_min_set(g, x=0):
    """Explicit double-pencil optimum: baseline + one side of each K_{s,s}."""
    L0 = g.lines[g.point_lines[x][0]]
    y = next(p for p in L0 if p != x)
    L = set(g.lines[g.meet(x, y)])
    baseline = sorted(L - {x, y})
    px, py = set(g.perp(x)), set(g.perp(y))
    U, Wv = sorted(px - L), sorted(py - L)
    Wset = set(Wv)
    adj = {p: [r for li in g.point_lines[p] for r in g.lines[li] if r in Wset]
           for p in U}
    other = {}
    for p in U:
        for r in adj[p]:
            other.setdefault(r, []).append(p)
    seenL, seenR, comps = set(), set(), []
    for p0 in U:
        if p0 in seenL:
            continue
        cu, cw = [], []
        stack = [('L', p0)]
        seenL.add(p0)
        while stack:
            side, v = stack.pop()
            if side == 'L':
                cu.append(v)
                for r in adj[v]:
                    if r not in seenR:
                        seenR.add(r)
                        stack.append(('R', r))
            else:
                cw.append(v)
                for r in other.get(v, []):
                    if r not in seenL:
                        seenL.add(r)
                        stack.append(('L', r))
        comps.append((cu, cw))
    S = list(baseline)
    for cu, cw in comps:
        S += cu if len(cu) <= len(cw) else cw
    return S, {'n_components': len(comps),
               'shapes': sorted((len(a), len(b)) for a, b in comps),
               'complete': all(all(len(adj[p]) == len(b) for p in a)
                               for a, b in comps),
               'baseline': len(baseline),
               'matching_sum_min': sum(min(len(a), len(b)) for a, b in comps)}


for q in (3, 5, 7):
    g = A.build_W3(A.GF(q), q)
    S, d = dp_min_set(g)
    st = stats(g, S)
    R[f'q{q}'] = {'constructed': d, 'stats': st,
                  'size': len(S), 'predicted': q * q + q - 1}
    print(q, d, st, flush=True)

# rank + partition on W(3,7)
g7 = A.build_W3(A.GF(7), 7)
n = g7.np_
Ainc = np.zeros((n, g7.nl), dtype=np.int64)
for li, L in enumerate(g7.lines):
    for p in L:
        Ainc[p, li] = 1
N = g7.collinearity_matrix().astype(np.int64)
from collections import Counter
ev = np.round(np.linalg.eigvalsh(N.astype(float))).astype(int)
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
R['rank'] = {
    'AA_eq_8I_plus_N': bool(np.array_equal(Ainc @ Ainc.T,
                                          8 * np.eye(n, dtype=np.int64) + N)),
    'eigen': {str(k): v for k, v in sorted(Counter(ev.tolist()).items())},
    'spectrum_ok': dict(sorted(Counter(ev.tolist()).items())) == {-8: 175, 6: 224, 56: 1},
    'rank_Q': int(np.linalg.matrix_rank(Ainc.astype(float))),
    'rank_F2': rank2, 'dim_ker_Q': n - int(np.linalg.matrix_rank(Ainc.astype(float))),
    'one_over_8_solves_m1': bool(np.allclose(Ainc @ np.full(n, 1 / 8.), 1.0)),
    'A_1_eq_8': bool(np.array_equal(Ainc.sum(axis=1), np.full(n, 8)))}
print('rank', R['rank'], flush=True)

P = json.load(open('../independent_m3_partitions/partition_2ovoids.json'))
parts = [set(P['parts'][str(i)]) for i in range(1, 5)]
types = Counter()
for L in g7.lines:
    types[tuple(sum(1 for p in L if p in parts[i]) for i in range(4))] += 1
deg = []
tri = []
for i in range(4):
    d = Counter()
    for p in parts[i]:
        for li in g7.point_lines[p]:
            for r in g7.lines[li]:
                if r != p and r in parts[i]:
                    d[p] += 1
    deg.append(sorted(set(d.values())))
    tri.append(sum(1 for L in g7.lines if sum(1 for p in L if p in parts[i]) >= 3))
R['partition'] = {'sizes': [len(p) for p in parts],
                  'union_all': set().union(*parts) == set(range(g7.np_)),
                  'line_types': {str(k): v for k, v in types.items()},
                  'each_line_2_per_part': all(all(x == 2 for x in k) for k in types),
                  'part_degree': deg, 'part_internal_triples': tri,
                  'f_h_at_t': {str(t): [8 * t - 400, 800 - 8 * t] for t in (99, 100)}}
print('partition', R['partition'], flush=True)
R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('quick2_results.json', 'w'), indent=1, default=str)
print('WROTE quick2_results.json', R['seconds'])
