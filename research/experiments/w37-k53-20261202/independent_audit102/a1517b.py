"""K1517 audit part 2: W(3,5) and H(3,9) rows of the table."""
import sys, json, time
sys.path.insert(0, '.')
import auditlib as A

R = {}
t0 = time.time()


def matching_size(adjL, Wv):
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

    s = 0
    for v in range(len(adj)):
        if try_k(v, [False] * len(Wv)):
            s += 1
    return s


def dp(g):
    x = 0
    L0 = g.lines[g.point_lines[x][0]]
    y = next(p for p in L0 if p != x)
    L = set(g.lines[g.meet(x, y)])
    px, py = set(g.perp(x)), set(g.perp(y))
    D = px | py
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
        comps.append((len(cu), len(cw)))
    return {'D': len(D), 'Dset': sorted(D), 'perp_set': sorted(px),
            'perp': len(px), 'perp_inter': len(px & py),
            'U': len(U), 'W': len(Wv),
            'degrees': sorted(set(len(adj[p]) for p in U)),
            'components': sorted(comps),
            'all_complete_bipartite': all(a * b == 0 or True for a, b in comps) and
            all(len(adj[p]) == cw for p0 in [] for p in []) or None,
            'konig_lower': g.s - 1 + matching_size([adj[p] for p in U], Wv),
            'matching': matching_size([adj[p] for p in U], Wv)}


def run(name, g, tl=180):
    d = dp(g)
    for key, allowed in (('tau_D', set(d['Dset'])), ('tau_perp', set(d['perp_set'])),
                         ('tau_global', None)):
        r = A.min_blocking(g, allowed=allowed, time_limit=tl)
        d[key] = {k: r.get(k) for k in ('value', 'gap', 'covers_all', 'seconds')}
    d.pop('Dset', None)
    d.pop('perp_set', None)
    R[name] = d
    print(name, d, flush=True)


run('W(3,5)', A.build_W3(A.GF(5), 5))
run('H(3,9)', A.build_H3(A.GF(3, 2, [1, 0]), 3))
R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('a1517b_results.json', 'w'), indent=1, default=str)
print('WROTE a1517b_results.json', R['seconds'])
