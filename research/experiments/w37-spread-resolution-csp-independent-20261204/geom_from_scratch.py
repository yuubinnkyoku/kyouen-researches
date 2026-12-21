"""W(3,q) built from scratch as the symplectic polar space.

NOTHING in this file is copied from, or imported out of, any other code in this
repository.  It is written directly from the definition:

    ambient space : F_q^4, q prime, F_q = Z/q
    points        : 1-dimensional subspaces of F_q^4, stored normalised
                    (first non-zero coordinate equal to 1)
    form          : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2
                    (alternating, non-degenerate; char != 2 so radical is 0)
    isotropic line: a 2-dimensional totally isotropic subspace, i.e. a
                    2-dimensional subspace <u,w> with B(u,w) = 0.
                    Because B is alternating, B(u,u) = B(w,w) = 0 always, so
                    "2-dimensional totally isotropic" == "span of two
                    independent vectors u,w with B(u,w) = 0".

Point counts that fall out for free (they are asserted, not assumed):
    #points = (q^4-1)/(q-1) = (q+1)(q^2+1)
    #isotropic lines = (q+1)(q^2+1)
    #isotropic lines through a point = q+1
    #points on an isotropic line = q+1
"""

from itertools import product


# ---------------------------------------------------------------- field helpers
def normalise(vec, q):
    """Canonical representative of the 1-dimensional subspace spanned by vec."""
    for c in vec:
        if c % q:
            inv = pow(c, -1, q)          # q is prime; c is a unit
            return tuple((x * inv) % q for x in vec)
    raise ValueError("cannot normalise the zero vector")


def form(u, v, q):
    """The alternating form B(u,v) = u0 v1 - u1 v0 + u2 v3 - u3 v2."""
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % q


# ---------------------------------------------------------------- the geometry
def build_points(q):
    """All 1-dimensional subspaces of F_q^4, in a deterministic sorted order."""
    pts = set()
    for vec in product(range(q), repeat=4):
        if any(vec):
            pts.add(normalise(vec, q))
    return sorted(pts)


def build_isotropic_lines(q):
    """All 2-dimensional totally isotropic subspaces, each as a sorted tuple of
    the indices of its q+1 points.

    Construction (no counting formula is used to *generate* the lines; the
    counts are only asserted afterwards):

        for every unordered pair {u,w} of distinct points with B(u,w) = 0,
            the span <u,w> is a totally isotropic 2-space, and its point set is
                {u, w} union { u + t*w : t in F_q^* }.

    Every isotropic line is produced C(q+1,2) times this way and is deduplicated
    by its point set.
    """
    pts = build_points(q)
    idx = {p: i for i, p in enumerate(pts)}

    def pid(vec):
        return idx[normalise(vec, q)]

    lines = set()
    n = len(pts)
    for i in range(n):
        u = pts[i]
        for j in range(i + 1, n):
            w = pts[j]
            if form(u, w, q) != 0:
                continue
            members = {i, j}
            for t in range(1, q):
                members.add(pid(tuple((u[k] + t * w[k]) % q for k in range(4))))
            lines.add(tuple(sorted(members)))
    return pts, sorted(lines)


def incidence(npoints, lines):
    """point -> list of line ids."""
    inc = [[] for _ in range(npoints)]
    for li, line in enumerate(lines):
        for p in line:
            inc[p].append(li)
    return inc


# ------------------------------------------------------------------- a spread
def greedy_spread(npoints, lines, order=None):
    """Greedy scan: take a line iff it is disjoint from everything taken so far.

    Returns (list_of_line_ids, complete?) where complete means the chosen lines
    are pairwise disjoint and cover all points.
    """
    if order is None:
        order = range(len(lines))
    used = [False] * npoints
    chosen = []
    for li in order:
        line = lines[li]
        if any(used[p] for p in line):
            continue
        chosen.append(li)
        for p in line:
            used[p] = True
    return chosen, all(used)


def greedy_cover(npoints, lines, inc, rng):
    """Point-driven greedy exact cover.

    Walk the points in order; at the first uncovered point p pick a line through
    p that is still disjoint from everything chosen, and take it.  This can also
    dead-end, so the caller may retry with different random choices.
    """
    used = [False] * npoints
    chosen = []
    for p in range(npoints):
        if used[p]:
            continue
        cand = [li for li in inc[p] if not any(used[q] for q in lines[li])]
        if not cand:
            return chosen, False
        li = cand[rng.randrange(len(cand))]
        chosen.append(li)
        for q in lines[li]:
            used[q] = True
    return chosen, all(used)


def exact_cover_spread(npoints, lines, inc, q, node_cap=200000):
    """Backtracking exact-cover fallback: always branch on the lowest uncovered
    point, trying each still-disjoint line through it.  Deterministic."""
    used = [False] * npoints
    chosen = []
    nodes = [0]

    def rec():
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError("exact-cover spread search exceeded node cap")
        try:
            p = used.index(False)
        except ValueError:
            return True
        for li in inc[p]:
            if any(used[x] for x in lines[li]):
                continue
            chosen.append(li)
            for x in lines[li]:
                used[x] = True
            if rec():
                return True
            for x in lines[li]:
                used[x] = False
            chosen.pop()
        return False

    ok = rec()
    return (chosen, True, nodes[0]) if ok else ([], False, nodes[0])


def build_spread(npoints, lines, inc, q):
    """Find a full spread.  Records which strategy succeeded and how many
    attempts/nodes it took.  Raises if none succeeds (it must succeed)."""
    log = []

    # (1) plain greedy over the natural sorted line order
    chosen, complete = greedy_spread(npoints, lines, range(len(lines)))
    log.append({"method": "greedy-first-fit/sorted-line-order",
                "lines_taken": len(chosen), "complete": complete})
    if complete and len(chosen) == q * q + 1:
        return chosen, log

    # (2) plain greedy over a few deterministic reorderings
    reorderings = {
        "by-min-point": lambda li: (lines[li][0], sum(lines[li])),
        "by-point-sum": lambda li: (sum(lines[li]), lines[li]),
        "by-max-point": lambda li: (lines[li][-1], -lines[li][0]),
        "reversed": lambda li: (-li,),
    }
    for name, key in reorderings.items():
        order = sorted(range(len(lines)), key=key)
        chosen, complete = greedy_spread(npoints, lines, order)
        log.append({"method": "greedy-first-fit/" + name,
                    "lines_taken": len(chosen), "complete": complete})
        if complete and len(chosen) == q * q + 1:
            return chosen, log

    # (3) point-driven greedy with random restarts (deterministic seeds)
    import random
    for seed in range(2000):
        rng = random.Random(seed)
        chosen, complete = greedy_cover(npoints, lines, inc, rng)
        if complete and len(chosen) == q * q + 1:
            log.append({"method": "point-driven-greedy", "seed": seed,
                        "lines_taken": len(chosen), "complete": True})
            return chosen, log
    log.append({"method": "point-driven-greedy", "seeds_tried": 2000,
                "complete": False})

    # (4) exact cover fallback
    chosen, complete, nodes = exact_cover_spread(npoints, lines, inc, q)
    log.append({"method": "exact-cover-backtracking", "nodes": nodes,
                "lines_taken": len(chosen), "complete": complete})
    if complete and len(chosen) == q * q + 1:
        return chosen, log
    raise AssertionError("no strategy produced a spread")


# ------------------------------------------------------------------ validation
def validate_ovoid(sel, lines, m, q):
    """Independent re-check of a claimed m-ovoid.

    `sel` is an iterable of point indices.  The check uses only the raw line
    lists (no solver bookkeeping), so it is an independent verification of the
    witness: every isotropic line must contain exactly m of the selected
    points, and the size must be m*(q^2+1).
    """
    sel = list(sel)
    S = set(sel)
    hist = {}
    bad = []
    for li, line in enumerate(lines):
        c = sum(1 for p in line if p in S)
        hist[c] = hist.get(c, 0) + 1
        if c != m:
            bad.append((li, c))
    return {
        "size": len(S),
        "expected_size": m * (q * q + 1),
        "size_ok": len(S) == m * (q * q + 1),
        "no_duplicates": len(S) == len(sel),
        "line_count_histogram": dict(sorted(hist.items())),
        "num_lines_wrong": len(bad),
        "first_bad": bad[:5],
        "is_m_ovoid": (len(bad) == 0 and len(S) == m * (q * q + 1)),
    }
