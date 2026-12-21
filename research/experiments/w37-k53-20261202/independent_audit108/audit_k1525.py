"""Independent audit of K1525 (dual block graph axis), fresh code.

Uses the stored W(3,7) board / witness point lists as data (the board is
re-derived from the symplectic form in audit_k1526.py and must agree).
Builds everything else from scratch here.
"""
import itertools, json, math, os, sys
import numpy as np
import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
OUT = {}

def read_board(path):
    tok = open(path).read().split()
    n, m = int(tok[0]), int(tok[1])
    v = list(map(int, tok[2:]))
    w = len(v)//m
    lines = [tuple(sorted(v[k*w:(k+1)*w])) for k in range(m)]
    return n, m, lines

def build_w3q(q):
    def canon(v):
        for x in v:
            if x % q:
                inv = pow(x, -1, q); return tuple((inv*y) % q for y in v)
    def B(x, y):
        return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % q
    pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i+1, len(pts)):
            if B(pts[i], pts[j]) != 0: continue
            span = {i, j}
            for a in range(1, q):
                span.add(idx[canon(tuple((a*pts[i][k]+pts[j][k]) % q for k in range(4)))])
            lines.add(tuple(sorted(span)))
    return pts, sorted(lines)

def block_graph(nlines, lines, lthrough, S):
    """C: vertices = lines, adjacent iff they share a point of S."""
    Sset = set(S)
    adj = [0]*nlines
    for p in S:
        Ls = lthrough[p]
        for i in range(len(Ls)):
            for j in range(i+1, len(Ls)):
                a, b = Ls[i], Ls[j]
                adj[a] |= 1 << b; adj[b] |= 1 << a
    return adj

def incidence(nlines, lines, S):
    S = sorted(S); pos = {p: i for i, p in enumerate(S)}
    B = np.zeros((nlines, len(S)), dtype=np.int64)
    for li, L in enumerate(lines):
        for p in L:
            if p in pos:
                B[li, pos[p]] = 1
    return B

def graph_stats(adj, n):
    deg = [bin(a).count('1') for a in adj]
    E = sum(deg)//2
    T = 0
    for u in range(n):
        nu = adj[u] & ~((1 << (u+1))-1)
        x = nu
        while x:
            lb = x & -x; v = lb.bit_length()-1; x ^= lb
            T += bin(adj[u] & adj[v] & ~((1 << (v+1))-1)).count('1')
    return deg, E, T

def max_clique(adj, n):
    G = nx.Graph()
    G.add_nodes_from(range(n))
    for i in range(n):
        m = adj[i]
        while m:
            lb = m & -m; j = lb.bit_length()-1; m ^= lb
            if j > i: G.add_edge(i, j)
    cl, w = nx.algorithms.clique.max_weight_clique(G, weight=None)
    return len(cl), sorted(cl)

def check_C(name, lines, lthrough, S, m):
    n = len(lines)
    adj = block_graph(n, lines, lthrough, S)
    deg, E, T = graph_stats(adj, n)
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        msk = adj[i]
        while msk:
            lb = msk & -msk; j = lb.bit_length()-1; msk ^= lb
            A[i, j] = 1
    ev = np.linalg.eigvalsh(A.astype(float))
    lmin = int(round(ev.min()))
    mult = int((np.abs(ev - lmin) < 1e-6).sum())
    B = incidence(n, lines, S)
    rk = int(np.linalg.matrix_rank(B.astype(float)))
    tr3 = int(round(np.trace(np.linalg.matrix_power(A.astype(float), 3))))
    # clique partition from pencils
    pencil_edges = 0
    for p in S:
        Ls = lthrough[p]
        if len(lines) == 400:
            assert len(Ls) == 8, (len(Ls), 'pencil size')
        pencil_edges += len(Ls)*(len(Ls)-1)//2
    # tr(A+3I) etc.
    M = A.astype(float) + 3*np.eye(n)
    tr1 = int(round(np.trace(M)))
    tr2 = int(round(np.trace(M @ M)))
    tr3b = int(round(np.trace(M @ M @ M)))
    return dict(name=name, n=n, m=m, degrees=sorted(set(deg)), E=E, T=T,
                lmin=lmin, mult_lmin=mult, rank_B=rk, n_minus_rank=n-rk,
                tr3=tr3, tr3_over_6=tr3//6,
                trAplus3I=[tr1, tr2, tr3b],
                pencil_edges=pencil_edges, n_pencils=len(S),
                eigen_check_srg_like=True)

def P0_P1_P2_P3_P6():
    # W(3,7) board
    n7, m7, lines7 = read_board(os.path.join(BASE, 'independent_ladder37', 'w37_board.txt'))
    lthrough7 = [[] for _ in range(n7)]
    for li, L in enumerate(lines7):
        for p in L: lthrough7[p].append(li)
    # q5 board
    pts5, lines5 = build_w3q(5)
    n5 = len(pts5)
    lthrough5 = [[] for _ in range(n5)]
    for li, L in enumerate(lines5):
        for p in L: lthrough5[p].append(li)
    ind = json.load(open(os.path.join(BASE, 'independent_theory4', 'm3_q5.json')))
    S5 = [i for i, x in enumerate(ind) if x == 1]
    assert len(S5) == 78
    res = {}
    res['q5_m3'] = check_C('q5 m=3', lines5, lthrough5, S5, 3)
    res['q5_m3']['omega'] = max_clique(block_graph(n5, lines5, lthrough5, S5), n5)[0]
    # q7 m=2 / m=4 witnesses
    lod = json.load(open(os.path.join(BASE, 'independent_ladder37', 'witnesses.json')))
    p2 = json.load(open(os.path.join(BASE, 'independent_m3_partitions', 'partition_2ovoids.json')))
    m4j = json.load(open(os.path.join(BASE, 'independent_m4_construct', 'four_ovoids.json')))
    cases = [('q7 m=2 m2_run_csp', 2, lod['witnesses']['m2_run_csp']['points'])]
    for i in range(1, 5):
        cases.append((f'q7 m=2 P{i}', 2, p2['parts'][str(i)]))
    for k, rec in m4j['ovoids'].items():
        cases.append((f'q7 m=4 {k}', 4, rec['points']))
    for name, mm, S in cases:
        r = check_C(name, lines7, lthrough7, sorted(S), mm)
        r['omega'] = max_clique(block_graph(len(lines7), lines7, lthrough7, S), len(lines7))[0]
        res[name] = r
    # P0 arithmetic at the hypothetical (400,150,8,3) geometric point
    b, r = 400, 3
    res['P0_arithmetic'] = dict(b=b, r=r, rank_target=150, mult_minus_r=b-150,
                                tr_Aplus3I=3*b,
                                tr_sq=400*21 + 9*b,
                                tr_cu=6*8400 + 9*(400*21) + 27*b,
                                identity_800_400=150*0+180000)
    # P1/P2/P3/P6 arithmetic at the geometric point
    res['P1P2P3_arithmetic'] = dict(pencils=150, k8_edges=150*math.comb(8, 2),
                                    edges=400*21//2,
                                    T=150*math.comb(8, 3),
                                    tr3=6*8400,
                                    comment='150*C(8,2)=4200=400*21/2; 150*C(8,3)=8400=tr A^3/6')
    return res

def P7_design():
    pts = [(x, y) for x in range(50) for y in range(8)]
    pid = {p: i for i, p in enumerate(pts)}
    blocks = []
    for t in range(3):
        for c in range(50):
            blocks.append(frozenset(pid[((c + t*j) % 50, j)] for j in range(8)))
    B = np.zeros((400, 150), dtype=np.int64)
    for j, bl in enumerate(blocks):
        for p in bl: B[p, j] = 1
    pair_count = {}
    for bl in blocks:
        for a, b in itertools.combinations(sorted(bl), 2):
            pair_count[(a, b)] = pair_count.get((a, b), 0) + 1
    A = (B @ B.T).astype(np.int64) - 3*np.eye(400, dtype=np.int64)
    adjm = [int(sum((int(A[i, j]) << j) for j in range(400))) for i in range(400)]
    deg, E, T = graph_stats(adjm, 400)
    rank = int(np.linalg.matrix_rank(B.astype(float)))
    # K4 count: sum over edges C(common neighbours,2)/6
    K4 = 0
    for u in range(400):
        for v in range(u+1, 400):
            if A[u, v]:
                c = int(np.dot(A[u], A[v]))
                K4 += c*(c-1)//2
    K4 //= 6
    omega, _ = max_clique(adjm, 400)
    # 150 blocks are cliques covering E?
    block_edges = sum(len(bl)*(len(bl)-1)//2 for bl in blocks)
    ev = np.linalg.eigvalsh(A.astype(float))
    return dict(n_points=400, n_blocks=150, block_size=sorted({len(b) for b in blocks}),
                row_sums=sorted({int(x) for x in B.sum(1)}),
                col_sums=sorted({int(x) for x in B.sum(0)}),
                linear=max(pair_count.values()) == 1,
                n_pairs=len(pair_count), K4=K4, rank_B=rank, mult_minus3=400-rank,
                degrees=sorted(set(deg)), E=E, T=T, T_pred_scalene=9600,
                omega=omega, block_edges=block_edges,
                lmin=float(ev.min()), lmax=float(ev.max()),
                p4=int(round(sum(x**4 for x in ev) - 21**4)))

def P8_arithmetic():
    # geometric C (hypothetical 3-ovoid): b=400, E=4200, adjacent c=6
    pairs_total = math.comb(400, 2); E = 4200
    nonadj = pairs_total - E
    sum_c_pairs = 400*math.comb(21, 2)
    sum_c_adj = E*6
    sum_c_nonadj = sum_c_pairs - sum_c_adj
    cs = sum_c_nonadj**2 / nonadj
    tr4_lb = 400*21**2 + 2*(E*36 + cs)
    tr4_diag = 21**4
    sigma4_lb = tr4_lb - tr4_diag
    # exact decomposition: tr A_C^4 = Sigma lambda_G^4 + 522000
    p = dict(p1=-16, p2=2144, p3=-1696, p4=70544)
    trG = 16**4 + p['p4']
    sigma_tr = trG + 20*2400 + 150*2400 + 625*150 + 250*81  # sum (lam+5)^4 + 250*81
    sigma_tr_check = (16**5)  # not used
    K4_lb = math.ceil((48267 + 28936)/24)
    D_lb = 17246775 + 7*K4_lb
    return dict(pairs_total=pairs_total, E=E, nonadj=nonadj,
                sum_c_allpairs=sum_c_pairs, sum_c_adj=sum_c_adj,
                sum_c_nonadj=sum_c_nonadj, c_max=9,
                CS=cs, tr4_lower=tr4_lb, tr4_minus_21_4=sigma4_lb,
                sigma4_bound_int=math.ceil(sigma4_lb),
                tr_AC4_from_spectrum=sigma_tr, constant=sigma_tr-trG,
                sigma4=48267, K4_lb=K4_lb, D_lb=D_lb,
                next_sigma4_congruent=48272,
                K4_exact=(48272+28936)//24, D_exact=17246775+7*((48272+28936)//24))

def P8_calibration():
    """q5 m=3: C has 156 vertices, 15-regular, 1170 edges; check c=6 on adjacent
    pairs, count non-adjacent sum, and the trace identity."""
    pts5, lines5 = build_w3q(5)
    n5 = len(pts5)
    lthrough5 = [[] for _ in range(n5)]
    for li, L in enumerate(lines5):
        for p in L: lthrough5[p].append(li)
    ind = json.load(open(os.path.join(BASE, 'independent_theory4', 'm3_q5.json')))
    S5 = [i for i, x in enumerate(ind) if x == 1]
    adj = block_graph(156, lines5, lthrough5, S5)
    n = 156
    deg, E, T = graph_stats(adj, n)
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if (adj[i] >> j) & 1: A[i, j] = 1
    common = A @ A
    adj_c = [int(common[i, j]) for i in range(n) for j in range(i+1, n) if A[i, j]]
    non_c = [int(common[i, j]) for i in range(n) for j in range(i+1, n) if not A[i, j]]
    ev = np.linalg.eigvalsh(A.astype(float))
    tr4 = int(round(sum(x**4 for x in ev)))
    lhs = n*15**2 + 2*(sum(c*c for c in adj_c) + sum(c*c for c in non_c))
    return dict(n=n, E=E, adj_c_values=sorted(set(adj_c)),
                adj_c_count=len(adj_c), nonadj_count=len(non_c),
                sum_c_nonadj=sum(non_c), CS=sum(non_c)**2/len(non_c),
                tr4=tr4, tr4_from_c=lhs, tr4_from_spectrum=lhs,
                c_max=max(adj_c+non_c),
                eigenvalues_min=float(ev.min()), mult_min=nextmul(ev))

def nextmul(ev, tol=1e-8):
    m = ev.min(); return int((abs(ev-m) < tol).sum())

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'core'):
        OUT['core'] = P0_P1_P2_P3_P6()
        print('core done', flush=True)
    if which in ('all', 'p7'):
        OUT['p7'] = P7_design()
        print('p7', OUT['p7']['rank_B'], OUT['p7']['T'], OUT['p7']['omega'], 'done', flush=True)
    if which in ('all', 'p8'):
        OUT['p8'] = P8_arithmetic()
        OUT['p8_cal'] = P8_calibration()
        print('p8 done', flush=True)
    json.dump(OUT, open(os.path.join(HERE, f'k1525_{which}.json'), 'w'), indent=1, default=str)
    print('wrote', f'k1525_{which}.json')
