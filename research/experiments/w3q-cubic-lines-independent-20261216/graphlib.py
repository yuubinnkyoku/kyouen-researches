"""Shared exact graph utilities: strongly-regular verification, and independent-set
( = cap ) counting by two genuinely different algorithms.  Integer arithmetic only.
"""

from itertools import combinations


# ----------------------------------------------------------------- graphs
def adj_from_edges(n, edges):
    adj = [0] * n
    for u, v in edges:
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def load_edges(path, n):
    edges = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            u, v = line.split()
            edges.append((int(u), int(v)))
    assert len({(min(u, v), max(u, v)) for u, v in edges}) == len(edges)
    return edges


def complement(adj):
    n = len(adj)
    full = (1 << n) - 1
    return [full & ~adj[v] & ~(1 << v) for v in range(n)]


def degrees(adj):
    return [bin(a).count("1") for a in adj]


def edges_of(adj):
    n = len(adj)
    return [(u, v) for u in range(n) for v in range(u + 1, n) if (adj[u] >> v) & 1]


def connected_components(adj):
    n = len(adj)
    seen = [False] * n
    comps = []
    for s in range(n):
        if seen[s]:
            continue
        stack, comp = [s], []
        seen[s] = True
        while stack:
            v = stack.pop()
            comp.append(v)
            nb = adj[v]
            for w in range(n):
                if (nb >> w) & 1 and not seen[w]:
                    seen[w] = True
                    stack.append(w)
        comps.append(sorted(comp))
    return comps


def automorphism_count_upper(adj):
    """not used for proofs; kept for orientation only"""
    return None


# ------------------------------------------------- strongly regular check
def srg_check(adj, verbose=True):
    """Return dict with n, k, lambda, mu and booleans; verify the srg identity exactly."""
    n = len(adj)
    degs = degrees(adj)
    regular = len(set(degs)) == 1
    k = degs[0] if regular else None
    lam, mu = set(), set()
    for u, v in combinations(range(n), 2):
        c = bin(adj[u] & adj[v]).count("1")
        (lam if (adj[u] >> v) & 1 else mu).add(c)
    lam_ok, mu_ok = len(lam) == 1, len(mu) == 1
    lam = next(iter(lam)) if lam_ok else sorted(lam)
    mu = next(iter(mu)) if mu_ok else sorted(mu)
    # exact identity  A^2 = kI + lam A + mu (J - I - A)
    ident = True
    if regular and lam_ok and mu_ok:
        for u in range(n):
            for v in range(n):
                c = bin(adj[u] & adj[v]).count("1")
                rhs = (k if u == v else 0)
                if (adj[u] >> v) & 1:
                    rhs += lam
                elif u != v:
                    rhs += mu
                if c != rhs:
                    ident = False
    # adjacency spectrum from the parameters (theory), with exact multiplicities
    spec = None
    import sympy as sp
    if regular and lam_ok and mu_ok:
        x = sp.symbols("x")
        q = sp.Poly(x ** 2 + (mu - lam) * x + (mu - k), x)
        rt = sp.roots(q)
        if len(rt) == 2:
            r1, r2 = [sp.nsimplify(r) for r in rt]
            m1 = sp.symbols("m1")
            sol = sp.solve(k + m1 * r1 + (n - 1 - m1) * r2, m1)
            if sol:
                m1v = sp.nsimplify(sol[0])
                if m1v.is_integer and 0 <= int(m1v) <= n - 1:
                    spec = {k: 1, r1: int(m1v), r2: n - 1 - int(m1v)}
                    # exact check: (A - kI)(A - r1 I)(A - r2 I) = 0
                    A = [[(adj[u] >> v) & 1 for v in range(n)] for u in range(n)]
                    P = None
                    for val, _m in sorted(spec.items()):
                        F = [[A[u][v] - (val if u == v else 0) for v in range(n)]
                             for u in range(n)]
                        if P is None:
                            P = F
                        else:
                            Q = [[0] * n for _ in range(n)]
                            for i in range(n):
                                for t in range(n):
                                    a = P[i][t]
                                    if a:
                                        Ft = F[t]
                                        for j in range(n):
                                            Q[i][j] += a * Ft[j]
                            P = Q
                    spec_ok = all(x == 0 for row in P for x in row)
                else:
                    spec_ok = False
            else:
                spec_ok = False
        else:
            spec_ok = False
    else:
        spec_ok = False
    out = dict(n=n, regular=regular, k=k, lam=lam, mu=mu,
               srg=bool(regular and lam_ok and mu_ok and ident),
               srg_identity=ident, spectrum=spec, spectral_poly_annihilates=spec_ok)
    if verbose:
        print("   n=%d  regular=%s  k=%s  lambda=%s  mu=%s  srg=%s  A^2-identity=%s  spectrum=%s"
              % (out["n"], out["regular"], out["k"], out["lam"], out["mu"],
                 out["srg"], out["srg_identity"], out["spectrum"]))
    return out


# ------------------------------------------- independence polynomial counts
def indep_counts_dfs(adj, maxk):
    """c[k] = # of independent k-sets, for k = 0..maxk.  Bitset DFS over the
    complement graph (i.e. enumeration of all cliques of size <= maxk)."""
    n = len(adj)
    comp = complement(adj)
    counts = [0] * (maxk + 1)

    def rec(cand, size):
        counts[size] += 1
        if size == maxk:
            return
        c = cand
        while c:
            low = c & -c
            v = low.bit_length() - 1
            c ^= low
            rec(c & comp[v], size + 1)

    rec((1 << n) - 1, 0)
    return counts


def indep_counts_bruteforce(adj, maxk):
    """c[k] = # of independent k-sets, by scanning ALL k-subsets (independent code
    path: lexicographic itertools.combinations + direct adjacency test)."""
    n = len(adj)
    counts = [1] + [0] * maxk
    for k in range(1, maxk + 1):
        cnt = 0
        for S in combinations(range(n), k):
            mask = 0
            ok = True
            for v in S:
                if adj[v] & mask:
                    ok = False
                    break
                mask |= 1 << v
            if ok:
                cnt += 1
        counts[k] = cnt
    return counts


def indep_number(adj, limit=40):
    """max size of an independent set, by DFS with pruning (exact)."""
    n = len(adj)
    comp = complement(adj)
    best = [0]

    def rec(cand, size):
        if size > best[0]:
            best[0] = size
        if size + bin(cand).count("1") <= best[0]:
            return
        c = cand
        while c:
            low = c & -c
            v = low.bit_length() - 1
            c ^= low
            if size + 1 + bin(c & comp[v]).count("1") <= best[0]:
                continue
            rec(c & comp[v], size + 1)

    rec((1 << n) - 1, 0)
    return best[0]


def indep_poly(adj, maxk, check_bruteforce=True, label=""):
    """Return coefficient list [c_0,...,c_maxk] plus cross-check information."""
    n = len(adj)
    dfs = indep_counts_dfs(adj, maxk)
    out = dict(n=n, dfs=dfs, label=label)
    if check_bruteforce:
        bf = indep_counts_bruteforce(adj, maxk)
        out["bruteforce"] = bf
        out["methods_agree"] = (dfs == bf)
    # structural cross-checks
    m = len(edges_of(adj))          # edges_of lists every edge exactly once
    out["edges"] = m
    out["check_c1"] = (dfs[1] == n)
    out["check_c2"] = (dfs[2] == n * (n - 1) // 2 - m)
    # c_3 by an independent inclusion-exclusion identity
    if maxk >= 3:
        # independent triples = C(n,3) - m(n-2) + sum_v C(d_v,2) - #triangles
        dv = degrees(adj)
        sumC = sum(d * (d - 1) // 2 for d in dv)
        tri = 0
        for u, v in combinations(range(n), 2):
            if (adj[u] >> v) & 1:
                tri += bin(adj[u] & adj[v]).count("1")
        tri //= 3
        c3 = n * (n - 1) * (n - 2) // 6 - m * (n - 2) + sumC - tri
        out["c3_formula"] = c3
        out["check_c3"] = (c3 == dfs[3])
    return out
