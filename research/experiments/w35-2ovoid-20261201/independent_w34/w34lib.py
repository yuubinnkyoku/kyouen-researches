"""W(3,4) = GQ(4,4): board construction, exact checks, constant-intersection DFS.

Model
-----
GF(4) = GF(2)[a]/(a^2+a+1), elements encoded as integers 0,1,2,3 with
2 = a, 3 = a+1.  Addition is XOR (characteristic 2, so '-' == '+').
Points: the 85 one-dimensional subspaces of GF(4)^4.
B(x,y) = x0*y1 + x1*y0 + x2*y3 + x3*y2   (alternating, nondegenerate).
Lines: the 85 totally isotropic 2-spaces (5 points each).
"""
import itertools
import time
from math import comb

MUL = [[0, 0, 0, 0],
       [0, 1, 2, 3],
       [0, 2, 3, 1],
       [0, 3, 1, 2]]
INV = [0, 1, 3, 2]


def normalize(v):
    for x in v:
        if x:
            i = INV[x]
            return (MUL[i][v[0]], MUL[i][v[1]], MUL[i][v[2]], MUL[i][v[3]])
    raise ValueError("zero vector")


def vadd(u, v):
    return (u[0] ^ v[0], u[1] ^ v[1], u[2] ^ v[2], u[3] ^ v[3])


def vmul(c, v):
    return (MUL[c][v[0]], MUL[c][v[1]], MUL[c][v[2]], MUL[c][v[3]])


def B_coords(x, y):
    return (MUL[x[0]][y[1]] ^ MUL[x[1]][y[0]]
            ^ MUL[x[2]][y[3]] ^ MUL[x[3]][y[2]])


def build_board():
    """Enumerate the 85 points and 85 totally isotropic lines."""
    seen = {}
    pts = []
    for v in itertools.product(range(4), repeat=4):
        if v == (0, 0, 0, 0):
            continue
        w = normalize(v)
        if w not in seen:
            seen[w] = len(pts)
            pts.append(w)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    gram = [[B_coords(pts[i], pts[j]) for j in range(n)] for i in range(n)]
    adj = [[0] * n for _ in range(n)]
    for i in range(n):
        gi = gram[i]
        ri = adj[i]
        for j in range(n):
            if i != j and gi[j] == 0:
                ri[j] = 1
    lines_set = set()
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            if gram[i][j] == 0:
                pj = pts[j]
                span = set()
                for a in range(4):
                    for b in range(4):
                        if a or b:
                            span.add(idx[normalize(vadd(vmul(a, pi), vmul(b, pj)))])
                if len(span) != 5:
                    raise AssertionError("isotropic span has %d points" % len(span))
                lines_set.add(tuple(sorted(span)))
    lines = sorted(lines_set)
    point_lines = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            point_lines[p].append(li)
    return {"points": pts, "index": idx, "gram": gram, "adj": adj,
            "lines": lines, "point_lines": point_lines}


def verify_board(bd):
    """Return a dict of verified structural facts (all must be True)."""
    pts = bd["points"]
    lines = bd["lines"]
    pl = bd["point_lines"]
    gram = bd["gram"]
    adj = bd["adj"]
    n = len(pts)
    NL = len(lines)
    out = {}
    out["n_points"] = n
    out["n_lines"] = NL
    out["points_distinct_normalized"] = len(set(pts)) == n
    out["gram_alternating"] = all(gram[i][i] == 0 for i in range(n))
    out["gram_symmetric"] = all(gram[i][j] == gram[j][i] for i in range(n) for j in range(n))
    out["line_sizes"] = sorted(set(len(L) for L in lines))
    out["point_degrees"] = sorted(set(len(x) for x in pl))
    out["total_incidences"] = sum(len(L) for L in lines)

    # any two points on at most one line; every pair inside a line is isotropic
    pair_count = {}
    line_ok = True
    for L in lines:
        for p in L:
            for q in L:
                if p < q:
                    pair_count[(p, q)] = pair_count.get((p, q), 0) + 1
    out["pairs_on_at_most_one_line"] = max(pair_count.values()) <= 1
    out["pairs_on_exactly_one_line"] = sum(1 for c in pair_count.values() if c == 1)
    out["all_line_pairs_isotropic"] = all(gram[p][q] == 0 for L in lines for p in L for q in L)
    out["all_lines_cliques"] = all(adj[p][q] == 1 for L in lines for p in L for q in L if p != q)

    # line intersections
    max_inter = 0
    for i in range(NL):
        si = set(lines[i])
        for j in range(i + 1, NL):
            k = len(si & set(lines[j]))
            if k > max_inter:
                max_inter = k
    out["max_line_intersection"] = max_inter
    out["lines_meet_at_most_one_point"] = max_inter <= 1

    # orthogonality degrees (nondegeneracy)
    deg = [sum(gram[i][j] == 0 for j in range(n) if j != i) for i in range(n)]
    out["orthogonality_degrees"] = sorted(set(deg))

    # srg(85,20,3,5) checks on the collinearity graph
    adj_sets = [set(j for j in range(n) if adj[i][j]) for i in range(n)]
    out["srg_k"] = sorted(set(len(s) for s in adj_sets))
    lam = set()
    mu = set()
    for i in range(n):
        for j in range(i + 1, n):
            c = len(adj_sets[i] & adj_sets[j])
            if adj[i][j]:
                lam.add(c)
            else:
                mu.add(c)
    out["srg_lambda"] = sorted(lam)
    out["srg_mu"] = sorted(mu)

    # total number of 2-spaces in PG(3,4) should be 357; exactly 85 are isotropic
    idx = bd["index"]
    all_spans = set()
    noniso_spans = set()
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            span = set()
            for a in range(4):
                for b in range(4):
                    if a or b:
                        span.add(idx[normalize(vadd(vmul(a, pi), vmul(b, pj)))])
            key = tuple(sorted(span))
            all_spans.add(key)
            if gram[i][j] != 0:
                noniso_spans.add(key)
    out["total_2spaces"] = len(all_spans)
    out["nonisotropic_2spaces"] = len(noniso_spans)
    return out


# ---------------------------------------------------------------- exact ranks

def rank_q_bareiss(M):
    """Exact rank over Q by fraction-free (Bareiss) elimination with full pivoting."""
    A = [list(row) for row in M]
    n = len(A)
    m = len(A[0]) if n else 0
    rank = 0
    prev = 1
    for col in range(m):
        piv = None
        for c in range(col, m):
            for r in range(rank, n):
                if A[r][c] != 0:
                    piv = (r, c)
                    break
            if piv:
                break
        if piv is None:
            break
        r0, c0 = piv
        if r0 != rank:
            A[rank], A[r0] = A[r0], A[rank]
        if c0 != col:
            for r in range(n):
                A[r][col], A[r][c0] = A[r][c0], A[r][col]
        pv = A[rank][col]
        for r in range(rank + 1, n):
            arcol = A[r][col]
            for c in range(col + 1, m):
                A[r][c] = (A[r][c] * pv - arcol * A[rank][c]) // prev
            A[r][col] = 0
        prev = pv
        rank += 1
        if rank == n:
            break
    return rank


def rank_mod_p(M, p):
    """Rank over F_p (a lower bound for the rank over Q)."""
    A = [[x % p for x in row] for row in M]
    n = len(A)
    m = len(A[0]) if n else 0
    rank = 0
    for col in range(m):
        piv = -1
        for r in range(rank, n):
            if A[r][col]:
                piv = r
                break
        if piv < 0:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        for c in range(col, m):
            A[rank][c] = A[rank][c] * inv % p
        for r in range(rank + 1, n):
            f = A[r][col]
            if f:
                for c in range(col, m):
                    A[r][c] = (A[r][c] - f * A[rank][c]) % p
        rank += 1
        if rank == n:
            break
    return rank


def mat_mul(A, B):
    BT = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col)) for col in BT] for row in A]


def mat_sub_scalar(A, s):
    n = len(A)
    return [[A[i][j] - (s if i == j else 0) for j in range(n)] for i in range(n)]


def mat_add_scalar(A, s):
    n = len(A)
    return [[A[i][j] + (s if i == j else 0) for j in range(n)] for i in range(n)]


def incidence_matrix(bd):
    n = len(bd["points"])
    NL = len(bd["lines"])
    N = [[0] * NL for _ in range(n)]
    for li, L in enumerate(bd["lines"]):
        for p in L:
            N[p][li] = 1
    return N


# ---------------------------------------------------------------- DFS search

def constant_sets(m, bd, cap=120.0, fix_point=None, example_limit=1):
    """Enumerate all point sets meeting every line in exactly m points.

    DFS with unit propagation on line counts.  Branch on the most constrained
    line, choose the required number of its free points.

    Returns dict with count, complete flag, nodes, seconds, examples.
    """
    t0 = time.time()
    deadline = t0 + cap
    lines = bd["lines"]
    point_lines = bd["point_lines"]
    n = len(bd["points"])
    NL = len(lines)
    target = 17 * m
    COMB = [[comb(i, j) if j <= i else 0 for j in range(7)] for i in range(7)]

    ones = [0] * NL
    freec = [5] * NL
    pstate = [0] * n
    count = 0
    nodes = 0
    aborted = False
    examples = []

    def propagate(o, f, ps, q):
        while q:
            l = q.pop()
            ol = o[l]
            fl = f[l]
            if ol > m or ol + fl < m:
                return False
            if ol == m:
                for p in lines[l]:
                    if ps[p] == 0:
                        ps[p] = -1
                        for ll in point_lines[p]:
                            f[ll] -= 1
                            if f[ll] < 0 or o[ll] + f[ll] < m:
                                return False
                            q.append(ll)
            elif ol + fl == m:
                for p in lines[l]:
                    if ps[p] == 0:
                        ps[p] = 1
                        for ll in point_lines[p]:
                            o[ll] += 1
                            f[ll] -= 1
                            if o[ll] > m or o[ll] + f[ll] < m:
                                return False
                            q.append(ll)
        return True

    def rec(o, f, ps, ctot, ftot):
        nonlocal count, nodes, aborted
        nodes += 1
        if (nodes & 2047) == 0 and time.time() > deadline:
            aborted = True
            return
        if ctot > target or ctot + ftot < target:
            return
        best = -1
        bestkey = 1 << 60
        for l in range(NL):
            ol = o[l]
            if ol < m:
                key = COMB[f[l]][m - ol]
                if key < bestkey:
                    bestkey = key
                    best = l
                    if key == 1:
                        break
        if best < 0:
            count += 1
            if len(examples) < example_limit:
                examples.append(tuple(i for i in range(n) if ps[i] == 1))
            return
        l = best
        need = m - o[l]
        freep = [p for p in lines[l] if ps[p] == 0]
        for combi in itertools.combinations(freep, need):
            o2 = o[:]
            f2 = f[:]
            ps2 = ps[:]
            q = []
            ok = True
            c2 = ctot
            for p in freep:
                if p in combi:
                    ps2[p] = 1
                    c2 += 1
                    for ll in point_lines[p]:
                        o2[ll] += 1
                        f2[ll] -= 1
                        if o2[ll] > m or o2[ll] + f2[ll] < m:
                            ok = False
                            break
                        q.append(ll)
                else:
                    ps2[p] = -1
                    for ll in point_lines[p]:
                        f2[ll] -= 1
                        if f2[ll] < 0 or o2[ll] + f2[ll] < m:
                            ok = False
                            break
                        q.append(ll)
                if not ok:
                    break
            if not ok:
                continue
            if propagate(o2, f2, ps2, q):
                # recompute totals from state: propagation itself may set points to 1
                c2 = 0
                ft2 = 0
                for x in ps2:
                    if x == 1:
                        c2 += 1
                    elif x == 0:
                        ft2 += 1
                rec(o2, f2, ps2, c2, ft2)
            if aborted:
                return

    if fix_point is not None:
        pstate[fix_point] = 1
        ok = True
        init_q = []
        for ll in point_lines[fix_point]:
            ones[ll] += 1
            freec[ll] -= 1
            if ones[ll] > m or ones[ll] + freec[ll] < m:
                ok = False
                break
            init_q.append(ll)
        if ok and propagate(ones, freec, pstate, init_q):
            c0 = 0
            ft0 = 0
            for x in pstate:
                if x == 1:
                    c0 += 1
                elif x == 0:
                    ft0 += 1
            rec(ones, freec, pstate, c0, ft0)
        # if not ok: propagation proved infeasibility -> count stays 0, complete
    else:
        rec(ones, freec, pstate, 0, n)

    return {"m": m, "count": count, "complete": not aborted, "nodes": nodes,
            "seconds": time.time() - t0, "examples": examples,
            "fix_point": fix_point}


def intersection_histogram(S, bd):
    Sset = set(S)
    hist = [0] * 6
    for L in bd["lines"]:
        hist[sum(1 for p in L if p in Sset)] += 1
    return hist


def is_constant(S, m, bd):
    return all(sum(1 for p in L if p in S) == m for L in bd["lines"])
