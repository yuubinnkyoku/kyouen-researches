"""Core exact routines: board construction, exact rank over Q, spectra, and
exact enumeration of constant-intersection point sets (CIS) for
generalized quadrangles GQ(q,q).

Independent re-derivation (no repo code imported).  All algebra is exact
(Fraction / integer) unless explicitly marked "numeric".
"""
import itertools
import time
from fractions import Fraction


# ---------------------------------------------------------------- exact rank
def rref_q(mat, ncols=None, want_kernel=False):
    """Exact reduced row echelon form over Q.

    mat : list of rows (ints/Fractions).  Returns (rank, pivot_cols, rref_rows,
    kernel_basis) where kernel_basis is a list of integer/Fraction vectors
    z with mat*z = 0 (only if want_kernel).
    """
    M = [[Fraction(x) for x in row] for row in mat]
    if ncols is None:
        ncols = len(M[0]) if M else 0
    nrows = len(M)
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        rowr = M[r]
        if pv != 1:
            inv = Fraction(1, 1) / pv
            for j in range(c, ncols):
                if rowr[j] != 0:
                    rowr[j] = rowr[j] * inv
        for i in range(nrows):
            if i == r:
                continue
            f = M[i][c]
            if f != 0:
                rowi = M[i]
                for j in range(c, ncols):
                    if rowr[j] != 0:
                        rowi[j] = rowi[j] - f * rowr[j]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    rank = r
    ker = []
    if want_kernel:
        free = [c for c in range(ncols) if c not in set(pivots)]
        for fc in free:
            z = [Fraction(0)] * ncols
            z[fc] = Fraction(1)
            for i, pc in enumerate(pivots):
                z[pc] = -M[i][fc]
            ker.append(z)
    return rank, pivots, M, ker


def rank_q(mat, ncols=None):
    return rref_q(mat, ncols=ncols)[0]


# ------------------------------------------------------------ the 3 boards
def build_doily():
    """GQ(2,2) (doily): points = 15 pairs from {1..6};
    blocks = 15 partitions of {1..6} into three pairs."""
    labels = [frozenset(c) for c in itertools.combinations(range(1, 7), 2)]
    idx = {lb: i for i, lb in enumerate(labels)}
    blocks = set()
    items = list(range(1, 7))

    def matchings(rem):
        if not rem:
            yield []
            return
        a = rem[0]
        for k in range(1, len(rem)):
            b = rem[k]
            rest = rem[1:k] + rem[k + 1:]
            for m in matchings(rest):
                yield [frozenset((a, b))] + m

    for m in matchings(tuple(items)):
        blocks.add(frozenset(idx[p] for p in m))
    blocks = sorted(blocks, key=lambda s: sorted(s))
    return labels, [sorted(b) for b in blocks]


def canon_vec(v, q):
    for i in range(4):
        if v[i] % q:
            inv = pow(v[i], -1, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def formB(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build_W(q):
    """W(3,q): points = 1-spaces of F_q^4, blocks = totally isotropic 2-spaces
    w.r.t. the alternating form B(x,y)=x0y1-x1y0+x2y3-x3y2."""
    seen = {}
    for v in itertools.product(range(q), repeat=4):
        if any(v):
            seen.setdefault(canon_vec(v, q), None)
    reps = sorted(seen)
    idx = {r: i for i, r in enumerate(reps)}
    lines = {}
    for i in range(len(reps)):
        u = reps[i]
        for j in range(i + 1, len(reps)):
            w = reps[j]
            if formB(u, w, q) != 0:
                continue
            pts = set()
            for a in range(q):
                for b in range(q):
                    if a or b:
                        v = tuple((a * u[t] + b * w[t]) % q for t in range(4))
                        pts.add(idx[canon_vec(v, q)])
            key = frozenset(pts)
            lines[key] = None
    blocks = sorted((sorted(s) for s in lines), key=lambda s: s)
    return reps, blocks


# ------------------------------------------------------------- verification
def verify_board(name, labels, blocks, q):
    v = len(labels)
    b = len(blocks)
    kset = {len(x) for x in blocks}
    bop = [[] for _ in range(v)]
    for bi, blk in enumerate(blocks):
        for p in blk:
            bop[p].append(bi)
    rset = {len(x) for x in bop}
    # pairs of points on a common block
    paircount = {}
    for blk in blocks:
        for a, c in itertools.combinations(blk, 2):
            paircount[(a, c)] = paircount.get((a, c), 0) + 1
    max_pair = max(paircount.values()) if paircount else 0
    # pairs of blocks meeting in a point
    blockpair = {}
    for bi, blk in enumerate(blocks):
        for p in blk:
            for bj in bop[p]:
                if bj > bi:
                    blockpair[(bi, bj)] = blockpair.get((bi, bj), 0) + 1
    max_blockpair = max(blockpair.values()) if blockpair else 0
    # GQ axiom: p not on B  =>  exactly one point of B collinear with p
    axiom_ok = True
    bsets = [set(x) for x in blocks]
    for p in range(v):
        onb = set(bop[p])
        for bi, B in enumerate(bsets):
            if bi in onb:
                continue
            cnt = 0
            for pp in B:
                # pp collinear with p  <=> common block
                if set(bop[pp]) & onb:
                    cnt += 1
            if cnt != 1:
                axiom_ok = False
                break
        if not axiom_ok:
            break
    info = dict(v=v, b=b, k=sorted(kset), r=sorted(rset),
                max_pair_on_common_block=max_pair,
                max_blocks_through_point_pair=max_blockpair,
                gq_axiom_ok=axiom_ok,
                expect_v=(q + 1) * (q * q + 1), expect_k=q + 1)
    return info, bop


def collinearity_graph(v, blocks):
    adj = [set() for _ in range(v)]
    for blk in blocks:
        for a, c in itertools.combinations(blk, 2):
            adj[a].add(c)
            adj[c].add(a)
    return adj


def srg_params(adj):
    v = len(adj)
    degs = {len(a) for a in adj}
    k = len(adj[0])
    lam, mu = set(), set()
    for a in range(v):
        na = adj[a]
        for c in range(a + 1, v):
            common = len(na & adj[c])
            if c in na:
                lam.add(common)
            else:
                mu.add(common)
    return dict(v=v, degs=sorted(degs), k=k, lambda_=sorted(lam), mu=sorted(mu))


def spectrum_from_srg(v, k, lam, mu):
    """Eigenvalues of a srg(v,k,lam,mu):  k (mult 1) and roots of
    x^2 - (lam-mu) x + (mu-k) = 0, multiplicities from the trace equations."""
    import math
    A1 = -(lam - mu)      # coefficient of x
    A0 = (mu - k)         # constant term
    disc = A1 * A1 - 4 * A0
    assert disc >= 0, disc
    s = math.isqrt(disc)
    assert s * s == disc, (disc, "not a perfect square")
    r = Fraction(-A1 + s, 2)
    t = Fraction(-A1 - s, 2)
    # m_r + m_t = v-1 ; r*m_r + t*m_t = -k
    # solve exactly
    if r == t:
        m_r = Fraction(v - 1, 1)
        m_t = Fraction(0)
    else:
        m_t = Fraction(-k - r * (v - 1), t - r)
        m_r = (v - 1) - m_t
    return dict(eigenvalues=[[r, m_r], [t, m_t], [Fraction(k), Fraction(1)]])


def numeric_spectrum(adj):
    import numpy as np
    v = len(adj)
    M = np.zeros((v, v))
    for a in range(v):
        for c in adj[a]:
            M[a, c] = 1.0
    ev = np.linalg.eigvalsh(M)
    # cluster
    out = []
    for x in ev:
        if out and abs(out[-1][0] - x) < 1e-6:
            out[-1] = (out[-1][0], out[-1][1] + 1)
        else:
            out.append((float(x), 1))
    return out


# ------------------------------------------------- CIS: exact enumeration
def enum_cis(v, blocks, bop, k, t, cap=100000, deadline=None,
             collect_limit=25, node_cap=None):
    """Enumerate all 0/1 vectors x with |x cap B| = t for every block B.

    Block-driven DFS with full propagation: once a block is branched on, all
    its points become decided (need of them 1, the rest 0), which cascades.
    Returns dict with count, complete flag, sample solutions, node count.
    """
    nb = len(blocks)
    npts = v
    assign = [-1] * npts          # -1 undecided, 0 / 1
    c1 = [0] * nb                 # decided-1 count per block
    und = [set(b) for b in blocks]
    size_of = [len(b) for b in blocks]
    buckets = {}
    for bi in range(nb):
        buckets.setdefault(size_of[bi], set()).add(bi)
    trail = []
    state = dict(count=0, nodes=0, complete=False, truncated=False,
                 solutions=[], hit_deadline=False, hit_cap=False,
                 hit_nodes=False)
    BIG = k + 1

    def note_size(bi):
        old = size_of[bi]
        new = len(und[bi])
        if old == new:
            return
        buckets[old].discard(bi)
        buckets.setdefault(new, set()).add(bi)
        size_of[bi] = new

    def setv(p, val, q):
        if assign[p] != -1:
            return assign[p] == val
        assign[p] = val
        trail.append(p)
        for bi in bop[p]:
            if val == 1:
                c1[bi] += 1
            und[bi].discard(p)
            note_size(bi)
            q.append(bi)
        return True

    def propagate(q):
        while q:
            bi = q.pop()
            ones = c1[bi]
            u = und[bi]
            if ones > t:
                return False
            if ones + len(u) < t:
                return False
            if not u:
                continue
            if ones == t:
                for p in list(u):
                    if not setv(p, 0, q):
                        return False
            elif ones + len(u) == t:
                for p in list(u):
                    if not setv(p, 1, q):
                        return False
        return True

    nfree = sum(1 for p in range(npts) if not bop[p])
    free_mult = 1 << nfree
    state["nfree"] = nfree

    # propagate the empty assignment first (catches impossible t immediately)
    if not propagate(list(range(nb))):
        state["complete"] = True
        return state

    def dfs():
        state["nodes"] += 1
        # smallest non-empty open block
        cur = 1
        while cur <= k and not buckets.get(cur):
            cur += 1
        if cur > k:
            state["count"] += free_mult
            if len(state["solutions"]) < collect_limit:
                state["solutions"].append(
                    tuple(i for i in range(npts) if assign[i] == 1))
            if state["count"] >= cap:
                state["hit_cap"] = True
            return
        bi = next(iter(buckets[cur]))
        need = t - c1[bi]
        cand = sorted(und[bi])
        mark = len(trail)
        for chosen in itertools.combinations(cand, need):
            ch = set(chosen)
            q = []
            ok = True
            for p in cand:
                if not setv(p, 1 if p in ch else 0, q):
                    ok = False
                    break
            if ok and propagate(q):
                dfs()
            while len(trail) > mark:
                p = trail.pop()
                val = assign[p]
                assign[p] = -1
                for bj in bop[p]:
                    if val == 1:
                        c1[bj] -= 1
                    und[bj].add(p)
                    note_size(bj)
            if state["hit_cap"] or state["truncated"]:
                return
            if deadline is not None and time.time() > deadline:
                state["hit_deadline"] = True
                state["truncated"] = True
                return
            if node_cap is not None and state["nodes"] > node_cap:
                state["hit_nodes"] = True
                state["truncated"] = True
                return

    dfs()
    state["complete"] = not state["truncated"]
    return state
