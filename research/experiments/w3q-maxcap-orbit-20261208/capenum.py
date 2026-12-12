"""Exact enumeration and group classification of the maximum partial ovoids (caps) of W(3,q).

A cap is a set of points with no two collinear, i.e. an independent set of the
COLLINEARITY graph of W(3,q).  This module counts them exactly and decomposes
them into orbits under the full group that acts on the points.

Why the collinearity graph and not the non-orthogonality graph
--------------------------------------------------------------
W(3,q) has v = (q+1)(q^2+1) points, every point collinear with exactly q(q+1)
others.  A cap is an independent set of that sparse graph.  The greedy
colour-class bound (colour classes are pairwise non-adjacent, hence independent)
is therefore informative -- on the dense non-orthogonality formulation the same
bound is vacuous.  Enumerating every cap of size exactly K is the standard
colour-ordered branch and bound, run to exhaustion rather than stopped at the
first maximum.

Group
-----
For prime q the group acting on the points of PG(3,q) that preserves the
alternating form up to a scalar is G = GSp(4,q)/F_q^*, of order |Sp(4,q)|.
The generators below are the symplectic transvections along a hyperbolic basis
plus one similarity diag(a,1,a,1) with a a non-square; transvections alone give
PSp(4,q), which has index 2 in G, and using only those would over-split orbits
by a factor of at most 2.  ``schreier_sims_order`` verifies that the generator
set really generates a group of order |Sp(4,q)|; this is a check on the
generators, not an assumption.

Reduction to a single point
---------------------------
G is transitive on points, so every G-orbit of caps contains a cap through any
prescribed point p0.  If N is the total number of caps of size K, then by
counting incidences (each cap has K points, each point lies in the same number
of caps) the number through p0 is N*K/v.  So the expensive enumeration runs on
caps through p0 only, and N is recovered by that factor -- an exact identity,
not an estimate.

Two caps S, S' through p0 lie in the same G-orbit iff some g maps S to S'.  The
element g need not fix p0, so the orbits of Stab(p0) refine the G-orbits.  They
are merged by the transversal trick: for x in S let t_x be an element with
t_x(p0) = x; then t_x^-1(S) contains p0 and lies in the same G-orbit as S.
Uniting S with its K such images identifies exactly the G-orbits.
"""

import itertools
import json
import os
import sys


# ---------------------------------------------------------------- geometry

def points(q):
    """Projective points of PG(3,q): vectors whose first nonzero entry is 1."""
    out = []
    for v in itertools.product(range(q), repeat=4):
        first = -1
        for i in range(4):
            if v[i]:
                first = i
                break
        if first < 0 or v[first] != 1:
            continue
        out.append(v)
    out.sort()
    return out


def B(x, y, q):
    """Alternating form x0*y1 - x1*y0 + x2*y3 - x3*y2."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def collinear_mask(q, pts):
    """nbr[i]: bitmask of the points collinear with point i (including nothing else)."""
    n = len(pts)
    nbr = [0] * n
    for i in range(n):
        m = 0
        for j in range(n):
            if i != j and B(pts[i], pts[j], q) == 0:
                m |= 1 << j
        nbr[i] = m
    return nbr


# ---------------------------------------------------- cap enumeration

def colour_sort(cand, cadj):
    """Greedy sequential colouring of the graph given by `cadj` on `cand`.

    `cadj` must be the COMPLEMENT of the graph whose independent sets we want:
    then a colour class is a set of pairwise adjacent vertices, i.e. an
    independent set of the target graph meets each class at most once, and the
    number of classes is an upper bound on the independence number.  Colouring
    the target graph directly instead would make a class an independent set and
    the count would be no bound at all (it undercounts -- see the validated
    check in README).

    Returns (order, bounds): `order` lists the candidates, `bounds[i]` is the
    number of colours used to cover order[0..i].
    """
    order = []
    bounds = []
    col = 0
    unc = cand
    while unc:
        col += 1
        av = unc
        while av:
            low = av & -av
            v = low.bit_length() - 1
            order.append(v)
            bounds.append(col)
            unc ^= low
            av &= ~cadj[v]
            av ^= low
    return order, bounds


def complement(nbr):
    """Complement adjacency on the same vertex set, loops removed."""
    n = len(nbr)
    full = (1 << n) - 1
    return [full & ~nbr[i] & ~(1 << i) for i in range(n)]


def enumerate_caps(nbr, k, must_include=None, node_cap=None):
    """All independent sets of size exactly k.  Returns (list of sorted tuples,
    nodes, complete).  If must_include is given, every returned set contains it.
    """
    n = len(nbr)
    full = (1 << n) - 1
    cadj = complement(nbr)
    results = []
    nodes = 0
    state = {"truncated": False}

    def expand(cand, sol):
        nonlocal nodes
        nodes += 1
        if node_cap is not None and nodes > node_cap:
            state["truncated"] = True
            return
        order, bounds = colour_sort(cand, cadj)
        pref = [0] * (len(order) + 1)
        for t in range(len(order)):
            pref[t + 1] = pref[t] | (1 << order[t])
        for i in range(len(order) - 1, -1, -1):
            if len(sol) + bounds[i] < k:
                return
            v = order[i]
            if len(sol) + 1 == k:
                results.append(tuple(sorted(sol + [v])))
                continue
            nxt = cand & ~nbr[v] & pref[i]
            if nxt:
                expand(nxt, sol + [v])

    if must_include is None:
        expand(full, [])
    else:
        cand = full & ~nbr[must_include] & ~(1 << must_include)
        cand &= ~((1 << (must_include + 1)) - 1)
        expand(cand, [must_include])
    return results, nodes, not state["truncated"]


def enumerate_caps_naive(nbr, k):
    """Independent cross-check: plain 'extend by larger indices' recursion, no bound."""
    n = len(nbr)
    out = []

    def rec(start, sol):
        if len(sol) == k:
            out.append(tuple(sol))
            return
        for v in range(start, n):
            if all(not (nbr[v] >> u) & 1 for u in sol):
                rec(v + 1, sol + [v])

    rec(0, [])
    return out


# ------------------------------------------------------------- the group

def transvection(q, v, pts):
    """tau_v(x) = x + B(x,v) v, as a permutation of the point list."""
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    perm = [0] * n
    for i, x in enumerate(pts):
        c = B(x, v, q)
        y = tuple((x[t] + c * v[t]) % q for t in range(4))
        first = -1
        for t in range(4):
            if y[t]:
                first = t
                break
        if first < 0:
            raise ValueError("transvection sent a point to zero")
        inv = pow(y[first], q - 2, q)
        y = tuple((y[t] * inv) % q for t in range(4))
        perm[i] = idx[y]
    return tuple(perm)


def similarity(q, a, pts):
    """diag(a,1,a,1) multiplies the form by a; nontrivial on points unless a = 1."""
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    perm = [0] * n
    for i, x in enumerate(pts):
        y = ((a * x[0]) % q, x[1], (a * x[2]) % q, x[3])
        first = -1
        for t in range(4):
            if y[t]:
                first = t
                break
        inv = pow(y[first], q - 2, q)
        y = tuple((y[t] * inv) % q for t in range(4))
        perm[i] = idx[y]
    return tuple(perm)


def compose(g, h):
    """(g o h)(x) = g(h(x))."""
    return tuple(g[h[i]] for i in range(len(h)))


def inverse(g):
    inv = [0] * len(g)
    for i, gi in enumerate(g):
        inv[gi] = i
    return tuple(inv)


def generators(q, pts):
    """A generating set for G = GSp(4,q)/F_q^*, verified by its order.

    The four transvections along a hyperbolic basis generate only a proper
    subgroup (order 288 at q=3), so the four mixed vectors e_i + e_j are added;
    that already gives PSp(4,q) (order 25,920 at q=3).  One similarity with a
    non-square multiplier supplies the index-2 part, giving |Sp(4,q)|.

    ``schreier_sims_order`` checks the result against |Sp(4,q)| = q^4(q^2-1)(q^4-1),
    so this is a verified generating set rather than an assumed one.
    """
    vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
            (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1)]
    gens = [transvection(q, v, pts) for v in vecs]
    a = next(x for x in range(2, q) if pow(x, (q - 1) // 2, q) == q - 1)
    gens.append(similarity(q, a, pts))
    return gens


def schreier_sims_order(gens, n):
    """Order of the permutation group generated by `gens` acting on range(n).

    Straight Schreier-Sims: pick a base point that some generator moves, build
    the orbit and a transversal, form the Schreier generators of the stabiliser,
    and recurse.  Deduplication of generators keeps this small for the groups
    here (degree at most 400, base length at most 6).
    """
    def reduce_gens(gs):
        seen = set()
        out = []
        for g in gs:
            if any(g[i] != i for i in range(n)):
                t = tuple(g)
                if t not in seen:
                    seen.add(t)
                    out.append(t)
        return out

    gs = reduce_gens(gens)
    if not gs:
        return 1
    b = None
    for i in range(n):
        if any(g[i] != i for g in gs):
            b = i
            break
    if b is None:
        return 1

    orbit = {b: tuple(range(n))}
    frontier = [b]
    while frontier:
        x = frontier.pop()
        tx = orbit[x]
        for g in gs:
            y = g[x]
            if y not in orbit:
                orbit[y] = compose(g, tx)
                frontier.append(y)

    schreier = []
    for x, tx in orbit.items():
        for g in gs:
            y = g[x]
            h = compose(inverse(orbit[y]), compose(g, tx))
            if any(h[i] != i for i in range(n)):
                schreier.append(h)
    sub = schreier_sims_order(schreier, n)
    return len(orbit) * sub


def point_transversal(gens, n, p0):
    """t_x with t_x(p0) = x for every x in the orbit of p0 (assumed transitive)."""
    ident = tuple(range(n))
    trans = {p0: ident}
    frontier = [p0]
    while frontier:
        x = frontier.pop()
        tx = trans[x]
        for g in gens:
            y = g[x]
            if y not in trans:
                trans[y] = compose(g, tx)
                frontier.append(y)
    return trans


# ------------------------------------------------------- orbit machinery

def cap_orbits_direct(caps, gens):
    """Orbits of a small cap set under `gens` by explicit closure.  Small q only."""
    key = {c: i for i, c in enumerate(caps)}
    seen = [False] * len(caps)
    orbits = []
    for i, c in enumerate(caps):
        if seen[i]:
            continue
        comp = []
        stack = [c]
        seen[i] = True
        while stack:
            s = stack.pop()
            comp.append(s)
            for g in gens:
                img = tuple(sorted(g[x] for x in s))
                j = key.get(img)
                if j is not None and not seen[j]:
                    seen[j] = True
                    stack.append(img)
        orbits.append(sorted(comp))
    return orbits


def cap_orbits_via_point(caps_through_p0, p0, trans, gens):
    """Merge caps through p0 into G-orbits using the transversal of p0.

    Union-find: S is united with t_x^-1(S) for each x in S, which contains p0 and
    lies in the same G-orbit as S.  Every cap of the G-orbit that contains p0 is
    obtained this way, so the components are exactly the G-orbits.
    """
    parent = list(range(len(caps_through_p0)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    key = {c: i for i, c in enumerate(caps_through_p0)}
    inv_trans = {x: inverse(t) for x, t in trans.items()}
    for i, s in enumerate(caps_through_p0):
        for x in s:
            if x == p0:
                continue
            tinv = inv_trans[x]
            img = tuple(sorted(tinv[y] for y in s))
            j = key.get(img)
            if j is None:
                raise AssertionError("transversal image left the cap set")
            union(i, j)

    comps = {}
    for i in range(len(caps_through_p0)):
        comps.setdefault(find(i), []).append(i)
    return [sorted(v) for v in comps.values()]


# ---------------------------------------------------------------- driver

def analyse(q, k, verbose=True):
    pts = points(q)
    n = len(pts)
    nbr = collinear_mask(q, pts)
    gens = generators(q, pts)
    gorder = schreier_sims_order(gens, n)
    expected = q ** 4 * (q ** 2 - 1) * (q ** 4 - 1)
    out = {
        "q": q,
        "k": k,
        "num_points": n,
        "generator_count": len(gens),
        "group_order": str(gorder),
        "group_order_expected_Sp": str(expected),
        "group_order_ok": gorder == expected,
    }
    if verbose:
        print("q=%d n=%d |G|=%d expected=%d ok=%s"
              % (q, n, gorder, expected, gorder == expected), flush=True)

    p0 = 0
    caps, nodes, complete = enumerate_caps(nbr, k, must_include=p0)
    out["caps_through_p0"] = len(caps)
    out["enum_nodes"] = nodes
    out["enum_complete"] = complete
    if verbose:
        print("  caps through p0: %d (nodes %d, complete %s)" % (len(caps), nodes, complete),
              flush=True)

    if complete:
        total = len(caps) * n // k
        out["caps_total"] = total
        out["caps_total_integral"] = (len(caps) * n) % k == 0
        if verbose:
            print("  total caps = %d*%d/%d = %d" % (len(caps), n, k, total), flush=True)
        trans = point_transversal(gens, n, p0)
        out["transversal_size"] = len(trans)
        comps = cap_orbits_via_point(caps, p0, trans, gens)
        sizes = sorted(len(c) for c in comps)
        out["num_orbits"] = len(comps)
        out["orbit_caps_through_p0"] = sizes
        out["orbit_sizes"] = sorted(s * n // k for s in sizes)
        out["orbit_sizes_integral"] = all((s * n) % k == 0 for s in sizes)
        out["orbit_sizes_sum"] = sum(out["orbit_sizes"])
        out["orbit_size_divides_group"] = all(gorder % s == 0 for s in out["orbit_sizes"])
        out["stabiliser_orders"] = sorted(gorder // s for s in out["orbit_sizes"])
        if verbose:
            print("  orbits: %d  through-p0 sizes %s" % (len(comps), sizes), flush=True)
            print("  G-orbit sizes %s" % (out["orbit_sizes"],), flush=True)
    return out, caps, nbr, pts


def main(argv):
    qs = [int(a) for a in argv if not a.startswith("-")]
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(outdir, exist_ok=True)
    for q in qs:
        k = {2: 5, 3: 7, 5: 18}[q]
        res, caps, nbr, pts = analyse(q, k)
        path = os.path.join(outdir, "maxcap_q%d.json" % q)
        blob = json.dumps(res, indent=2, sort_keys=True) + "\n"
        with open(path, "wb") as f:
            f.write(blob.encode("ascii"))
        print("  wrote %s" % path, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
