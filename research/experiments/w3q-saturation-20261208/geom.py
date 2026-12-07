"""Two independent models of the collinearity graph of W(3,q).

The kyouen game with parameter s forbids s+1 collinear stones.  For every
linear space in which any two points are collinear (PG(2,q), AG(2,q)) the
s=1 member is degenerate: no set with two points is safe, so the game lasts
at most one move and has no content.

On a polar space the s=1 member is alive, because orthogonality is not the
universal relation.  For W(3,q) the relation "collinear" is orthogonality, so
an s=1 safe set is a set of pairwise non-collinear points, i.e. a partial
ovoid.  The game therefore terminates exactly on the maximal partial ovoids
and its longest line has length mu(q), the partial-ovoid number of K1824.
By the K0438 identity the game is Node Kayles on the collinearity graph.

Model A builds the graph from the alternating form B(x,y)=0 directly.
Model B builds it from the incidence of totally isotropic 2-spaces: it never
evaluates a pairwise collinearity predicate, it enumerates subspaces in
reduced row echelon form and declares two points collinear when some
isotropic line contains both.  The two agree by theorem, so agreement is a
real check on the code.
"""


def normalize(v, q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def points(q):
    out = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    v = (a, b, c, d)
                    if any(v):
                        out.add(normalize(v, q))
    return sorted(out)


def B(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def adjacency_form(q, pts=None):
    """Model A: adjacent iff the alternating form vanishes."""
    if pts is None:
        pts = points(q)
    n = len(pts)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if B(pts[i], pts[j], q) == 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def _rref_pair(u, v, q):
    """Canonical representative of span(u,v) as a 2x4 row echelon pair."""
    rows = [list(u), list(v)]
    piv = 0
    for col in range(4):
        r = None
        for i in range(piv, 2):
            if rows[i][col] % q:
                r = i
                break
        if r is None:
            continue
        rows[piv], rows[r] = rows[r], rows[piv]
        inv = pow(rows[piv][col] % q, q - 2, q)
        rows[piv] = [(x * inv) % q for x in rows[piv]]
        for i in range(2):
            if i != piv and rows[i][col] % q:
                f = rows[i][col] % q
                rows[i] = [(a - f * b) % q for a, b in zip(rows[i], rows[piv])]
        piv += 1
        if piv == 2:
            break
    return tuple(tuple(r) for r in rows)


def isotropic_lines(q, pts=None):
    """All 2-dimensional totally isotropic subspaces, as frozensets of indices."""
    if pts is None:
        pts = points(q)
    idx = {p: i for i, p in enumerate(pts)}
    seen = set()
    lines = []
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            key = _rref_pair(pts[i], pts[j], q)
            if key in seen:
                continue
            seen.add(key)
            # span(u,v) is totally isotropic iff B(u,v)=0 (B is alternating,
            # so B(u,u)=B(v,v)=0 automatically).
            if B(key[0], key[1], q) == 0:
                members = set()
                for a in range(q):
                    for b in range(q):
                        if a == 0 and b == 0:
                            continue
                        w = tuple((a * key[0][k] + b * key[1][k]) % q for k in range(4))
                        members.add(idx[normalize(w, q)])
                lines.append(frozenset(members))
    return lines


def adjacency_lines(q, pts=None):
    """Model B: adjacent iff some totally isotropic line contains both."""
    if pts is None:
        pts = points(q)
    n = len(pts)
    adj = [0] * n
    for line in isotropic_lines(q, pts):
        for i in line:
            for j in line:
                if i != j:
                    adj[i] |= 1 << j
    return adj


def kneser_doily():
    """Model C for q=2 only: the Kneser graph K(6,2), built from subsets of a
    6-set.  The doily's collinearity graph is K(6,2) (recorded in K1826); this
    model shares no code with the coordinate models."""
    pairs = [(a, b) for a in range(6) for b in range(a + 1, 6)]
    idx = {p: i for i, p in enumerate(pairs)}
    n = len(pairs)
    adj = [0] * n
    for i, (a, b) in enumerate(pairs):
        for j, (c, d) in enumerate(pairs):
            if i < j and len({a, b} & {c, d}) == 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return pairs, adj


def validate(q):
    """Checks the SRG parameters against the closed forms for a GQ(q,q)."""
    pts = points(q)
    a = adjacency_form(q, pts)
    b = adjacency_lines(q, pts)
    n = len(pts)
    v = (q + 1) * (q * q + 1)
    lam, mu = q - 1, q + 1
    ok = (a == b)
    deg = bin(a[0]).count("1")
    common = [bin(a[i] & a[j]).count("1") for i in range(n) for j in range(i + 1, n) if a[i] >> j & 1]
    noncommon = [bin(a[i] & a[j]).count("1") for i in range(n) for j in range(i + 1, n) if not (a[i] >> j & 1)]
    return {
        "q": q,
        "n": n,
        "v_formula": v,
        "models_agree": ok,
        "degree": deg,
        "k_formula": q * (q + 1),
        "lambda_set": sorted(set(common)),
        "mu_set": sorted(set(noncommon)),
    }, a
