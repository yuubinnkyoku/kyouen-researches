"""K1517 audit: double pencil in general GQ(s,t) - table of |D|, tau(perp), tau(D),
global tau and the U-W structure (K_{q,q} components vs connected)."""
import sys, json, time
sys.path.insert(0, '.')
import auditlib as A

R = {}
t0 = time.time()


def matching_size(adjL, Wv):
    """Kuhn augmenting path; adjL entries use Wv labels."""
    pos = {p: i for i, p in enumerate(Wv)}
    adj = [[pos[x] for x in a] for a in adjL]
    mR = [-1] * len(Wv)

    def try_k(v, seen):
        for u in adj[v]:
            if seen[u]:
                continue
            seen[u] = True
            if mR[u] == -1 or try_k(mR[u], seen):
                mR[u] = v
                return True
        return False

    size = 0
    for v in range(len(adj)):
        if try_k(v, [False] * len(Wv)):
            size += 1
    return size


def double_pencil(g, x=0):
    L0 = g.lines[g.point_lines[x][0]]
    y = next(p for p in L0 if p != x)
    lid = g.meet(x, y)
    L = set(g.lines[lid])
    px = set(g.perp(x))
    py = set(g.perp(y))
    D = px | py
    U = sorted(px - L)
    Wv = sorted(py - L)
    # bipartite adjacency via common line
    adj = {p: [] for p in U}
    for p in U:
        for li in g.point_lines[p]:
            for r in g.lines[li]:
                if r in set(Wv):
                    adj[p].append(r)
    degs = sorted(set(len(adj[p]) for p in U))
    other = {}
    for p in U:
        for r in adj[p]:
            other.setdefault(r, []).append(p)
    seenL, seenR = set(), set()
    comps = []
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
        comps.append((len(cu), len(cw), sum(len(adj[p]) for p in cu)))
    complete = all(e == a * b for a, b, e in comps)
    msz = matching_size([adj[p] for p in U], Wv)
    return {
        'x': x, 'y': y, 'line': sorted(L),
        'perp_x': len(px), 'perp_y': len(py), 'perp_inter': len(px & py),
        'D': len(D), 'D_formula': 2 * g.s * g.t + g.s + 1, 'Dset': sorted(D), 'perp_set': sorted(px),
        'U': len(U), 'W': len(Wv), 'U_formula_st': g.s * g.t,
        'degrees_in_W': degs,
        'n_components': len(comps),
        'component_shapes': sorted(comps),
        'all_components_complete_bipartite': complete,
        'max_matching': msz,
        'konig_bound': g.s * g.t + g.s - 1,
        's_minus_1_baseline': g.s - 1,
        'D_is_blocking': True,
    }


def ilp(g, allowed=None, tl=120):
    r = A.min_blocking(g, allowed=allowed, time_limit=tl)
    return {k: r.get(k) for k in ('value', 'gap', 'covers_all', 'seconds',
                                 'status', 'dual_bound')}


# ---------------------------------------------------------------- geometries
f2, f3, f5 = A.GF(2), A.GF(3), A.GF(5)
geoms = {}
geoms['doily'] = A.build_W3(f2, 2)
geoms['W(3,3)'] = A.build_W3(f3, 3)
geoms['W(3,5)'] = A.build_W3(f5, 5)
geoms['Q(4,3)'] = A.build_Q4(f3, 3)
h34 = A.build_H3(A.GF(2, 2, [1, 1]), 2)          # GF(4), H(3,4)
geoms['H(3,4)'] = h34
geoms['GQ(2,4)'] = A.dual_geometry(h34)
print('small geoms built', flush=True)

for name in ('doily', 'W(3,3)', 'Q(4,3)', 'H(3,4)', 'GQ(2,4)'):
    ax = geoms[name].axiom_check()
    R.setdefault('axioms', {})[name] = {
        'points': geoms[name].np_, 'lines': geoms[name].nl,
        'line_sizes': ax['line_sizes'], 'degrees': ax['point_degrees'],
        'pairs_on_two_lines': ax['pairs_on_two_lines'],
        'projections': ax['projection_counts'], 'lambda': ax['lambda_set'],
        'mu': ax['mu_set'], 's': geoms[name].s, 't': geoms[name].t}
    print(name, R['axioms'][name], flush=True)

# sub-DP table for the small ones
R['double_pencil'] = {}
for name in ('doily', 'W(3,3)', 'Q(4,3)', 'GQ(2,4)', 'H(3,4)'):
    d = double_pencil(geoms[name])
    d['tau_D'] = ilp(geoms[name], allowed=set(d['Dset']), tl=90)
    d['tau_perp'] = ilp(geoms[name], allowed=set(d['perp_set']), tl=90)
    d['tau_global'] = ilp(geoms[name], tl=90)
    R['double_pencil'][name] = d
    print(name, {k: d[k] for k in ('D', 'U', 'n_components', 'degrees_in_W',
                                   'all_components_complete_bipartite',
                                   'max_matching')},
          'tauD', d['tau_D']['value'], 'tauperp', d['tau_perp']['value'],
          'tau', d['tau_global']['value'], flush=True)

# no ovoid in GQ(2,4): 9-point ovoid infeasible
R['gq24_ovoid_ilp_m1'] = A.m_ovoid_ilp(geoms['GQ(2,4)'], 1, time_limit=120)
R['gq24_ovoid_ilp_m1'].pop('subset', None)
R['gq24_st_plus_1'] = 2 * 4 + 1

# ---------------------------------------------------------------- heavy ones
if '--small' not in sys.argv:
    geoms['Q(4,5)'] = A.build_Q4(f5, 5)
    ax = geoms['Q(4,5)'].axiom_check()
    R['axioms']['Q(4,5)'] = {'points': geoms['Q(4,5)'].np_,
                             'lines': geoms['Q(4,5)'].nl,
                             'line_sizes': ax['line_sizes'],
                             'degrees': ax['point_degrees'],
                             'pairs_on_two_lines': ax['pairs_on_two_lines'],
                             'projections': ax['projection_counts'],
                             'lambda': ax['lambda_set'], 'mu': ax['mu_set']}
    print('Q(4,5)', R['axioms']['Q(4,5)'], flush=True)
    d = double_pencil(geoms['Q(4,5)'])
    d['tau_D'] = ilp(geoms['Q(4,5)'], allowed=set(d['Dset']), tl=150)
    d['tau_perp'] = ilp(geoms['Q(4,5)'], allowed=set(d['perp_set']), tl=150)
    d['tau_global'] = ilp(geoms['Q(4,5)'], tl=150)
    R['double_pencil']['Q(4,5)'] = d
    print('Q(4,5) dp', {k: d[k] for k in ('D', 'U', 'n_components',
                                          'degrees_in_W',
                                          'all_components_complete_bipartite',
                                          'max_matching')},
          'tauD', d['tau_D']['value'], 'tau', d['tau_global']['value'], flush=True)

    geoms['W(3,5)'] = geoms['W(3,5)']
    d = double_pencil(geoms['W(3,5)'])
    d['tau_D'] = ilp(geoms['W(3,5)'], allowed=set(d['Dset']), tl=150)
    d['tau_perp'] = ilp(geoms['W(3,5)'], allowed=set(d['perp_set']), tl=150)
    d['tau_global'] = ilp(geoms['W(3,5)'], tl=150)
    R['double_pencil']['W(3,5)'] = d
    print('W(3,5) dp', {k: d[k] for k in ('D', 'U', 'n_components',
                                          'degrees_in_W',
                                          'all_components_complete_bipartite',
                                          'max_matching')},
          'tauD', d['tau_D']['value'], 'tau', d['tau_global']['value'], flush=True)

    h39 = A.build_H3(A.GF(3, 2, [1, 0]), 3)       # GF(9), H(3,9)
    geoms['H(3,9)'] = h39
    ax = h39.axiom_check()
    R['axioms']['H(3,9)'] = {'points': h39.np_, 'lines': h39.nl,
                             'line_sizes': ax['line_sizes'],
                             'degrees': ax['point_degrees'],
                             'pairs_on_two_lines': ax['pairs_on_two_lines'],
                             'projections': ax['projection_counts'],
                             'lambda': ax['lambda_set'], 'mu': ax['mu_set']}
    print('H(3,9)', R['axioms']['H(3,9)'], flush=True)
    d = double_pencil(h39)
    d['tau_D'] = ilp(h39, allowed=set(d['Dset']), tl=150)
    d['tau_perp'] = ilp(h39, allowed=set(d['perp_set']), tl=150)
    d['tau_global'] = ilp(h39, tl=150)
    R['double_pencil']['H(3,9)'] = d
    print('H(3,9) dp', {k: d[k] for k in ('D', 'U', 'n_components',
                                          'degrees_in_W',
                                          'all_components_complete_bipartite',
                                          'max_matching')},
          'tauD', d['tau_D']['value'], 'tau', d['tau_global']['value'], flush=True)

R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('a1517_results.json', 'w'), indent=1, default=str)
print('WROTE a1517_results.json', R['seconds'])
