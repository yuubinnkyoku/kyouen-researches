"""Independent invariant / orbit toolkit for 2-ovoids of W(3,5) = GQ(5,5).

Written from scratch for this experiment (no repo module imported).

Board
-----
points : 156 one-dimensional subspaces of F_5^4, labelled lexicographically by
         their canonical representative (first nonzero coordinate scaled to 1),
         exactly the labelling used by
         research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json
         and by research/experiments/w35-2ovoid-20261201/independent_struct/.
lines  : the 156 totally isotropic 2-spaces (6 points each) of the alternating
         form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5).

Invariants computed for a 2-ovoid O (52 points):
  * induced collinearity graph Gamma(O): vertices O, one edge per line
    (every line meets O in exactly 2 points) -> 6-regular, 156 edges.
  * common-neighbour histogram of Gamma(O) over all C(52,2) vertex pairs.
  * number of (unoriented, simple) 4-cycles of Gamma(O).
  * |Aut(Gamma(O))|, and the automorphisms themselves (backtracking search with
    WL colour refinement and individualisation).
  * setwise stabiliser in Sp(4,5): every stabiliser element induces an
    automorphism of Gamma(O); conversely for each automorphism sigma of Gamma(O)
    we solve for a symplectic matrix M with M p_i = lambda_i sigma(p_i) on a
    basis p_1..p_4 of F_5^4 taken inside O (all 4^4 scalar vectors are tried;
    M = T P^{-1} is then forced).  The matrices found are exactly the setwise
    stabiliser in Sp(4,5), so |Stab_Sp| is obtained exactly, and the orbit
    sizes follow from orbit-stabiliser:
        |orbit| = 9360000 / |Stab_Sp| = 4680000 / |Stab_PSp|.
    An independent orbit BFS over the 12 symplectic generators (separate script)
    is used as a cross-check.
"""
import itertools
import json
import os
from collections import Counter, defaultdict

Q = 5
RUN = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(RUN, "..", "..", "..", ".."))
STORED_PATH = os.path.join(REPO, "research", "experiments",
                           "cis-constant-intersection-20261201", "output",
                           "w35_ovoid.json")
STAGE_SECOND_PATH = os.path.join(REPO, "research", "experiments",
                                 "w35-2ovoid-20261201", "independent_struct",
                                 "stage_second.json")
RESULT_PATH = os.path.join(REPO, "research", "experiments",
                           "w35-2ovoid-20261201", "independent_struct",
                           "result.json")
ORDER_SP = 9360000
ORDER_PSP = 4680000


# ----------------------------------------------------------------- board
def canon(v):
    for i in range(4):
        if v[i] % Q:
            inv = pow(v[i] % Q, -1, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero vector")


def Bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build_board():
    reps = sorted({canon(v) for v in itertools.product(range(Q), repeat=4)
                   if any(v)})
    idx = {r: i for i, r in enumerate(reps)}
    n = len(reps)
    lines = set()
    for i in range(n):
        u = reps[i]
        for j in range(i + 1, n):
            w = reps[j]
            if Bform(u, w):
                continue
            pts = frozenset(
                idx[canon(tuple((a * u[t] + b * w[t]) % Q for t in range(4)))]
                for a in range(Q) for b in range(Q) if a or b)
            if len(pts) == Q + 1:
                lines.add(pts)
    lines = sorted(lines, key=lambda s: sorted(s))
    bop = [[] for _ in range(n)]
    for bi, b in enumerate(lines):
        for p in b:
            bop[p].append(bi)
    return dict(reps=reps, idx=idx, lines=lines, bop=bop, npts=n, nb=len(lines))


BOARD = build_board()
REPS = BOARD["reps"]
LINES = BOARD["lines"]
BOP = BOARD["bop"]
NPTS = BOARD["npts"]
NLINES = BOARD["nb"]
assert NPTS == 156 and NLINES == 156


def line_counts(S):
    S = set(S)
    h = Counter(len(S & L) for L in LINES)
    return {int(k): int(h[k]) for k in sorted(h)}


def is_2ovoid(S):
    S = set(S)
    return len(S) == 52 and all(len(S & L) == 2 for L in LINES)


# --------------------------------------------------- induced collinearity graph
def induced_graph(S):
    """Adjacency bitmasks on the 52 points of S, one edge per ambient line."""
    Sl = sorted(S)
    loc = {p: i for i, p in enumerate(Sl)}
    adj = [0] * 52
    edges = []
    for L in LINES:
        inter = sorted(L & set(Sl))
        assert len(inter) == 2, (len(inter), inter)
        a, b = loc[inter[0]], loc[inter[1]]
        adj[a] |= 1 << b
        adj[b] |= 1 << a
        edges.append((a, b))
    return Sl, loc, adj, edges


def graph_invariants(adj):
    n = len(adj)
    deg = [bin(a).count("1") for a in adj]
    cn_hist = Counter()
    four = 0
    for u in range(n):
        au = adj[u]
        for v in range(u + 1, n):
            c = bin(au & adj[v]).count("1")
            cn_hist[c] += 1
            four += c * (c - 1) // 2
    return dict(
        n_vertices=n,
        degrees=sorted(set(deg)),
        n_edges=sum(deg) // 2,
        triangles=sum(bin(adj[u] & adj[v] & adj[w]).count("1")
                      for u in range(n) for v in range(u + 1, n)
                      for w in range(v + 1, n)) if n <= 60 else None,
        common_neighbour_hist={int(k): int(cn_hist[k]) for k in sorted(cn_hist)},
        n_common_neighbour_pairs=int(sum(cn_hist.values())),
        four_cycles=four // 2,
    )


def triangles_fast(adj):
    t = 0
    for u in range(len(adj)):
        a = adj[u]
        v = u + 1
        while a >> v:
            if a >> v & 1:
                t += bin(adj[u] & adj[v]).count("1") if v > u else 0
            v += 1
    return t // 3


# ------------------------------------------------------- automorphism group
def wl_colours(adj, init):
    """Stable 1-WL colouring; init is a list of hashable initial colours."""
    n = len(adj)
    cols = list(init)
    while True:
        sig = []
        for v in range(n):
            nb = tuple(sorted(cols[u] for u in range(n) if adj[v] >> u & 1))
            sig.append((cols[v], nb))
        uniq = {}
        new = []
        for s in sig:
            if s not in uniq:
                uniq[s] = len(uniq)
            new.append(uniq[s])
        if len(set(new)) == len(set(cols)):
            return new
        cols = new


def _refine(adj, cols):
    """Stable 1-WL refinement of an arbitrary (e.g. union) graph."""
    n = len(adj)
    while True:
        sig = []
        for v in range(n):
            nb = tuple(sorted(cols[u] for u in range(n) if adj[v] >> u & 1))
            sig.append((cols[v], nb))
        uniq = {}
        new = []
        for s in sig:
            if s not in uniq:
                uniq[s] = len(uniq)
            new.append(uniq[s])
        if len(set(new)) == len(set(cols)):
            return new
        cols = new


def automorphisms(adj, node_cap=2_000_000):
    """All automorphisms of the graph as tuples sigma with sigma[v] = image.

    Search: individualisation / refinement on the disjoint union of two copies
    of the graph, so colour ids are shared between the copies; a partial map
    v_i -> w_i survives only if the refined partitions of the two copies stay
    comparable (equal class sizes) and each image preserves adjacency.
    """
    n = len(adj)
    base_cols = wl_colours(adj, [0] * n)
    # base order: repeatedly individualise one vertex of a smallest non-singleton
    # class of the refined colouring of the single graph
    cols = list(base_cols)
    order = []
    nxt = max(cols) + 1
    while len(order) < n:
        classes = defaultdict(list)
        for v in range(n):
            classes[cols[v]].append(v)
        big = [c for c in classes if len(classes[c]) > 1]
        if big:
            v = min(classes[min(big, key=lambda c: len(classes[c]))])
        else:
            v = min(v for v in range(n) if v not in order)
        order.append(v)
        cols[v] = nxt
        nxt += 1
        cols = _refine(adj, cols)
    # disjoint union of two copies: copy A = 0..n-1, copy B = n..2n-1
    uadj = [0] * (2 * n)
    for v in range(n):
        uadj[v] |= adj[v]
        uadj[n + v] |= adj[v] << n
    base2 = list(base_cols) + list(base_cols)
    result = []
    nodes = [0]

    def dfs(k, pairs, ucols, used):
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError("automorphism search exceeded node cap")
        if k == n:
            sigma = [0] * n
            for a, b in pairs:
                sigma[a] = b
            result.append(tuple(sigma))
            return
        v = order[k]
        target = ucols[v]
        for w in range(n):
            if w in used or ucols[n + w] != target:
                continue
            bw = 1 << w
            ok = True
            for a, b in pairs:
                if ((adj[v] >> a) & 1) != ((adj[w] >> b) & 1):
                    ok = False
                    break
            if not ok:
                continue
            nc = list(ucols)
            tag = max(nc) + 1
            nc[v] = tag
            nc[n + w] = tag
            nc = _refine(uadj, nc)
            ca = Counter(nc[:n])
            cb = Counter(nc[n:])
            if ca != cb:
                continue
            dfs(k + 1, pairs + [(v, w)], nc, used | {w})

    dfs(0, [], base2, frozenset())
    return result


# ------------------------------------------------------------ linear algebra
def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % Q for j in range(4)]
            for i in range(4)]


def mat_inv(A):
    M = [[A[i][j] % Q for j in range(4)] + [1 if i == j else 0 for j in range(4)]
         for i in range(4)]
    for c in range(4):
        piv = next(r for r in range(c, 4) if M[r][c] % Q)
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c] % Q, -1, Q)
        M[c] = [(x * inv) % Q for x in M[c]]
        for r in range(4):
            if r != c and M[r][c] % Q:
                f = M[r][c] % Q
                M[r] = [(M[r][j] - f * M[c][j]) % Q for j in range(8)]
    return [row[4:] for row in M]


J = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
J = [[x % Q for x in row] for row in J]


def is_symplectic(M):
    Mt = [[M[j][i] for j in range(4)] for i in range(4)]
    return mat_mul(mat_mul(M, J), Mt) == J


def apply_point(M, p):
    v = REPS[p]
    w = tuple(sum(M[i][j] * v[j] for j in range(4)) % Q for i in range(4))
    return BOARD["idx"][canon(w)]


def perm_on_points(M):
    return [apply_point(M, p) for p in range(NPTS)]


def rank_mod5(vecs):
    rows = [list(v) for v in vecs]
    rank = 0
    for c in range(4):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][c] % Q:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][c] % Q, -1, Q)
        rows[rank] = [(x * inv) % Q for x in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][c] % Q:
                f = rows[r][c] % Q
                rows[r] = [(rows[r][j] - f * rows[rank][j]) % Q for j in range(4)]
        rank += 1
    return rank


def basis_inside(S):
    chosen = []
    for p in sorted(S):
        if rank_mod5([REPS[q] for q in chosen] + [REPS[p]]) > len(chosen):
            chosen.append(p)
        if len(chosen) == 4:
            return chosen
    raise RuntimeError("no basis inside set")


def symplectic_stabiliser(S, autos):
    """Exact setwise stabiliser in Sp(4,5) as a set of matrix tuples."""
    Sset = set(S)
    basis = basis_inside(S)
    P = [[REPS[p][i] for p in basis] for i in range(4)]   # columns = basis
    Pinv = mat_inv(P)
    mats = set()
    for sigma in autos:
        Sl = sorted(Sset)
        loc = {p: i for i, p in enumerate(Sl)}
        for lam in itertools.product(range(1, Q), repeat=4):
            T = [[(lam[i] * REPS[Sl[sigma[loc[basis[i]]]]][r]) % Q
                  for i in range(4)] for r in range(4)]
            M = mat_mul(T, Pinv)
            if not is_symplectic(M):
                continue
            perm = perm_on_points(M)
            if set(perm[p] for p in Sl) != Sset:
                continue
            mats.add(tuple(tuple(row) for row in M))
    return mats


# ------------------------------------------------------------------- analysis
def analyse(S):
    assert is_2ovoid(S), "not a 2-ovoid"
    Sl, loc, adj, edges = induced_graph(S)
    inv = graph_invariants(adj)
    inv["triangles"] = triangles_fast(adj)
    autos = automorphisms(adj)
    inv["aut_order"] = len(autos)
    mats = symplectic_stabiliser(S, autos)
    stab_sp = len(mats)
    minus_I = tuple(tuple((-1 if i == j else 0) % Q for j in range(4))
                    for i in range(4))
    return dict(
        size=len(S),
        line_hist=line_counts(S),
        invariants=inv,
        aut_order=len(autos),
        automorphisms=autos,
        matrices=mats,
        minus_I_in_stab=minus_I in mats,
        stabiliser_Sp=stab_sp,
        stabiliser_PSp=stab_sp // 2,
        orbit_size_Sp=ORDER_SP // stab_sp,
        orbit_size_PSp=ORDER_PSP // (stab_sp // 2),
        induced_edges=len(edges),
        points=sorted(S),
    )


def load_examples():
    with open(STORED_PATH, encoding="utf-8") as fh:
        stored = json.load(fh)
    stored_pts = sorted(stored["points"])
    with open(STAGE_SECOND_PATH, encoding="utf-8") as fh:
        stage = json.load(fh)
    news = [sorted(x) for x in stage["found"]]
    assert len(news) == 5
    return stored, stored_pts, news, stage


if __name__ == "__main__":
    import time
    t0 = time.time()
    b = BOARD
    # board verification
    assert b["npts"] == 156 and b["nb"] == 156
    assert all(len(L) == 6 for L in LINES)
    assert all(len(bop) == 6 for bop in BOP)
    pair_hits = Counter()
    for L in LINES:
        for u, v in itertools.combinations(sorted(L), 2):
            pair_hits[(u, v)] += 1
    assert set(pair_hits.values()) == {1}, "a point pair on two lines"
    assert len(pair_hits) == 156 * 15
    # alternating form sanity
    for u in REPS[:40]:
        assert Bform(u, u) == 0
    stored, stored_pts, news, stage = load_examples()
    print("board ok", b["npts"], b["nb"], "pairs", len(pair_hits))
    print("stored 2ovoid", is_2ovoid(stored_pts), line_counts(stored_pts))
    for i, s in enumerate(news):
        print("new", i + 1, is_2ovoid(s), line_counts(s),
              "|O cap new|", len(set(s) & set(stored_pts)))
    print("seconds", round(time.time() - t0, 2))
