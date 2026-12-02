"""Independent audit of K1526 (5th moment = 5-cycle count), fresh code.

No import from the audited directories.  Board data (w37_board.txt, witness
point lists) are treated as *data*; the W(3,7) board itself is re-derived here
from the symplectic form and compared with the stored file.
"""
import itertools, json, math, os, random, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
OUT = {}

# ---------------------------------------------------------------- W(3,q)
def build_w3q(q):
    def canon(v):
        for x in v:
            if x % q:
                inv = pow(x, -1, q)
                return tuple((inv * y) % q for y in v)
        raise ValueError
    def B(x, y):
        return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % q
    pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i+1, len(pts)):
            if B(pts[i], pts[j]) != 0:
                continue
            span = {i, j}
            for a in range(1, q):
                w = canon(tuple((a*pts[i][k] + pts[j][k]) % q for k in range(4)))
                span.add(idx[w])
            lines.add(tuple(sorted(span)))
    return pts, sorted(lines)

def board_from_file(path):
    tok = open(path).read().split()
    n, m = int(tok[0]), int(tok[1])
    v = list(map(int, tok[2:]))
    lines = [tuple(sorted(v[k*n:(k+1)*n])) for k in range(m)]  # line width from file header
    return n, m, lines

# w37 board: stored file has 8 points/line; generic reader
def read_board(path):
    tok = open(path).read().split()
    n, m = int(tok[0]), int(tok[1])
    v = list(map(int, tok[2:]))
    assert len(v) % m == 0
    w = len(v)//m
    return n, m, [tuple(sorted(v[k*w:(k+1)*w])) for k in range(m)]

def collinearity_graph(npoints, lines):
    adj = [0]*npoints
    for L in lines:
        for i in L:
            for j in L:
                if i != j:
                    adj[i] |= 1 << j
    return adj

def induced_graph(adj, S):
    """S: sorted list of global point ids; returns local adjacency bitmasks."""
    Sset = set(S)
    local = {p: i for i, p in enumerate(S)}
    out = [0]*len(S)
    for p in S:
        nb = adj[p]
        i = local[p]
        m = 0
        for q in S:
            if (nb >> q) & 1:
                m |= 1 << local[q]
        out[i] = m
    return out

# ---------------------------------------------------------------- counts
def count_triangles(adj, n):
    T = 0
    for u in range(n):
        nu = adj[u] & ~((1 << (u+1)) - 1)       # only v > u
        x = nu
        while x:
            lb = x & -x; v = lb.bit_length()-1; x ^= lb
            T += bin(adj[u] & adj[v] & ~((1 << (v+1)) - 1)).count('1')
    return T

def triangle_degree_sum(adj, n):
    """sum over triangles {a,b,c} of d_a+d_b+d_c-6."""
    deg = [bin(a).count('1') for a in adj]
    s = 0
    for u in range(n):
        nu = adj[u] & ~((1 << (u+1)) - 1)
        x = nu
        while x:
            lb = x & -x; v = lb.bit_length()-1; x ^= lb
            wmask = adj[u] & adj[v] & ~((1 << (v+1)) - 1)
            y = wmask
            while y:
                lb2 = y & -y; w = lb2.bit_length()-1; y ^= lb2
                s += deg[u] + deg[v] + deg[w] - 6
    return s

def count_c5(adj, n):
    """Direct enumeration of (unoriented) 5-cycles; each once (min vertex,
    the two neighbours of the minimum ordered increasingly)."""
    cnt = 0
    for a in range(n):
        Na = adj[a]
        hi = Na & ~((1 << (a+1)) - 1)          # neighbours > a
        bs = hi
        while bs:
            lb = bs & -bs; b = lb.bit_length()-1; bs ^= lb
            # c: neighbour of b, > a, != b (and != a by >a)
            cs = adj[b] & ~((1 << (a+1)) - 1) & ~(1 << b)
            while cs:
                lb2 = cs & -cs; c = lb2.bit_length()-1; cs ^= lb2
                ds = adj[c] & ~((1 << (a+1)) - 1) & ~(1 << b)
                while ds:
                    lb3 = ds & -ds; d = lb3.bit_length()-1; ds ^= lb3
                    # e: neighbour of a and d, e > b, e != c (e != d automatic,
                    # e != a automatic, e != b by >b)
                    em = hi & adj[d] & ~((1 << (b+1)) - 1) & ~(1 << c)
                    cnt += bin(em).count('1')
    return cnt

def graph_invariants(adjg, n):
    deg = [bin(a).count('1') for a in adjg]
    T = count_triangles(adjg, n)
    S3 = triangle_degree_sum(adjg, n)
    C5 = count_c5(adjg, n)
    # tr A^5 in exact integer arithmetic (float64 is exact here: < 2^53)
    A = np.zeros((n, n), dtype=np.float64)
    for i, m in enumerate(adjg):
        for j in range(n):
            if (m >> j) & 1:
                A[i, j] = 1
    A5 = np.linalg.matrix_power(A, 5)
    tr5 = int(round(A5.trace()))
    tr3 = int(round(np.linalg.matrix_power(A, 3).trace()))
    return dict(n=n, degrees=sorted(set(deg)), T=T, tri_deg_sum=S3,
                C5=C5, tr5=tr5, tr3=tr3,
                rhs=10*C5 + 30*T + 10*S3)

def check_formula(name, adjg, n):
    inv = graph_invariants(adjg, n)
    ok = (inv['tr5'] == inv['rhs'])
    reg = (len(inv['degrees']) == 1)
    pred_reg = None
    if reg:
        d = inv['degrees'][0]
        pred_reg = 10*inv['C5'] + 30*inv['T']*(d-1)
        ok_reg = (inv['tr5'] == pred_reg)
    else:
        ok_reg = None
    return dict(name=name, **inv, formula_ok=ok, regular=reg,
                regular_formula_ok=ok_reg, regular_pred=pred_reg)

# ---------------------------------------------------------------- K1526 checks
def named_graphs():
    def from_edges(n, E):
        adj = [0]*n
        for u, v in E:
            adj[u] |= 1 << v; adj[v] |= 1 << u
        return adj
    K3 = from_edges(3, [(i, j) for i in range(3) for j in range(i+1, 3)])
    K4 = from_edges(4, [(i, j) for i in range(4) for j in range(i+1, 4)])
    C5 = from_edges(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    C6 = from_edges(6, [(i, (i+1) % 6) for i in range(6)])
    C7 = from_edges(7, [(i, (i+1) % 7) for i in range(7)])
    P = lambda k: from_edges(k, [(i, i+1) for i in range(k-1)])
    K33 = from_edges(6, [(i, 3+j) for i in range(3) for j in range(3)])
    # Petersen: outer 5-cycle 0..4, inner star 5..9, spokes
    pet = [(i, (i+1) % 5) for i in range(5)] + [(5+i, 5+(i+2) % 5) for i in range(5)] + [(i, 5+i) for i in range(5)]
    return {
        'K3': (3, K3), 'K4': (4, K4), 'C5': (5, C5), 'C6': (6, C6), 'C7': (7, C7),
        'K33': (6, K33), 'Petersen': (10, from_edges(10, pet)),
        'P3': (3, P(3)), 'P5': (5, P(5)), 'P8': (8, P(8)),
        'empty5': (5, [0]*5), 'K6': (6, from_edges(6, [(i, j) for i in range(6) for j in range(i+1, 6)])),
    }

def random_graphs(seed=12345):
    rng = random.Random(seed)
    out = []
    for trial in range(60):
        n = rng.choice([5, 6, 7, 8, 9, 10])
        p = rng.choice([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
        adj = [0]*n
        for i in range(n):
            for j in range(i+1, n):
                if rng.random() < p:
                    adj[i] |= 1 << j; adj[j] |= 1 << i
        out.append((f'rand{trial}_n{n}_p{p}', n, adj))
    return out

def section_theorem():
    rows = []
    for name, (n, adj) in named_graphs().items():
        rows.append(check_formula(name, adj, n))
    for name, n, adj in random_graphs():
        rows.append(check_formula(name, adj, n))
    bad = [r for r in rows if not r['formula_ok']]
    bad_reg = [r for r in rows if r['regular'] and not r['regular_formula_ok']]
    return dict(n_tests=len(rows), n_named=len(named_graphs()), n_random=60,
                failures=bad, regular_failures=bad_reg,
                rows=rows)

def witness_graphs():
    n, m, lines = read_board(os.path.join(BASE, 'independent_ladder37', 'w37_board.txt'))
    # re-derive W(3,7) independently and compare the line set
    pts, mylines = build_w3q(7)
    board_ok = (n == len(pts) == 400 and m == len(mylines) == 400 and
                set(lines) == set(mylines))
    adjfull = collinearity_graph(n, lines)
    # verify the stored board is a GQ(7,7): 8 points per line, 8 lines/point,
    # any two points on <= 1 line, and GQ axiom
    deg = [bin(a).count('1') for a in adjfull]
    pair_hits = {}
    for L in lines:
        for a, b in itertools.combinations(L, 2):
            pair_hits[(a, b)] = pair_hits.get((a, b), 0) + 1
    gq_unique_pair = max(pair_hits.values()) == 1
    # lines through each point
    lthrough = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            lthrough[p].append(li)
    # GQ axiom: point p not on line L => exactly one line through p meeting L
    gq_ok = True
    for p in range(n):
        for L in lines:
            if p in L:
                continue
            cnt = 0
            for li in lthrough[p]:
                if set(lines[li]) & set(L):
                    cnt += 1
            if cnt != 1:
                gq_ok = False; break
        if not gq_ok: break
    lod = json.load(open(os.path.join(BASE, 'independent_ladder37', 'witnesses.json')))
    m2 = lod['witnesses']['m2_run_csp']['points']
    p2 = json.load(open(os.path.join(BASE, 'independent_m3_partitions', 'partition_2ovoids.json')))
    m4j = json.load(open(os.path.join(BASE, 'independent_m4_construct', 'four_ovoids.json')))
    cases = []
    cases.append(('q7 m=2 m2_run_csp', 2, m2))
    for i in range(1, 5):
        cases.append((f'q7 m=2 P{i}', 2, p2['parts'][str(i)]))
    for k, rec in m4j['ovoids'].items():
        cases.append((f'q7 m=4 {k}', 4, rec['points']))
    rows = []
    for name, mm, S in cases:
        S = sorted(S)
        hist = {}
        for L in lines:
            c = len(set(L) & set(S))
            hist[c] = hist.get(c, 0) + 1
        is_m_ovoid = (set(hist) == {mm})
        adjg = induced_graph(adjfull, S)
        r = check_formula(name, adjg, len(S))
        r['line_hist'] = hist
        r['is_m_ovoid'] = is_m_ovoid
        rows.append(r)
    # q5 m=3
    pts5, lines5, _ = None, None, None
    pts5, lines5 = build_w3q(5)
    ind = json.load(open(os.path.join(BASE, 'independent_theory4', 'm3_q5.json')))
    S5 = [i for i, x in enumerate(ind) if x == 1]
    adj5 = collinearity_graph(len(pts5), lines5)
    hist5 = {}
    for L in lines5:
        c = len(set(L) & set(S5))
        hist5[c] = hist5.get(c, 0) + 1
    r5 = check_formula('q5 m=3', induced_graph(adj5, S5), len(S5))
    r5['line_hist'] = hist5
    r5['is_m_ovoid'] = (set(hist5) == {3})
    rows.append(r5)
    # corollary arithmetic at (7,3)
    cor = dict(d=16, T=400, det=30*400*(16-1), tr5_16=16**5,
               identity_10C5_plus=int(10*0 + 180000),
               C5_from_K1524_cert=( -85816 + 868576)//10,
               check_858576=16**5-180000)
    return dict(board_ok=board_ok, board_degrees=sorted(set(deg)),
                gq_unique_pair=gq_unique_pair, gq_ok=gq_ok,
                n_lines=len(lines), n_points=n, cases=rows, corollary=cor)

def section_milp():
    from scipy.optimize import milp, LinearConstraint, Bounds
    lam = np.arange(-8, 7, dtype=float)
    P = np.array([[l**k for l in lam] for k in range(6)])  # rows k=0..5
    def solve(pfix=None, p4max=None, p4min=None, objective=0):
        # variables n_j >= 0 integer
        A = [P[0], P[1], P[2], P[3]]
        lb = [149, -16, 2144, -1696]
        ub = [149, -16, 2144, -1696]
        if pfix is not None:
            A.append(P[4]); lb.append(pfix); ub.append(pfix)
        if p4max is not None:
            A.append(P[4]); lb.append(p4min if p4min is not None else 0); ub.append(p4max)
        c = objective*P[5]
        res = milp(c=c, constraints=LinearConstraint(np.array(A), lb, ub),
                   integrality=np.ones(len(lam)), bounds=Bounds(0, np.inf))
        if not res.success:
            return dict(success=False, message=res.message)
        n = np.rint(res.x).astype(int)
        p = [int(sum(n*P[k])) for k in range(6)]
        return dict(success=True, p=p, n=n.tolist(), C5=(p[5]+868576)//10,
                    obj=float(res.fun))
    ghost_min = solve(pfix=70544, objective=+1)
    ghost_max = solve(pfix=70544, objective=-1)
    win_min = solve(p4max=75992, p4min=45272, objective=+1)
    win_max = solve(p4max=75992, p4min=45272, objective=-1)
    win_min_nolb = solve(p4max=75992, objective=+1)
    win_max_nolb = solve(p4max=75992, objective=-1)
    # crude window
    crude = dict(min=int(-8*75992), max=int(6*75992))
    crude['C5'] = [(crude['min']+868576)//10, (crude['max']+868576)//10]
    return dict(lam=list(lam), ghost_min=ghost_min, ghost_max=ghost_max,
                window_min=win_min, window_max=win_max,
                window_min_nolb=win_min_nolb, window_max_nolb=win_max_nolb,
                crude=crude)

def section_lp():
    from scipy.optimize import linprog
    grid = np.round(np.arange(-8, 6.0001, 0.01), 10)
    P = np.array([[l**k for l in grid] for k in range(6)])
    A_eq = [P[0], P[1], P[2], P[3]]
    b_eq = [149, -16, 2144, -1696]
    A_ub = [P[4], -P[4]]
    b_ub = [75992, -45272]
    out = {}
    for tag, c in [('min', P[5]), ('max', -P[5])]:
        res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                      bounds=[(0, None)]*len(grid), method='highs')
        p5 = float(res.fun) if tag == 'min' else -float(res.fun)
        out[tag] = dict(success=bool(res.success), p5=p5, C5=(p5+868576)/10)
    return dict(grid_step=0.01, n_atoms=len(grid), **out)

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'thm'):
        OUT['theorem1'] = section_theorem()
        print('theorem1:', OUT['theorem1']['n_tests'], 'tests,',
              len(OUT['theorem1']['failures']), 'failures', flush=True)
    if which in ('all', 'wit'):
        OUT['witnesses'] = witness_graphs()
        print('witnesses done', flush=True)
    if which in ('all', 'milp'):
        OUT['milp'] = section_milp()
        print('milp done', flush=True)
    if which in ('all', 'lp'):
        OUT['lp'] = section_lp()
        print('lp done', flush=True)
    json.dump(OUT, open(os.path.join(HERE, f'k1526_{which}.json'), 'w'), indent=1)
    print('wrote', f'k1526_{which}.json')
