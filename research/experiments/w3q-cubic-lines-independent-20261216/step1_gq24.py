"""Step 1.  Build the GQ(2,4) point graph (srg(27,10,1,5)) two independent ways.

Route A (primary): Hermitian variety H(3,4) in PG(3,4) = GQ(4,2).
  * ambient space F_4^4, Hermitian form h(x,y) = sum_i conj(x_i) y_i, conj = Frobenius x->x^2
  * points  = the 45 isotropic 1-dimensional F_4-subspaces   (expected (q^2+1)(q^3+1) = 45)
  * lines   = the 27 totally isotropic 2-dimensional F_4-subspaces (expected (q+1)(q^3+1) = 27)
  * DUAL: points of the dual = the 27 lines of H(3,4),
          two dual points are collinear  <=>  the two lines meet.
  * the dual of GQ(4,2) is GQ(2,4).

Route B (cross-check): the 27 lines of the smooth cubic surface
      F: x1^3 + x2^3 + x3^3 + x4^3 = 0  over F_25 (char 5, zeta_3 in F_25),
   adjacency = meeting.  Classical fact: the 27 lines and the 45 tritangent
   planes form GQ(2,4) (3 lines per plane, 5 planes per line), so the meeting
   graph must be srg(27,10,1,5) and the skewness graph (the Schlafli graph)
   srg(27,16,10,8).  NOTE: I initially assumed the opposite labelling
   (meeting = Schlafli); the computation corrected it, see step1_out.txt.

All arithmetic is exact (integers / finite fields).  No floating point.
"""

from itertools import combinations, product
import time
from util_fields import GF4_MUL, GF4_ADD, gf4_sq, gf4_name, gf25_name

LINE = "-" * 78
T0 = time.time()


def log(*a):
    print("[%6.1fs]" % (time.time() - T0), *a)


# ======================================================================
# generic graph helpers (exact integer arithmetic)
# ======================================================================
def params(adj):
    """(n, regular?, k, lambda-set, mu-set) by direct counting."""
    n = len(adj)
    for v in range(n):
        assert not (adj[v] >> v) & 1, "loop at %d" % v
        for w in range(n):
            assert ((adj[v] >> w) & 1) == ((adj[w] >> v) & 1), "asymmetric edge"
    degs = {bin(adj[v]).count("1") for v in range(n)}
    lam, mu = set(), set()
    for v, w in combinations(range(n), 2):
        c = bin(adj[v] & adj[w]).count("1")
        (lam if (adj[v] >> w) & 1 else mu).add(c)
    return dict(n=n, degrees=degs, k=bin(adj[0]).count("1"), lam=lam, mu=mu)


def matmul(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(n):
                    Ci[j] += a * Bk[j]
    return C


def srg_verify(adj, name, expect=None):
    """Full verification that adj is the adjacency matrix of an srg, exactly."""
    p = params(adj)
    n = p["n"]
    reg = len(p["degrees"]) == 1
    k = p["k"]
    lam_ok = len(p["lam"]) == 1
    mu_ok = len(p["mu"]) == 1
    lam = next(iter(p["lam"])) if lam_ok else None
    mu = next(iter(p["mu"])) if mu_ok else None
    out = dict(name=name, n=n, regular=reg, k=k if reg else None,
               lam=lam, mu=mu)
    assert reg and lam_ok and mu_ok, ("not strongly regular", p)
    # exact srg matrix identity  A^2 = k I + lam A + mu (J - I - A)
    A2 = [[bin(adj[i] & adj[j]).count("1") for j in range(n)] for i in range(n)]
    ok = True
    for i in range(n):
        for j in range(n):
            rhs = (k if i == j else 0) + (lam if (adj[i] >> j) & 1 else 0)
            if i != j and not (adj[i] >> j) & 1:
                rhs += mu
            if A2[i][j] != rhs:
                ok = False
    out["srg_identity_A2_ok"] = ok
    # spectrum: k, and roots of x^2 + (mu-lam) x + (mu-k); multiplicities must be
    # non-negative integers summing to n-1
    import sympy as sp
    x = sp.symbols("x")
    quad = sp.Poly(x ** 2 + (mu - lam) * x + (mu - k), x)
    roots = sp.roots(quad)
    out["eigenvalue_quadratic"] = str(quad.as_expr())
    # multiplicities: tr A = 0 and sum of squares = n k
    if len(roots) == 2 and all(r.is_real for r in roots):
        r1, r2 = list(roots)
        m1 = sp.symbols("m1")
        # sum: k + m1 r1 + m2 r2 = 0, m1 + m2 = n-1
        sol = sp.solve([k + m1 * r1 + (n - 1 - m1) * r2, ], [m1])
        if sol and sol[m1].is_integer:
            mm = int(sol[m1])
            out["spectrum"] = {int(k): 1, int(sp.nsimplify(r1)): mm, int(sp.nsimplify(r2)): n - 1 - mm}
    # exact Cayley-Hamilton style check: (A - kI)(A - r1 I)(A - r2 I) = 0
    if "spectrum" in out:
        ev = sorted(out["spectrum"].items())

        def mat_minus(Adj, val):
            return [[Adj[i][j] - (val if i == j else 0) for j in range(n)] for i in range(n)]
        Adj = [[adj[i] >> j & 1 for j in range(n)] for i in range(n)]
        P = None
        for val, _mult in ev:
            F = mat_minus(Adj, val)
            P = F if P is None else matmul(P, F)
        out["annihilated_by_spectral_poly"] = all(abs(x) < 10 ** -30 for row in P for x in row)
    if expect:
        assert (n, out["k"], lam, mu) == expect, ("parameters differ from expected", n, out["k"], lam, mu, expect)
        assert out["srg_identity_A2_ok"] and out.get("annihilated_by_spectral_poly")
    return out


def triangles(adj):
    n = len(adj)
    tris = []
    for a in range(n):
        for b in range(a + 1, n):
            if not (adj[a] >> b) & 1:
                continue
            common = adj[a] & adj[b]
            for c in range(b + 1, n):
                if (common >> c) & 1:
                    tris.append((a, b, c))
    return tris


def complement(adj, n):
    full = (1 << n) - 1
    return [full & ~adj[v] & ~(1 << v) for v in range(n)]


# ======================================================================
# Route A : Hermitian variety H(3,4) in PG(3,4)
# ======================================================================
def build_H34():
    F4 = range(4)

    def h(x, y):
        s = 0
        for i in range(4):
            s = GF4_ADD[s][GF4_MUL[gf4_sq(x[i])][y[i]]]
        return s

    INV = [0, 1, 3, 2]           # inverses in F_4: 1->1, w->w^2, w^2->w

    def canon(v):
        for c in v:
            if c != 0:
                ci = INV[c]
                return tuple(GF4_MUL[ci][x] for x in v)
        raise ValueError("zero vector")

    pts = sorted({canon(v) for v in product(F4, repeat=4) if any(v)})
    pt_index = {p: i for i, p in enumerate(pts)}
    assert len(pts) == 85

    iso = [p for p in pts if h(p, p) == 0]
    lines = {}
    for p, q in combinations(iso, 2):
        if h(p, q) != 0:
            continue
        span = set()
        for a in F4:
            for b in F4:
                if a == 0 and b == 0:
                    continue
                w = tuple(GF4_ADD[GF4_MUL[a][p[i]]][GF4_MUL[b][q[i]]] for i in range(4))
                span.add(canon(w))
        span = frozenset(span)
        if any(h(u, v) != 0 for u in span for v in span):
            continue
        lines[span] = True
    lines = sorted(lines, key=lambda s: tuple(sorted(pt_index[x] for x in s)))
    return pts, iso, lines, pt_index, h


def route_A():
    print(LINE)
    print("ROUTE A : Hermitian variety H(3,4) = GQ(4,2) in PG(3,4), then its DUAL")
    print(LINE)
    pts, iso, lines, pt_index, h = build_H34()
    print("points of PG(3,4)           :", len(pts), " (expect (4^4-1)/3 = 85)")
    print("isotropic points of H(3,4)   :", len(iso), " (expect (q^2+1)(q^3+1) = 45)")
    print("lines of H(3,4)              :", len(lines), " (expect (q+1)(q^3+1) = 27)")
    assert len(pts) == 85 and len(iso) == 45 and len(lines) == 27

    pt_lines = {p: 0 for p in iso}
    for L in lines:
        assert len(L) == 5
        for p in L:
            pt_lines[p] += 1
    assert set(pt_lines.values()) == {3}
    assert len(lines) * 5 == len(iso) * 3 == 135
    print("incidence                   : 5 points/line, 3 lines/point, 27*5 = 45*3 = 135  OK")
    for L1, L2 in combinations(lines, 2):
        assert len(L1 & L2) <= 1
    print("distinct lines of H(3,4) meet in at most one point  OK")
    log("H(3,4) built and checked")

    n = len(lines)
    adj = [0] * n
    for i, j in combinations(range(n), 2):
        if lines[i] & lines[j]:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    rep = srg_verify(adj, "dual of H(3,4) = point graph of GQ(2,4)", expect=(27, 10, 1, 5))
    print("dual graph parameters       : n=%d regular=%s k=%d lambda=%d mu=%d"
          % (rep["n"], rep["regular"], rep["k"], rep["lam"], rep["mu"]))
    print("srg identity A^2 = kI + lA + m(J-I-A) verified exactly :", rep["srg_identity_A2_ok"])
    print("spectrum                    :", rep["spectrum"])
    log("dual graph verified")

    tris = triangles(adj)
    print("triangles of the dual graph  :", len(tris), " (expect 45 = #points of H(3,4))")
    assert len(tris) == 45
    through = [0] * n
    for t in tris:
        for v in t:
            through[v] += 1
    assert set(through) == {5}, set(through)
    edge_tri = {}
    for t in tris:
        for e in combinations(t, 2):
            edge_tri[e] = edge_tri.get(e, 0) + 1
    assert len(edge_tri) == 135 and set(edge_tri.values()) == {1}
    print("dual-line structure         : 45 lines of size 3, 5 through each point,")
    print("                              every edge in exactly one -> GQ(2,4) axioms hold")
    # GQ axioms restated on the dual graph
    assert all(len(set(t)) == 3 for t in tris)
    return adj, rep


# ======================================================================
# Route B : 27 lines of the Fermat cubic over F_25
# ======================================================================
q = 25
ADD = [[(a % 5 + b % 5) % 5 + 5 * ((a // 5 + b // 5) % 5) for b in range(25)] for a in range(25)]
MUL = [[((a % 5) * (b % 5) + 2 * (a // 5) * (b // 5)) % 5 + 5 * (((a % 5) * (b // 5) + (a // 5) * (b % 5)) % 5)
        for b in range(25)] for a in range(25)]
CUBE = [MUL[MUL[e][e]][e] for e in range(25)]
SQ = [MUL[e][e] for e in range(25)]

# cross-check these tables against the independent implementation in util_fields
def _table_crosscheck():
    import util_fields as uf
    for a in range(25):
        for b in range(25):
            assert MUL[a][b] == uf.gf25_mul(a, b), (a, b)
            assert ADD[a][b] == uf.gf25_add(a, b), (a, b)
    for e in range(25):
        assert CUBE[e] == uf.gf25_pow(e, 3), e
    print("F_25 lookup tables agree with the independent util_fields implementation  OK")
_table_crosscheck()


def route_B():
    print()
    print(LINE)
    print("ROUTE B (independent cross-check) : the 27 lines of x1^3+x2^3+x3^3+x4^3 = 0 over F_25")
    print(LINE)
    print("F_25 = F_5[i]/(i^2-2);  char 5, so the cubic is smooth (3*x_i^2 = 0 => x_i = 0)")

    # F_25-rational points of the surface, in canonical form
    surf = []
    for v in product(range(q), repeat=4):
        if not any(v):
            continue
        i0 = next(i for i in range(4) if v[i])
        if v[i0] != 1:
            continue
        s = 0
        for i in range(4):
            s = ADD[s][CUBE[v[i]]]
        if s == 0:
            surf.append(v)
    print("F_25-points of the surface    :", len(surf),
          " (expect q^2+7q+1 = %d for a split smooth cubic surface)" % (q * q + 7 * q + 1))
    assert len(surf) == q * q + 7 * q + 1
    log("surface point count done")

    # every line of PG(3,25), in reduced row-echelon form
    lines = []
    total = 0
    for c1, c2 in combinations(range(4), 2):
        free1 = [j for j in range(c1 + 1, 4) if j != c2]
        free2 = [j for j in range(c2 + 1, 4)]
        for vals1 in product(range(q), repeat=len(free1)):
            r1 = [0, 0, 0, 0]
            r1[c1] = 1
            for j, val in zip(free1, vals1):
                r1[j] = val
            r1 = tuple(r1)
            A = ADD[ADD[ADD[CUBE[r1[0]]][CUBE[r1[1]]]][CUBE[r1[2]]]][CUBE[r1[3]]]
            for vals2 in product(range(q), repeat=len(free2)):
                r2 = [0, 0, 0, 0]
                r2[c2] = 1
                for j, val in zip(free2, vals2):
                    r2[j] = val
                total += 1
                # F(r1)=A must vanish and F(r1+t r2) = A + 3tB + 3t^2 C + t^3 D must vanish
                # for all t; 4 distinct t values decide a cubic (char 5), and D = F(r2)
                # so the line lies on the surface iff A = B = C = D = 0.
                if A != 0:
                    continue
                B = C = D = 0
                ok = True
                for i in range(4):
                    a, b = r1[i], r2[i]
                    B = ADD[B][MUL[SQ[a]][b]]
                    C = ADD[C][MUL[a][SQ[b]]]
                    D = ADD[D][CUBE[b]]
                if B == 0 and C == 0 and D == 0:
                    lines.append((r1, tuple(r2)))
    print("lines of PG(3,25)             :", total, " (expect ((q^4-1)(q^3-1))/((q^2-1)(q-1)) = 407526)")
    print("lines lying on the cubic      :", len(lines), " (expect 27)")
    assert total == 407526 and len(lines) == 27, (total, len(lines))
    log("line search done")

    # --- independent re-verification: F vanishes at ALL 26 points of each line
    INV = [0] * 25
    for a in range(1, 25):
        for b in range(1, 25):
            if MUL[a][b] == 1:
                INV[a] = b
                break
    for k, (r1, r2) in enumerate(lines):
        assert all(INV[a] != 0 for a in range(1, 25))
        for t in list(range(q)) + [None]:
            if t is None:
                w = list(r2)
            else:
                w = [ADD[r1[i]][MUL[t][r2[i]]] for i in range(4)]
            if not any(w):
                continue
            s = 0
            for i in range(4):
                s = ADD[s][CUBE[w[i]]]
            assert s == 0, ("point of the line off the cubic", k, t, w)
    print("all 26 F_25-points of each of the 27 lines verified on the cubic  OK")

    # --- rank over F_25 (exact), for the meet test.  NOTE: char 5, so elimination
    #     must SUBTRACT, not add:  row_r <- row_r - f*row_pivot.
    NEG = [((5 - e % 5) % 5) + 5 * ((5 - (e // 5)) % 5) for e in range(25)]
    assert all(ADD[e][NEG[e]] == 0 for e in range(25))

    def f25_rank(rows):
        M = [list(r) for r in rows]
        nr, nc = len(M), len(M[0])
        rank = 0
        for c in range(nc):
            piv = next((r for r in range(rank, nr) if M[r][c] != 0), None)
            if piv is None:
                continue
            M[rank], M[piv] = M[piv], M[rank]
            inv = INV[M[rank][c]]
            M[rank] = [MUL[inv][t] for t in M[rank]]
            for r in range(nr):
                if r != rank and M[r][c] != 0:
                    f = NEG[M[r][c]]
                    M[r] = [ADD[M[r][j]][MUL[f][M[rank][j]]] for j in range(nc)]
            rank += 1
        return rank

    def meet(i, j):
        return f25_rank([lines[i][0], lines[i][1], lines[j][0], lines[j][1]]) < 4

    # sanity check of the rank routine itself
    assert f25_rank([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]) == 4
    assert f25_rank([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 0)]) == 3
    assert f25_rank([(1, 2, 3, 4), (1, 2, 3, 4)]) == 1
    assert f25_rank([(0, 1, 0, 0), (0, 3, 1, 0)]) == 2
    assert f25_rank([(0, 1, 0, 0), (0, 0, 1, 0), (0, 1, 1, 0)]) == 2
    assert f25_rank([(0, 1, 2, 3), (0, 2, 4, 1), (0, 0, 0, 0)]) == 1   # 2*(0,1,2,3) = (0,2,4,1)
    assert f25_rank([(0, 1, 2, 3), (0, 2, 4, 2)]) == 2
    # the 4x4 identity plus a dependent 4th row must drop the rank
    assert f25_rank([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]) == 4
    assert f25_rank([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (3, 4, 0, 0)]) == 3
    assert f25_rank([(0, 0, 0, 1), (0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 0)]) == 4

    # --- independent cross-check of the meet test on the classical family
    #     {x1 = a x2, x3 = b x4}, a^3 = b^3 = 1  (9 lines on the Fermat cubic).
    #     Two such lines meet  <=>  a = a' or b = b'.
    CBRT1 = [a for a in range(25) if CUBE[a] == 1]
    assert len(CBRT1) == 3, CBRT1
    print("cube roots of 1 in F_25      :", [gf25_name(a) for a in CBRT1])

    def in_span(r1, r2, v):
        return f25_rank([r1, r2, v]) <= 2

    family = {}
    for a in CBRT1:
        for b in CBRT1:
            u = (1, NEG[a], 0, 0)          # x1 - a x2 = 0
            w = (0, 0, 1, NEG[b])          # x3 - b x4 = 0
            hit = [k for k, (r1, r2) in enumerate(lines)
                   if in_span(r1, r2, u) and in_span(r1, r2, w)]
            assert len(hit) == 1, (a, b, hit)
            family[hit[0]] = (a, b)
    assert len(family) == 9
    checked = 0
    for k1, k2 in combinations(sorted(family), 2):
        (a, b), (c, d) = family[k1], family[k2]
        predicted = (a == c) or (b == d)
        actual = meet(k1, k2)
        assert predicted == actual, (k1, k2, (a, b), (c, d), predicted, actual)
        checked += 1
    print("meet test agrees with the closed-form prediction on %d explicit pairs  OK" % checked)

    # --- determinant cross-check of the meet test (rank 4 <=> nonzero determinant)
    from itertools import permutations
    def det4(rows):
        s = 0
        for perm in permutations(range(4)):
            # sign of perm
            inv = sum(1 for p in range(4) for r in range(p + 1, 4) if perm[p] > perm[r])
            term = 1
            for r in range(4):
                term = MUL[term][rows[r][perm[r]]]
            s = ADD[s][term] if inv % 2 == 0 else ADD[s][NEG[term]]
        return s

    for i, j in combinations(range(27), 2):
        M = [lines[i][0], lines[i][1], lines[j][0], lines[j][1]]
        assert (det4(M) != 0) == (f25_rank(M) == 4), (i, j)
        assert (f25_rank(M) < 4) == meet(i, j)
    print("rank test agrees with an explicit 4x4 determinant on all 351 pairs  OK")

    n = 27
    adj_meet = [0] * n
    nm = 0
    for i, j in combinations(range(n), 2):
        if meet(i, j):
            adj_meet[i] |= 1 << j
            adj_meet[j] |= 1 << i
            nm += 1
    print("meeting pairs (edges)         :", nm, " (expect 27*10/2 = 135)")
    rep_meet = srg_verify(adj_meet, "meeting graph of the 27 lines",
                          expect=(27, 10, 1, 5))
    print("meeting graph                 : n=%d k=%d lambda=%d mu=%d  spectrum=%s"
          % (rep_meet["n"], rep_meet["k"], rep_meet["lam"], rep_meet["mu"], rep_meet["spectrum"]))
    adj_skew = complement(adj_meet, n)
    rep_skew = srg_verify(adj_skew, "skewness graph of the 27 lines (Schlafli)",
                          expect=(27, 16, 10, 8))
    print("skewness graph (Schlafli)     : n=%d k=%d lambda=%d mu=%d  spectrum=%s"
          % (rep_skew["n"], rep_skew["k"], rep_skew["lam"], rep_skew["mu"], rep_skew["spectrum"]))
    log("both line graphs verified")

    # 45 tritangent planes: triangles of the meeting graph
    tris = triangles(adj_meet)
    through = [0] * n
    for t in tris:
        for v in t:
            through[v] += 1
    edge_tri = {}
    for t in tris:
        for e in combinations(t, 2):
            edge_tri[e] = edge_tri.get(e, 0) + 1
    print("tritangent planes (triangles) :", len(tris), "(expect 45)")
    print("planes through each line      :", sorted(set(through)), "(expect [5])")
    print("every meeting pair in exactly one plane:",
          set(edge_tri.values()) == {1} and len(edge_tri) == 135)
    assert len(tris) == 45 and set(through) == {5} and len(edge_tri) == 135

    print("the 27 lines, spanned by the two RREF rows (entries a+bi in F_25, i^2 = 2):")
    for k, (r1, r2) in enumerate(lines):
        print("   L%-2d span{ %-30s %-30s }" % (
            k, "(" + ",".join(gf25_name(t) for t in r1) + ")",
            "(" + ",".join(gf25_name(t) for t in r2) + ")"))
    return adj_meet, lines, rep_meet


# ======================================================================
# isomorphism test by backtracking with adjacency-pattern pruning
# ======================================================================
def is_isomorphic(adj1, adj2):
    n = len(adj1)
    assert len(adj2) == n

    def nb(adj, v, w):
        return (adj[v] >> w) & 1

    d1 = [bin(adj1[v]).count("1") for v in range(n)]
    d2 = [bin(adj2[v]).count("1") for v in range(n)]
    if sorted(d1) != sorted(d2):
        return None
    mapping = [-1] * n
    used = [False] * n
    nbrs1 = [[w for w in range(n) if nb(adj1, v, w)] for v in range(n)]

    def compatible(u, w):
        for i in range(n):
            m = mapping[i]
            if m == -1:
                continue
            if nb(adj1, i, u) != nb(adj2, m, w):
                return False
        return True

    def rec(pos):
        if pos == n:
            return True
        # dynamic vertex choice: unmapped vertex with most mapped neighbours
        best, bestkey = -1, None
        for u in range(n):
            if mapping[u] != -1:
                continue
            key = -sum(1 for i in range(n) if mapping[i] != -1 and nb(adj1, i, u))
            if bestkey is None or key < bestkey:
                bestkey, best = key, u
        for w in range(n):
            if used[w] or d2[w] != d1[best] or not compatible(best, w):
                continue
            mapping[best] = w
            used[w] = True
            if rec(pos + 1):
                return True
            mapping[best] = -1
            used[w] = False
        return False

    return mapping[:] if rec(0) else None


def main():
    adjA, repA = route_A()
    adjB, linesB, repB = route_B()

    print()
    print(LINE)
    print("ISOMORPHISM  Route A (Hermitian dual)  vs  Route B (Fermat skewness)")
    print(LINE)
    print("Route A spectrum:", repA["spectrum"])
    print("Route B spectrum:", repB["spectrum"])
    assert repA["spectrum"] == repB["spectrum"]
    mp = is_isomorphic(adjA, adjB)
    print("explicit isomorphism found:", mp is not None)
    if mp is not None:
        print("vertex map (A -> B):", mp)
        ok = all(((adjA[u] >> v) & 1) == ((adjB[mp[u]] >> mp[v]) & 1)
                 for u in range(27) for v in range(27))
        print("map verified on all 27*27 = 729 pairs:", ok)
        assert ok
    log("isomorphism check done")

    with open("gq24_routeA_edges.txt", "w") as f:
        f.write("# GQ(2,4) point graph, Route A = dual of H(3,4); 27 vertices, 135 edges\n")
        for u, v in combinations(range(27), 2):
            if (adjA[u] >> v) & 1:
                f.write("%d %d\n" % (u, v))
    with open("gq24_routeB_edges.txt", "w") as f:
        f.write("# GQ(2,4) point graph, Route B = skew lines of the Fermat cubic over F_25\n")
        for u, v in combinations(range(27), 2):
            if (adjB[u] >> v) & 1:
                f.write("%d %d\n" % (u, v))
    print("\nedge lists written to gq24_routeA_edges.txt and gq24_routeB_edges.txt")
    return adjA, mp


if __name__ == "__main__":
    main()
