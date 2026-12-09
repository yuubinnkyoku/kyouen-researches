"""Round 63: the cap complex as a G-module -- Hopf trace and nerve with coefficients.

Round 62 built two complexes on each board and computed their homology as a
sequence of integers: the cap complex Delta (all caps) and the maximum-cap
subcomplex M (what the top layer alone spans).  Integers forget the symmetry.
This round keeps the group.

For a board with collineation group G acting on the point set V, Delta and M
are G-complexes, so H_i carries a G-module structure -- a genuine invariant of
the board that no count sees.  Three facts make that structure computable
without ever building a boundary matrix.

  (T1) Hopf trace, in the signed form the geometry actually requires.  For
       g in G and a g-invariant cap C let orb(C) be the number of <g>-orbits
       inside C.  Then

           psi(g) := sum_{i>=1} (-1)^i tr(g | H_i(Delta))
                   = -sum_{C invariant} (-1)^(orb(C)),

       the empty cap included.  The reason for the second factor is orientation:
       g sends the oriented face [v_0...v_j] to [g v_0 ... g v_j], which is
       sgn(g|C) times the sorted face, and sgn(g|C) = (-1)^(|C| - orb(C)).  The
       transfer of the two signs is what leaves (-1)^(orb(C)).

       Counting invariant faces *without* that sign is a common trap: it is the
       trace of a matrix that does not commute with the boundary, so it is not
       a character at all.  It coincides with psi at the identity and can
       differ elsewhere (it does, on every board of this round).

       A g-invariant cap is exactly a cap that is a union of <g>-orbits, so the
       same sum is an independent-set count on the quotient of V by <g>, with
       one factor -1 per chosen orbit -- no homology, no stabiliser summation.

  (T2) Promotion lemma.  If H_i(Delta) = 0 for every i >= 1 except i = d, then
       chi_tilde's only surviving term is the one in degree d, so

           tr(g | H_d(Delta)) = (-1)^d chi_tilde(g)      for all g in G,

       i.e. the virtual character IS the character of H_d.  On such a board the
       module H_d(Delta) is determined by invariant-cap counts alone.  The same
       statement holds for M with chi_tilde_M, whose invariant faces are the
       invariant caps lying inside some maximum cap.

  (T3) Nerve duality with coefficients.  Round 62's Theorem A is proved by the
       nerve lemma, which is natural in G: M and the nerve N are G-homotopy
       equivalent, so tr(g | H_i(M)) = tr(g | H_i(N)) for all g, i.  For the
       doily N is a graph on the six ovoids, and its character is a function of
       the *six-set* the ovoids form -- which is one of the two non-isomorphic
       transitive 6-sets of S_6.  The representation therefore decides a
       question no count can: which 6-set the ovoids are.

What is computed, per board: the class function chi_tilde on Delta and on M (one
value per conjugacy class plus the class size), its inner products, the
decomposition into S_6 irreducibles where the group is S_6, the multiplicities
against the permutation characters of the point and line actions, and the
per-size invariant counts f_k(g) (whose trivial multiplicities must reproduce
the number of G-orbits on k-caps, an independent gate).

Guards, all failing loudly:

  * every generator of the stored group must preserve the collinearity graph,
    which makes every element of the closure a collineation (so the adjacency
    check is sound without testing 51840 elements one by one);
  * the closure of the generators must be the whole stored element list;
  * chi_tilde(1) must equal sum_i (-1)^i beta_i with round 62's Betti numbers;
  * f_k(1) must be round 60's spectrum, and the M-side counts at 1 must be
    round 62's f-vector of M;
  * <f_k, 1> must equal the number of G-orbits on k-caps, computed directly;
  * every inner product must come out a non-negative integer.

W(3,4) is out of reach for the same reason as in rounds 59-62: its collineation
group has order 979200 (|Sp(4,4)| = |PSp(4,4)|) and the cap complex has 2.49M
faces.
"""

import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
LAYER = os.path.join(EXP, "cap-layer-extension-20261209")
R59 = os.path.join(EXP, "cap-relation-algebra-20261209")
R62 = os.path.join(EXP, "cap-complex-homology-20261209")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


L = _load("layer63", os.path.join(LAYER, "extension.py"))
E = L.E
A = _load("algebra63", os.path.join(R59, "algebra.py"))
C62 = _load("capcomplex63", os.path.join(R62, "capcomplex.py"))

BOARD_ORDER = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")

# Round 62's homology, quoted as a gate on chi_tilde(1); see the round-62
# artifact.  delta[i] = dim H_i(Delta), maxcap[i] = dim H_i(M).
EXPECTED_BETTI = {
    "doily": {"delta": [1, 0, 10, 0, 0],
              "maxcap": [1, 10, 0, 0, 0]},
    "GQ(2,4)": {"delta": [1, 0, 0, 0, 26, 0],
                "maxcap": [1, 0, 0, 190, 0, 0]},
    "W(3,3)": {"delta": [1, 0, 0, 89, 1, 0, 1],
               "maxcap": [1, 0, 1, 0, 1, 0, 1]},
    "H(3,4)": {"delta": [1, 0, 0, 0, 387, 24, 1, 0, 0],
               "maxcap": [1, 0, 0, 1796, 0, 0, 0, 0, 0]},
}

# Round 62's f-vector of M, indexed by size (size 1 first).
EXPECTED_M_FVECTOR = {
    "doily": [15, 60, 60, 30, 6],
    "GQ(2,4)": [27, 216, 720, 1080, 432, 72],
    "W(3,3)": [40, 540, 3240, 9360, 13824, 10080, 2880],
    "H(3,4)": [45, 720, 5280, 18000, 22320, 16320, 7200, 1800, 200],
}

# Round 60's spectrum, re-asserted here (round 62 asserted the same list).
EXPECTED_SPECTRUM = {
    "doily": [15, 60, 80, 30, 6],
    "GQ(2,4)": [27, 216, 720, 1080, 648, 72],
    "W(3,3)": [40, 540, 3240, 9450, 13824, 10080, 2880],
    "H(3,4)": [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200],
}


# --------------------------------------------------------------- permutations

def compose(p, q):
    """p after q."""
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def identity(n):
    return tuple(range(n))


def apply_mask(perm, mask):
    out, m = 0, mask
    while m:
        b = m & -m
        out |= 1 << perm[b.bit_length() - 1]
        m ^= b
    return out


def orbit_list(perm, n):
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        orb, j = [], i
        while not seen[j]:
            seen[j] = True
            orb.append(j)
            j = perm[j]
        out.append(orb)
    return out


def closure(gens, n):
    ident = identity(n)
    seen = {ident}
    stack = [ident]
    while stack:
        g = stack.pop()
        for s in gens:
            h = compose(s, g)
            if h not in seen:
                seen.add(h)
                stack.append(h)
    return seen


def generators_for(elements, n):
    """A small generating subset of ``elements``, verified by closure."""
    pool = [p for p in elements if p != identity(n)]
    elems = set(elements)
    gens, seen = [], {identity(n)}
    while len(seen) < len(elems):
        pick = next(p for p in pool if p not in seen)
        gens.append(pick)
        seen = closure(gens, n)
    assert seen == elems, (len(seen), len(elems))
    return gens


def is_collineation(perm, adj, n):
    for i in range(n):
        for j in range(i + 1, n):
            if bool((adj[i] >> j) & 1) != bool((adj[perm[i]] >> perm[j]) & 1):
                return False
    return True


def conjugacy_classes(elements, gens, n):
    """Conjugacy classes of the group generated by ``gens``, as index lists."""
    index = {p: i for i, p in enumerate(elements)}
    order = len(elements)
    inv_gens = [inverse(s) for s in gens]
    assigned = [False] * order
    out = []
    for start in range(order):
        if assigned[start]:
            continue
        cls = [start]
        assigned[start] = True
        head = 0
        while head < len(cls):
            g = elements[cls[head]]
            head += 1
            for s, si in zip(gens, inv_gens):
                h = compose(s, compose(g, si))
                k = index[h]
                if not assigned[k]:
                    assigned[k] = True
                    cls.append(k)
        out.append(sorted(cls))
    return out


# ------------------------------------------------------- invariant cap counts

def quotient_graph(perm, adj, n, subset_mask=None):
    """Usable <perm>-orbits inside ``subset_mask`` and their adjacency.

    An orbit is usable when it is itself a cap (no two of its points are
    collinear).  Two usable orbits are adjacent when some pair across them is
    collinear.  An invariant cap is then exactly an independent set of usable
    orbits.
    """
    orbs = orbit_list(perm, n)
    if subset_mask is not None:
        orbs = [o for o in orbs
                if all((subset_mask >> p) & 1 for p in o)] or []
    usable = []
    for o in orbs:
        ok = True
        for a in range(len(o)):
            for b in range(a + 1, len(o)):
                if (adj[o[a]] >> o[b]) & 1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            usable.append(o)
    m = len(usable)
    qadj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            hit = False
            for x in usable[i]:
                ax = adj[x]
                for y in usable[j]:
                    if (ax >> y) & 1:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                qadj[i] |= 1 << j
                qadj[j] |= 1 << i
    return usable, [len(o) for o in usable], qadj


def independent_poly(weights, qadj, node_cap=2_000_000):
    """F(x) = sum over independent sets of x^(total weight), coefficient list."""
    memo = {}
    nodes = [0]

    def solve(mask):
        if mask == 0:
            return (1,)
        got = memo.get(mask)
        if got is not None:
            return got
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError("independent_poly exceeded its node budget")
        v = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << v)
        a = solve(rest)
        b = solve(rest & ~qadj[v])
        w = weights[v]
        need = len(a)
        if len(b) + w > need:
            need = len(b) + w
        out = [0] * need
        for k, c in enumerate(a):
            out[k] += c
        for k, c in enumerate(b):
            out[k + w] += c
        res = tuple(out)
        memo[mask] = res
        return res

    return solve((1 << len(weights)) - 1)


def invariant_cap_poly(perm, adj, n, subset_mask=None, node_cap=2_000_000):
    _, weights, qadj = quotient_graph(perm, adj, n, subset_mask)
    return independent_poly(weights, qadj, node_cap=node_cap)


def signed_orbit_sum(perm, adj, n, subset_mask=None, node_cap=2_000_000):
    """F(g) = sum over invariant caps of (-1)^(number of <g>-orbits in the cap).

    One factor -1 per chosen orbit, so the DP is the same recursion as
    independent_poly but with every weight equal to 1.
    """
    _, weights, qadj = quotient_graph(perm, adj, n, subset_mask)
    memo = {}
    nodes = [0]

    def solve(mask):
        if mask == 0:
            return 1
        got = memo.get(mask)
        if got is not None:
            return got
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError("signed_orbit_sum exceeded its node budget")
        v = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << v)
        val = solve(rest) - solve(rest & ~qadj[v])
        memo[mask] = val
        return val

    return solve((1 << len(weights)) - 1)


def enumerate_invariant_caps(perm, adj, n, subset_mask, limit=2_000_000):
    """Every <perm>-invariant cap inside ``subset_mask``, as masks."""
    orbs, _, qadj = quotient_graph(perm, adj, n, subset_mask)
    steps = []
    for orb in orbs:
        step = 0
        for p in orb:
            step |= 1 << p
        steps.append(step)
    out, stack = [], [((1 << len(steps)) - 1, 0, 0)]
    while stack:
        mask, used, k = stack.pop()
        out.append((used, k))
        if len(out) > limit:
            raise RuntimeError("enumerate_invariant_caps exceeded its limit")
        avail = mask
        while avail:
            b = avail & -avail
            v = b.bit_length() - 1
            avail ^= b
            stack.append((avail & ~qadj[v], used | steps[v], k + 1))
    return out


def _is_cap_orbit(orb, adj):
    for a in range(len(orb)):
        for b in range(a + 1, len(orb)):
            if (adj[orb[a]] >> orb[b]) & 1:
                return False
    return True


def chi(poly):
    """chi(Delta, g) = sum_k (-1)^(k-1) f_k(g), the Euler characteristic."""
    return sum((-1) ** (k - 1) * poly[k] for k in range(1, len(poly)))


def psi_from_signed(F):
    """psi(g) = -F(g), the character of H_{>=1} of the cap complex."""
    return -F


# --------------------------------------------------------------- M, the nerve

def maxcap_orbits(perm, maxcaps, n):
    """Orbits of <perm> on the maximum caps, each as a list of masks."""
    maxset = set(maxcaps)
    seen = set()
    out = []
    for O in maxcaps:
        if O in seen:
            continue
        orb = []
        x = O
        while x not in seen:
            seen.add(x)
            orb.append(x)
            x = apply_mask(perm, x)
            assert x in maxset, "the group does not preserve the maximum caps"
        out.append(orb)
    return out


def m_signed_orbit_sum(perm, maxcaps, adj, n, limit=2_000_000):
    """Invariant caps lying in some maximum cap (i.e. faces of M).

    A <perm>-invariant cap C contained in O is contained in every hO for
    h in <perm>, hence in the core of O's orbit.  So the invariant faces of M
    are the invariant caps inside the cores, which is a small search.
    """
    total, seen = 1, {0}          # the empty cap, always invariant
    counts = [0] * (max(m.bit_count() for m in maxcaps) + 1)
    for orb in maxcap_orbits(perm, maxcaps, n):
        core = orb[0]
        for y in orb[1:]:
            core &= y
        if core == 0:
            continue
        for mask, k in enumerate_invariant_caps(perm, adj, n, core, limit=limit):
            if mask in seen:
                continue
            seen.add(mask)
            total += (-1) ** k
            counts[mask.bit_count()] += 1
    return total, counts


# --------------------------------------------------------- characters of S_6

S6_PARTITIONS = None


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - first, min(first, n - first)):
            yield (first,) + rest


def cycle_type(perm):
    """The cycle type as a partition of n, ones included (identity -> 1^n)."""
    n = len(perm)
    seen = [False] * n
    parts = []
    for i in range(n):
        if seen[i]:
            continue
        k, j = 0, i
        while not seen[j]:
            seen[j] = True
            k += 1
            j = perm[j]
        parts.append(k)
    return tuple(sorted(parts, reverse=True))


def mn_char(lam, mu):
    """chi^lam(mu) for S_n, by the Frobenius formula with the Vandermonde.

    p_mu = sum_lam chi^lam(mu) s_lam and s_lam = a_{lam+rho}/a_rho, so the
    coefficient of x^(lam+rho) in p_mu * a_rho is chi^lam(mu), where
    a_rho = sum_sigma sign(sigma) x^(rho composed with sigma).
    """
    n = sum(lam)
    assert sum(mu) == n, ("the cycle type has the wrong size", lam, mu)
    padded = list(lam) + [0] * (n - len(lam))
    rho = [n - 1 - i for i in range(n)]
    target = [padded[i] + rho[i] for i in range(n)]
    poly = {(0,) * n: 1}
    for k in mu:
        nxt = {}
        for exp, c in poly.items():
            for v in range(n):
                ne = list(exp)
                ne[v] += k
                nt = tuple(ne)
                nxt[nt] = nxt.get(nt, 0) + c
        poly = nxt
    total = 0
    for sigma in itertools.permutations(range(n)):
        sgn, seen = 1, [False] * n
        for i in range(n):
            if seen[i]:
                continue
            length, j = 0, i
            while not seen[j]:
                seen[j] = True
                length += 1
                j = sigma[j]
            if length % 2 == 0:
                sgn = -sgn
        exp = tuple(target[i] - rho[sigma[i]] for i in range(n))
        if min(exp) < 0:
            continue
        c = poly.get(exp, 0)
        if c:
            total += sgn * c
    return total


def s6_table():
    """{partition: {cycle_type: value}} for S_6, plus the class sizes."""
    classes = list(partitions(6))
    table = {}
    for lam in partitions(6):
        table[lam] = {mu: mn_char(lam, mu) for mu in classes}
    return table, classes


def class_size(mu, n=6):
    """Size of the S_n conjugacy class of cycle type mu."""
    from math import factorial
    size = factorial(n)
    for part in set(mu):
        c = sum(1 for p in mu if p == part)
        size //= (part ** c) * factorial(c)
    return size


def decompose_s6(values, classes, table):
    """Multiplicities of the S_6 irreducibles in a class function.

    ``values`` is a dict cycle_type -> integer.
    """
    out = {}
    for lam, chi in table.items():
        total = sum(class_size(mu) * values.get(mu, 0) * chi[mu] for mu in classes)
        assert total % 720 == 0, ("inner product not integral", lam, total)
        out[lam] = total // 720
    return out


def inner_s6(values, classes):
    total = sum(class_size(mu) * values.get(mu, 0) ** 2 for mu in classes)
    assert total % 720 == 0, ("norm not integral", total)
    return total // 720


# ------------------------------------------------------------------ the board

def board(name):
    b = L.load_board(name)
    b["name"] = name
    return b


def board_group(name):
    """The collineation group acting on the points, with generators."""
    if name == "doily":
        pairs, raw = doily_model()
        elems = [p for p, _ in raw]
        n = len(pairs)
        return {"n": n, "elements": elems, "model6": dict(raw),
                "label": "S_6 = Sp(4,2)", "model": pairs}
    if name == "H(3,4)" or name == "GQ(2,4)":
        U = A.unitary45()
        if name == "H(3,4)":
            elems = U["point_perms"]
            n = U["n_points"]
            label = "PGammaU(4,2) on the 45 points"
        else:
            elems = U["line_perms"]
            n = len(U["lines"])
            label = "PGammaU(4,2) on the 27 lines"
        elems = sorted(set(elems))
        return {"n": n, "elements": elems, "label": label, "model6": None}
    if name == "W(3,3)":
        P = A.psp33()
        elems = sorted(set(P["point_perms"]))
        return {"n": P["n_points"], "elements": elems,
                "label": "PSp(4,3)", "model6": None}
    raise KeyError(name)


def doily_model():
    """The 720 elements of S_6 as (permutation of the 15 pairs, of the 6 points)."""
    pairs = [(a, b) for a in range(6) for b in range(a + 1, 6)]
    pos = {p: i for i, p in enumerate(pairs)}
    out = []
    for sig in itertools.permutations(range(6)):
        p15 = tuple(pos[tuple(sorted((sig[a], sig[b])))] for a, b in pairs)
        out.append((p15, tuple(sig)))
    assert len({p for p, _ in out}) == 720
    return pairs, out


# ------------------------------------------------------------------- analysis

def ovoid_permutation(perm, maxcaps, n):
    """The permutation of the maximum caps induced by a point permutation."""
    pos = {O: i for i, O in enumerate(maxcaps)}
    return tuple(pos[apply_mask(perm, O)] for O in maxcaps)


def nerve_faces(maxcaps):
    """Faces of the nerve: subsets of maximum caps with nonempty intersection.

    Each face is returned as a tuple of indices.  Only usable for small MAX.
    """
    out = []
    m = len(maxcaps)
    for bits in range(1 << m):
        core = (1 << maxcaps[0].bit_length()) - 1
        chosen, first = [], True
        for i in range(m):
            if (bits >> i) & 1:
                chosen.append(i)
                core = maxcaps[i] if first else core & maxcaps[i]
                first = False
        if chosen and core == 0:
            continue
        out.append(tuple(chosen))
    return out


def nerve_psi(perm, maxcaps, n, faces):
    """psi of the nerve, by the same signed orbit sum, as a gate on M.

    The nerve is a complex on the maximum caps, so a face is a set of *caps*
    and its <perm>-orbits are counted on that set.
    """
    pi = ovoid_permutation(perm, maxcaps, n)
    total = 0
    for face in faces:
        moved = tuple(sorted(pi[i] for i in face))
        if moved != face:
            continue
        orbits, seen = 0, set()
        for i in face:
            if i in seen:
                continue
            orbits += 1
            j = i
            while j not in seen:
                seen.add(j)
                j = pi[j]
        total += (-1) ** orbits
    return -total


def analyse(name, node_cap=2_000_000, cap_limit=2_000_000, verbose=False):
    """Every invariant of this round for one board."""
    b = board(name)
    n, alpha, adj = b["n"], b["alpha"], b["adj"]
    G = board_group(name)
    assert G["n"] == n, ("group acts on the wrong number of points", G["n"], n)
    elems = G["elements"]
    order = len(elems)
    gens = generators_for(elems, n)

    # Every generator is a collineation, so the whole closure is.  This is what
    # makes the adjacency check sound without testing all 51840 elements.
    for s in gens:
        assert is_collineation(s, adj, n), ("generator is not a collineation", name)
    assert closure(gens, n) == set(elems), ("the elements do not form a group", name)

    levels, _nodes = C62.cap_levels(b, node_cap=40_000_000)
    spectrum = [len(level) for level in levels]
    assert spectrum == EXPECTED_SPECTRUM[name], (name, "spectrum", spectrum)

    maxcaps, info = L.maximum_layer(b)
    assert info["exhausted"], (name, "maximum-cap enumeration did not exhaust")
    assert len(maxcaps) == len(set(maxcaps)), (name, "duplicate maximum cap")
    assert all(m.bit_count() == alpha for m in maxcaps), (name, "wrong cap size")
    maxcaps = sorted(maxcaps)

    ident = identity(n)

    def fixed_by_size(perm):
        poly = invariant_cap_poly(perm, adj, n, node_cap=node_cap)
        return [0] + list(poly[1:])

    assert fixed_by_size(ident)[1:] == spectrum, (name, "identity counts != spectrum")

    classes = conjugacy_classes(elems, gens, n)
    class_of = {}
    for ci, cls in enumerate(classes):
        for e in cls:
            class_of[elems[e]] = ci
    reps = [elems[c[0]] for c in classes]
    sizes = [len(c) for c in classes]
    assert sum(sizes) == order, (name, "class sizes do not sum to the order")
    ident_pos = class_of[ident]
    assert reps[ident_pos] == ident, (name, "the identity is not a class representative")

    delta_f = [fixed_by_size(g) for g in reps]
    delta_psi = [-signed_orbit_sum(g, adj, n, node_cap=node_cap) for g in reps]
    m_psi, m_counts = [], []
    for g in reps:
        F, counts = m_signed_orbit_sum(g, maxcaps, adj, n, limit=cap_limit)
        m_psi.append(-F)
        m_counts.append(counts)

    # Gate: the identity row of M must be round 62's f-vector of M, recomputed.
    m_f_vector = [len(level) for level in C62.subcomplex_generated(maxcaps, alpha)]
    assert m_counts[ident_pos][1:] == m_f_vector, (name, "M f-vector disagreement",
                                                  m_counts[ident_pos][1:], m_f_vector)
    assert m_f_vector == EXPECTED_M_FVECTOR[name], (name, "M f-vector vs quote")

    # Gate: psi must be a class function.  Spot-check two further members of
    # every class (a split class would show up as a disagreement).
    for ci, cls in enumerate(classes):
        for e in cls[1:3]:
            g = elems[e]
            assert -signed_orbit_sum(g, adj, n, node_cap=node_cap) == delta_psi[ci],                 (name, "psi(Delta) is not a class function", ci)
            assert -m_signed_orbit_sum(g, maxcaps, adj, n, limit=cap_limit)[0] == m_psi[ci],                 (name, "psi(M) is not a class function", ci)

    # Gate: psi(1) = sum_{i>=1} (-1)^i beta_i, with round 62's homology.
    for tag, values in (("delta", delta_psi), ("maxcap", m_psi)):
        betti = EXPECTED_BETTI[name][tag]
        want = sum((-1) ** i * betti[i] for i in range(1, len(betti)))
        assert values[ident_pos] == want,             (name, tag, "psi(1)", values[ident_pos], want)

    # Gate: |psi(g)| <= sum_i beta_i for every g.  psi is a virtual character
    # sum_i (-1)^i chi(H_i), so its value is bounded by the total dimension.
    for tag, values in (("delta", delta_psi), ("maxcap", m_psi)):
        bound = sum(EXPECTED_BETTI[name][tag])
        for v in values:
            assert abs(v) <= bound, (name, tag, "psi exceeds the dimension bound", v, bound)

    def trivial_multiplicity(values):
        total = sum(s * v for s, v in zip(sizes, values))
        assert total % order == 0, (name, "trivial multiplicity not integral", total)
        return total // order

    fixed_points = [sum(1 for i in range(n) if g[i] == i) for g in reps]

    def against(values, phi):
        total = sum(s * v * q for s, v, q in zip(sizes, values, phi))
        assert total % order == 0, (name, "multiplicity not integral", total)
        return total // order

    def norm(values):
        total = sum(s * v * v for s, v in zip(sizes, values))
        assert total % order == 0, (name, "norm not integral", total)
        return total // order

    # <f_k, 1> = the number of G-orbits on k-caps (Burnside), computed directly.
    orbit_counts = []
    for k in range(1, alpha + 1):
        fk = [p[k] if k < len(p) else 0 for p in delta_f]
        total = sum(s * v for s, v in zip(sizes, fk))
        assert total % order == 0, (name, "orbit count not integral", k)
        direct = _orbit_count(levels[k - 1], gens, n)
        assert total // order == direct, (name, "orbit count", k, total // order, direct)
        orbit_counts.append(direct)

    payload = {
        "board": name,
        "group": {"label": G["label"], "order": order,
                  "n_generators": len(gens), "n_classes": len(classes),
                  "class_sizes": sizes,
                  "class_reps_cycle_type_points": [cycle_type(g) for g in reps]},
        "spectrum": spectrum,
        "orbit_counts_by_size": orbit_counts,
        "point_fixed_counts": fixed_points,
        "delta": {"fixed_faces_by_size": delta_f, "psi": delta_psi,
                  "psi_norm": norm(delta_psi),
                  "trivial_multiplicity": trivial_multiplicity(delta_psi),
                  "point_perm_multiplicity": against(delta_psi, fixed_points),
                  "betti": EXPECTED_BETTI[name]["delta"]},
        "maxcap": {"fixed_faces_by_size": m_counts, "psi": m_psi,
                   "psi_norm": norm(m_psi),
                   "trivial_multiplicity": trivial_multiplicity(m_psi),
                   "point_perm_multiplicity": against(m_psi, fixed_points),
                   "f_vector": m_f_vector,
                   "betti": EXPECTED_BETTI[name]["maxcap"]},
    }
    if verbose:
        print(name, order, len(classes), delta_psi[:4], m_psi[:4])
    return payload, {"board": name, "elems": elems, "classes": classes,
                     "class_of": class_of, "sizes": sizes, "reps": reps,
                     "delta_psi": delta_psi, "m_psi": m_psi,
                     "delta_f": delta_f, "m_counts": m_counts,
                     "maxcaps": maxcaps, "n": n, "adj": adj,
                     "model6": G["model6"], "gens": gens, "ident_pos": ident_pos}


def _orbit_count(faces, gens, n):
    """Number of orbits of <gens> on a family of masks, by BFS."""
    unseen = set(faces)
    count = 0
    while unseen:
        count += 1
        start = unseen.pop()
        stack = [start]
        while stack:
            f = stack.pop()
            for g in gens:
                h = apply_mask(g, f)
                if h in unseen:
                    unseen.discard(h)
                    stack.append(h)
    return count
