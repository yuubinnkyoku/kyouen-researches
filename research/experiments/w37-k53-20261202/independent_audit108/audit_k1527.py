"""Independent audit of K1527 (W(5,2) m-ovoid census), fresh code."""
import itertools, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
OUT = {}

def form(x, y):
    s = 0
    for k in range(3):
        x0 = (x >> (2*k)) & 1; x1 = (x >> (2*k+1)) & 1
        y0 = (y >> (2*k)) & 1; y1 = (y >> (2*k+1)) & 1
        s ^= (x0 & y1) ^ (x1 & y0)
    return s

def build_w52():
    pts = list(range(1, 64))
    lines = set()
    for i in range(1, 64):
        for j in range(i+1, 64):
            if form(i, j) == 0:
                lines.add(tuple(sorted((i, j, i ^ j))))
    lines = sorted(lines)
    # planes: totally isotropic 3-spaces
    planes = set()
    for L in lines:
        perp = [w for w in range(1, 64) if all(form(w, p) == 0 for p in L)]
        for w in perp:
            if w in L:
                continue
            span = set(L)
            for p in L:
                span.add(w ^ p)
            span.add(w)
            assert len(span) == 7 and all(form(a, b) == 0 for a in span for b in span)
            planes.add(tuple(sorted(span)))
    planes = sorted(planes)
    return pts, lines, planes

def verify_model(pts, lines, planes):
    n = 63
    lineset = set(lines)
    p2l = {p: [] for p in pts}
    for li, L in enumerate(lines):
        for p in L: p2l[p].append(li)
    p2pl = {p: [] for p in pts}
    for pi, P in enumerate(planes):
        for p in P: p2pl[p].append(pi)
    # every pair of points on a line? srg
    adj = [0]*64
    for L in lines:
        for a in L:
            for b in L:
                if a != b: adj[a] |= 1 << b
    deg = [bin(adj[p]).count('1') for p in pts]
    A = np.zeros((64, 64))
    for p in pts:
        for q in pts:
            if (adj[p] >> q) & 1: A[p, q] = 1
    lam = mu = None
    for p in pts:
        for q in range(p+1, 64):
            c = bin(adj[p] & adj[q]).count('1')
            if (adj[p] >> q) & 1:
                lam = c if lam is None else (lam if lam == c else ('VAR', c))
            else:
                mu = c if mu is None else (mu if mu == c else ('VAR', c))
    ev = np.linalg.eigvalsh(A[1:, 1:])
    evr = np.rint(ev).astype(int)
    spec = {int(v): int((evr == v).sum()) for v in set(evr.tolist())}
    # planes are Fano: 7 lines inside each
    plane_fano = True
    for P in planes:
        inner = [L for L in lines if set(L) <= set(P)]
        if len(inner) != 7: plane_fano = False
    # each plane 7 points, each point 15 planes, each line 3 planes
    l2p = {L: 0 for L in lines}
    for P in planes:
        for L in lines:
            if set(L) <= set(P): l2p[L] += 1
    return dict(n_points=len(pts), n_lines=len(lines), n_planes=len(planes),
                line_widths=sorted({len(L) for L in lines}),
                plane_sizes=sorted({len(P) for P in planes}),
                lines_per_point=sorted({len(p2l[p]) for p in pts}),
                planes_per_point=sorted({len(p2pl[p]) for p in pts}),
                planes_per_line=sorted(set(l2p.values())),
                degree=sorted(set(deg)), lambda_=lam, mu=mu,
                spectrum=spec, srg_ok=(set(deg) == {30} and lam == 13 and mu == 15),
                plane_fano=plane_fano,
                n_pairs_on_line=sum(len(L)*(len(L)-1)//2 for L in lines))

def hoffman_and_cap(pts, lines):
    adj = [0]*64
    for L in lines:
        for a in L:
            for b in L:
                if a != b: adj[a] |= 1 << b
    A = np.zeros((64, 64))
    for p in pts:
        for q in pts:
            if (adj[p] >> q) & 1: A[p, q] = 1
    ev = np.linalg.eigvalsh(A[1:, 1:])
    k = 30; lmin = ev.min()
    alpha_bound = 63 * (-lmin) / (k - lmin)
    # exact max independent set via scipy milp
    from scipy.optimize import milp, LinearConstraint, Bounds
    n = 63
    rows = []; lb = []; ub = []
    for p in range(1, 64):
        for q in range(p+1, 64):
            if (adj[p] >> q) & 1:
                row = np.zeros(n); row[p-1] = 1; row[q-1] = 1
                rows.append(row); lb.append(-np.inf); ub.append(1)
    cons = LinearConstraint(np.array(rows), lb, ub)
    res = milp(c=-np.ones(n), constraints=cons, integrality=np.ones(n), bounds=Bounds(0, 1))
    alpha = int(round(-res.fun)) if res.success else None
    return dict(k=k, lmin=float(lmin), hoffman=float(alpha_bound),
                hoffman_int=int(np.floor(alpha_bound)), alpha_exact=alpha,
                cap21_possible=(alpha_bound >= 21))

def double_counting(pts, lines, planes):
    m_line = {}
    for m in range(0, 4):
        m_line[str(m)] = dict(size=21*m, size_max=m*21 <= 63,
                              possible=(21*m <= 63))
    m_plane = {}
    for m in range(0, 8):
        m_plane[str(m)] = dict(size=9*m, possible=(9*m <= 63))
    return dict(line_incidence='15|S| = 315 m  =>  |S| = 21 m',
                plane_incidence='15|S| = 135 m  =>  |S| = 9 m',
                line=m_line, plane=m_plane)

def load_sols():
    path = os.path.join(BASE, 'independent_w52_census', 'sols_defb_m3.txt')
    out = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        v = int(line, 16)
        out.append(sum(1 << (i+1) for i in range(63) if (v >> i) & 1))
    return out

def profile(S, lines):
    h = [0, 0, 0, 0]
    for L in lines:
        c = 0
        for p in L:
            if (S >> p) & 1: c += 1
        h[c] += 1
    return tuple(h)

def census():
    pts, lines, planes = build_w52()
    sols = load_sols()
    plane_masks = [sum(1 << p for p in P) for P in planes]
    bad_size = bad_plane = 0
    prof = {}
    noniso = []
    for S in sols:
        if bin(S).count('1') != 27:
            bad_size += 1
        ok = all(bin(S & pm).count('1') == 3 for pm in plane_masks)
        if not ok: bad_plane += 1
        h = profile(S, lines)
        prof[h] = prof.get(h, 0) + 1
    # induced graph stats on one representative per class
    reps = {}
    for S in sols:
        h = profile(S, lines)
        if h in reps: continue
        verts = [p for p in range(1, 64) if (S >> p) & 1]
        e = 0; degs = []
        adj = [0]*64
        for L in lines:
            for a in L:
                for b in L:
                    if a != b: adj[a] |= 1 << b
        for p in verts:
            d = 0
            for q in verts:
                if q != p and (adj[p] >> q) & 1: d += 1
            degs.append(d); e += d
        reps[h] = dict(representative_mask=S, size=len(verts), degrees=sorted(set(degs)),
                       edges=e//2)
    distinct = len(set(sols))
    return dict(n_solutions=len(sols), n_distinct=distinct,
                bad_size=bad_size, bad_plane=bad_plane,
                profiles={str(k): v for k, v in sorted(prof.items(), key=lambda kv: -kv[1])},
                reps={str(k): v for k, v in reps.items()},
                class_sizes=[28, 1260, 12096], class_sums=28+1260+12096,
                group_order=1451520,
                divides=[1451520 % x == 0 for x in (28, 1260, 12096)])

# ---------------- independent enumeration of the 27-point 3-ovoids ----------
def enum_branch(args):
    planes, p2pl, seedmask, maxnodes = args
    plane_masks = [sum(1 << p for p in P) for P in planes]
    counts = [0]*len(planes)
    solutions = []
    nodes = [0]
    # order planes by index; recursion picks the unsatisfied plane with the
    # largest count (most constrained)
    def add_points(S, pts, sign):
        for p in pts:
            for pi in p2pl[p]:
                counts[pi] += sign
    add_points(seedmask, [p for p in range(1, 64) if (seedmask >> p) & 1], +1)
    if max(counts) > 3:
        return 0, []
    def rec(S, chosen):
        nodes[0] += 1
        if nodes[0] > maxnodes:
            raise RuntimeError('node cap')
        if chosen == 27:
            if all(c == 3 for c in counts):
                solutions.append(S)
            return
        # most constrained unsatisfied plane
        best = -1; bestc = -1
        for pi, c in enumerate(counts):
            if c < 3 and c > bestc:
                bestc = c; best = pi
        if best < 0:
            return
        P = planes[best]
        need = 3 - bestc
        avail = [p for p in P if not ((S >> p) & 1)]
        if len(avail) < need:
            return
        # feasibility: every plane must be able to reach 3
        for pi, c in enumerate(counts):
            if c + len([p for p in planes[pi] if not ((S >> p) & 1) and c < 3]) < 3:
                return
        for comb in itertools.combinations(avail, need):
            add_points(0, comb, +1)
            if max(counts) <= 3:
                rec(S | sum(1 << p for p in comb), chosen + need)
            add_points(0, comb, -1)
    rec(seedmask, 3)
    return nodes[0], solutions

def enumeration(nproc=6):
    import multiprocessing as mp
    pts, lines, planes = build_w52()
    p2pl = {p: [] for p in pts}
    for pi, P in enumerate(planes):
        for p in P: p2pl[p].append(pi)
    P0 = planes[0]
    seeds = [sum(1 << p for p in c) for c in itertools.combinations(P0, 3)]
    args = [(planes, p2pl, s, 50_000_000) for s in seeds]
    t = time.time()
    with mp.Pool(nproc) as pool:
        res = pool.map(enum_branch, args)
    nodes = sum(r[0] for r in res)
    sols = [s for r in res for s in r[1]]
    return dict(total=len(sols), distinct=len(set(sols)), nodes=nodes,
                seconds=time.time()-t, matches_file=(len(sols) == 13384),
                per_seed=[r[0] for r in res])

def orbit_sizes():
    """Act by the 63 symplectic transvections T_a(x)=x+B(x,a)a on the 13384
    sets; the orbit of a representative is computed by BFS."""
    pts, lines, planes = build_w52()
    perms = []
    for a in pts:
        perm = [0]*64
        for x in pts:
            perm[x] = x ^ (a if form(x, a) else 0)
        assert sorted(perm[1:]) == list(range(1, 64))
        assert all(form(perm[x], perm[y]) == form(x, y) for x in pts for y in pts)
        perms.append(perm)
    def apply(mask, perm):
        out = 0; m = mask
        while m:
            lb = m & -m; i = lb.bit_length()-1; m ^= lb
            out |= 1 << perm[i]
        return out
    sols = load_sols()
    prof = {}
    reps = {}
    for S in sols:
        h = profile(S, lines)
        prof[h] = prof.get(h, 0) + 1
        reps.setdefault(h, S)
    res = {}
    for h, S in reps.items():
        seen = {S}; frontier = [S]
        while frontier:
            nxt = []
            for T in frontier:
                for perm in perms:
                    U = apply(T, perm)
                    if U not in seen:
                        seen.add(U); nxt.append(U)
            frontier = nxt
        res[str(h)] = dict(profile_count=prof[h], orbit_size=len(seen),
                           matches=(len(seen) == prof[h]),
                           stabilizer=1451520//len(seen))
    return dict(orbits=res, total=sum(prof.values()),
                all_match=all(r['matches'] for r in res.values()))

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'model'):
        pts, lines, planes = build_w52()
        OUT['model'] = verify_model(pts, lines, planes)
        OUT['double_counting'] = double_counting(pts, lines, planes)
        OUT['cap'] = hoffman_and_cap(pts, lines)
        print('model done', OUT['model']['srg_ok'], OUT['cap'], flush=True)
    if which in ('all', 'census'):
        OUT['census'] = census()
        OUT['orbits'] = orbit_sizes()
        print('census', OUT['census']['n_solutions'],
              OUT['census']['profiles'], flush=True)
        print('orbits', {k: (v['orbit_size'], v['profile_count']) for k, v in OUT['orbits']['orbits'].items()}, flush=True)
    if which in ('all', 'enum'):
        OUT['enum'] = enumeration()
        print('enum', {k: OUT['enum'][k] for k in ('total', 'distinct', 'nodes', 'seconds', 'matches_file')}, flush=True)
    json.dump(OUT, open(os.path.join(HERE, f'k1527_{which}.json'), 'w'), indent=1, default=str)
    print('wrote', f'k1527_{which}.json')
