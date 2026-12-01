"""K1515 audit: the patched m-ovoid table by ILP at q=5 and q=7."""
import sys, json, time
sys.path.insert(0, '.')
import auditlib as A

R = {}
t0 = time.time()
f5, f7 = A.GF(5), A.GF(7)
g5 = A.build_W3(f5, 5)
g7 = A.build_W3(f7, 7)
R['boards'] = {5: {'points': g5.np_, 'lines': g5.nl},
               7: {'points': g7.np_, 'lines': g7.nl}}


def dfs_ovoid(g, node_limit=3_000_000):
    """Exact-cover search: a set meeting every line exactly once."""
    nodes = [0]
    cov = [0] * g.nl
    for p in range(g.np_):
        m = 0
        for li in g.point_lines[p]:
            m |= 1 << li
        cov[p] = m
    full = (1 << g.nl) - 1

    def rec(covered, chosen):
        if covered == full:
            return list(chosen)
        if nodes[0] > node_limit:
            return 'limit'
        nodes[0] += 1
        # pick an uncovered line with fewest available points
        best, bestc = None, None
        unc = full & ~covered
        lst = unc
        while lst:
            b = lst & -lst
            li = b.bit_length() - 1
            lst ^= b
            av = [p for p in g.lines[li] if cov[p] & covered == 0]
            if bestc is None or len(av) < len(bestc):
                best, bestc = li, av
                if len(av) <= 1:
                    break
        for p in bestc:
            r = rec(covered | cov[p], chosen + [p])
            if r is not None and r != 'limit':
                return r
        return None

    res = rec(0, [])
    return {'result': res if res != 'limit' else 'node limit', 'nodes': nodes[0]}


if '--ovoid-dfs' in sys.argv:
    R['ovoid_dfs_q5'] = dfs_ovoid(g5)
    print('dfs q5', R['ovoid_dfs_q5'], flush=True)
    R['ovoid_dfs_q7'] = dfs_ovoid(g7)
    print('dfs q7', R['ovoid_dfs_q7'], flush=True)

tests = [
    (5, g5, 1, 180), (5, g5, 2, 120), (5, g5, 3, 180), (5, g5, 4, 180),
    (5, g5, 5, 120),
    (7, g7, 1, 240), (7, g7, 2, 120), (7, g7, 7, 240),
]
R['movoid'] = []
for q, g, m, tl in tests:
    d = A.m_ovoid_ilp(g, m, time_limit=tl)
    d.pop('subset', None)
    d['q'] = q
    d['m'] = m
    d['size_expected'] = m * (q * q + 1)
    R['movoid'].append(d)
    print('m-ovoid', q, m, d['status'], d['message'], d.get('size'),
          d.get('line_histogram'), d.get('seconds'), flush=True)

# complement duality m <-> q+1-m (theory spot check on the feasible ones)
R['complement_note'] = ('complement of an m-ovoid is a (q+1-m)-ovoid; '
                        'hence m=7 (q=7) <=> m=1 (q=7), m=5 (q=5) <=> m=1 (q=5)')
R['trivial_bounds'] = {'q5_m_max': 6, 'q7_m_max': 8,
                       'q5_m7_possible': False}

R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('a1515_results.json', 'w'), indent=1, default=str)
print('WROTE a1515_results.json', R['seconds'])
