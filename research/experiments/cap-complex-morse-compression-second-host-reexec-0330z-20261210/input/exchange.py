"""The interaction algebra of cap families.

Rounds 50-57 asked how many caps there are, and then how the automorphism
group moves them around.  This module asks a different question about the same
objects: how do two caps *relate*?

Three structures are computed, all of them exact integer data.

* The **intersection profile** of a family: for a cap C, the vector
  ``n_j(C) = #{C' : |C cap C'| = j}``.  Rounds 50-56 only ever used the size of
  a family; the profile says how the family is spread over the board.

* The **intersection numbers** ``p^l_ij`` of the relations
  ``R_j = {(C, C') : |C cap C'| = j}``: the number of C'' at relation j to a
  fixed C', among the caps at relation i to a fixed C.  When these are
  well defined the family is a coherent configuration, and the small integer
  matrices ``B_i`` are new invariants of the board.

* The **exchange graph**: vertices are the caps of a stratum, and C ~ C' when
  ``|C cap C'| = k - 1``, i.e. when one swap of a single point carries C to C'.
  Its components measure whether local search can walk between extremal caps at
  all, or whether the extremal caps are frozen in place.  This is the question
  the game lane answers for its own configurations (K0266, single-stone
  exchange graph, components by BFS); here it is asked of caps.

The exchange neighbours are generated from a *local* rule rather than a scan of
the stratum, which is what makes the large strata affordable.  For a cap C and
a point x of C, the points that may replace x are exactly the points outside C
that are not collinear with any point of ``C - {x}``.  The two methods are
computed independently in the tests and compared on every stratum.
"""

import importlib.util
import itertools
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
H34 = os.path.join(EXP, "h34-saturation-20261208")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# gfext is byte-identical in every copy on the tree, so one load serves both
# field sizes used here.
sys.path.insert(0, H34)
gfext = _load("gfext", os.path.join(H34, "gfext.py"))
herm = _load("herm", os.path.join(H34, "herm.py"))
sat = _load("sat", os.path.join(H34, "sat.py"))


# ------------------------------------------------------------------ the boards


def doily():
    """GQ(2,2): points are the 2-subsets of a 6-set, collinear iff disjoint."""
    pts = [(a, b) for a in range(6) for b in range(a + 1, 6)]
    n = len(pts)
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and not (set(pts[i]) & set(pts[j])):
                adj[i] |= 1 << j
    return {"name": "doily", "n": n, "adj": adj, "lines": None}


def herm_board():
    """H(3,4) on 45 points, with the line side GQ(2,4)."""
    g = herm.build(2)
    return {"name": "H(3,4)", "n": len(g["pts"]), "adj": g["adj"],
            "ladj": g["ladj"], "lines": g["lines"]}


FIELDS = {
    2: lambda: gfext.GF(2, 1, [0, 1]),
    3: lambda: gfext.GF(3, 1, [0, 1]),
    4: lambda: gfext.GF(2, 2, [1, 1, 1]),        # x^2 + x + 1 over F_2
}


def symp_board(q):
    """Points, point adjacency and line adjacency of W(3,q) over GF(q).

    ``gfext.build`` also builds this board, but it imports numpy, which the
    locked environment does not provide.  So the board is rebuilt here from
    gfext's field tables, and the strong regularity parameters are asserted
    rather than assumed: v = (q+1)(q^2+1), degree q^2+q, lambda q-1, mu q+1.
    """
    F = FIELDS[q]()
    assert F.is_field(), q
    qq = F.q
    add, mul, inv, one = F.add, F.mul, F.inv, F.one

    pts, seen = [], set()
    for v in itertools.product(range(qq), repeat=4):
        if not any(v):
            continue
        nz = next(x for x in v if x != 0)
        cand = tuple(mul[inv[nz]][x] for x in v)
        if cand not in seen:
            seen.add(cand)
            pts.append(cand)
    n = len(pts)
    assert n == (q + 1) * (q * q + 1), (n, q)
    pidx = {p: i for i, p in enumerate(pts)}

    def bilin(x, y):
        # alternating form x0 y2 - x2 y0 + x1 y3 - x3 y1
        acc = 0
        for a, b, c, d in ((0, 2, 2, 0), (1, 3, 3, 1)):
            acc = add[acc][mul[x[a]][y[b]]]
            acc = add[acc][F.neg[mul[x[c]][y[d]]]]
        return acc

    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if bilin(pts[i], pts[j]) == 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i

    def srg(A, nv):
        deg = {bin(A[i]).count("1") for i in range(nv)}
        lam, mu = set(), set()
        for u in range(nv):
            for v in range(u + 1, nv):
                c = (A[u] & A[v]).bit_count()
                (lam if (A[u] >> v) & 1 else mu).add(c)
        return {"degrees": sorted(deg), "lambda": sorted(lam),
                "mu": sorted(mu)}

    st = srg(adj, n)
    assert st == {"degrees": [q * q + q], "lambda": [q - 1],
                  "mu": [q + 1]}, st

    # Totally isotropic lines: spans of orthogonal pairs.
    lines = set()
    for i, p in enumerate(pts):
        for j in bits(adj[i]):
            if j < i:
                continue
            span = set()
            for a in range(qq):
                w = tuple(add[p[t]][mul[a][pts[j][t]]] for t in range(4))
                if not any(w):
                    continue
                nz = next(x for x in w if x != 0)
                span.add(tuple(mul[inv[nz]][x] for x in w))
            # the point at infinity of the affine line p + a v is v itself
            nz = next(x for x in pts[j] if x != 0)
            span.add(tuple(mul[inv[nz]][x] for x in pts[j]))
            assert len(span) == q + 1, (len(span), q + 1)
            lines.add(frozenset(pidx[t] for t in span))
    assert len(lines) == n, (len(lines), n)
    line_sets = [sorted(s) for s in lines]
    for s in line_sets:
        for a in range(len(s)):
            for b in range(a + 1, len(s)):
                assert (adj[s[a]] >> s[b]) & 1

    ladj = [0] * len(line_sets)
    for i in range(len(line_sets)):
        si = set(line_sets[i])
        for j in range(i + 1, len(line_sets)):
            if si & set(line_sets[j]):
                ladj[i] |= 1 << j
                ladj[j] |= 1 << i
    lst = srg(ladj, len(line_sets))
    assert lst == st, (lst, st)

    return {"name": "W(3,%d)" % q, "q": q, "n": n, "adj": adj,
            "ladj": ladj, "lines": line_sets}


# ------------------------------------------------------------ cap enumeration


def bits(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def maximal_caps(adj, n, k, node_cap=20_000_000):
    """Every maximal cap of size exactly k, as a set of masks.

    A cap is maximal when the union of the closed neighbourhoods of its points
    is the whole board.  The solver checks that condition before recording.
    """
    out = set()
    info = sat.enumerate_maximal_caps(
        adj, n, k, fix0=False, node_cap=node_cap, on_cap=out.add)
    if not info["exhausted"]:
        raise RuntimeError("node budget exhausted at k=%d" % k)
    return sorted(out), info


def is_cap(adj, mask):
    for v in bits(mask):
        if adj[v] & mask:
            return False
    return True


def is_maximal(adj, n, mask):
    full = (1 << n) - 1
    closed = 0
    for v in bits(mask):
        closed |= adj[v] | (1 << v)
    return closed == full


# ------------------------------------------------------------------ the algebra


def intersection_table(masks):
    """M[i * N + j] = |cap_i cap cap_j|, as a bytearray.

    Entries are at most k <= 255 for every board here, so one byte suffices and
    the 4320-cap stratum costs 18 MB instead of a list of Python ints.
    """
    N = len(masks)
    M = bytearray(N * N)
    for i in range(N):
        a = masks[i]
        row = i * N
        for j in range(i + 1, N):
            v = (a & masks[j]).bit_count()
            M[row + j] = v
            M[j * N + i] = v
    return M


def profiles(masks, M=None):
    """n_j(C) for every cap, as a list of dicts keyed by intersection size."""
    N = len(masks)
    if M is None:
        M = intersection_table(masks)
    out = []
    for i in range(N):
        row = i * N
        prof = {}
        for j in range(N):
            if i == j:
                continue
            prof[M[row + j]] = prof.get(M[row + j], 0) + 1
        out.append(prof)
    return out


def profile_summary(profs):
    """The distinct profiles and how often each occurs."""
    seen = {}
    for p in profs:
        key = tuple(sorted(p.items()))
        seen[key] = seen.get(key, 0) + 1
    return [{"profile": dict(k), "caps": v} for k, v in sorted(seen.items())]


def intersection_numbers(masks):
    """p[l][i][j]: caps C'' at relation j to a fixed C' at relation i to C.

    Computed for every C and C' and required to be the same for all such pairs;
    ``None`` entries mark a pair that never occurs.  Raises if the value
    depends on the choice of pair, which would mean the relations are not an
    association scheme and the matrix would be meaningless.
    """
    N = len(masks)
    M = intersection_table(masks)
    classes = sorted({M[i * N + j] for i in range(N) for j in range(N)
                      if i != j})
    idx = {c: t for t, c in enumerate(classes)}
    d = len(classes)
    # p[(l, i)] accumulates a vector over j for one representative pair.
    rep = {}
    for l in classes:
        for i in classes:
            rep[(l, i)] = None
    checked = 0
    for a in range(N):
        rowa = a * N
        for b in range(N):
            if a == b:
                continue
            l = M[rowa + b]
            for i in classes:
                vec = [0] * d
                hit = 0
                for c in range(N):
                    if M[rowa + c] != i or c == a:
                        continue
                    hit += 1
                    vec[idx[M[b * N + c]]] += 1
                if hit == 0:
                    continue
                old = rep[(l, i)]
                if old is None:
                    rep[(l, i)] = vec
                elif old != vec:
                    raise AssertionError(
                        "p^l_ij not well defined at l=%d i=%d" % (l, i))
                checked += 1
    return {"classes": classes, "p": {k: v for k, v in rep.items()},
            "pairs_checked": checked}


def char_poly(mat):
    """Characteristic polynomial by the Faddeev-LeVerrier recurrence.

    Returns the coefficient list [1, c1, ..., cn] of
    det(x I - mat) over the integers, so that a pin can compare exact data
    rather than floating point eigenvalues.
    """
    n = len(mat)
    # Faddeev-LeVerrier: M_k = mat*M_{k-1} + c_k I, c_k = -tr(mat*M_k)/k.
    Mk = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        prod = [[sum(mat[i][t] * Mk[t][j] for t in range(n))
                 for j in range(n)] for i in range(n)]
        tr = sum(prod[i][i] for i in range(n))
        ck = -tr / k
        coeffs.append(ck)
        Mk = [[prod[i][j] + (ck if i == j else 0) for j in range(n)]
              for i in range(n)]
    out = []
    for c in coeffs:
        if c.denominator != 1:
            raise AssertionError("non-integral coefficient %s" % c)
        out.append(int(c))
    return out


# ------------------------------------------------------------- exchange graph


def swap_neighbours(adj, n, cap):
    """Every cap C - {x} + {y} of the same size, by the local perp rule."""
    full = (1 << n) - 1
    pts = bits(cap)
    out = []
    for x in pts:
        forb = 0
        for z in pts:
            if z != x:
                forb |= adj[z]
        allow = full & ~forb & ~cap
        while allow:
            low = allow & -allow
            out.append(((cap ^ (1 << x)) | low, x, low.bit_length() - 1))
            allow ^= low
    return out


def exchange_graph(adj, n, masks):
    """Adjacency lists of the single-swap graph on a stratum.

    ``escaped`` counts swaps whose result is a cap of the same size that is not
    a vertex of the stratum, i.e. an intermediate maximal cap that can be
    swapped into a cap that is extendable.  Those edges are dropped, and the
    count is reported so the loss is visible rather than silent.
    """
    index = {m: i for i, m in enumerate(masks)}
    N = len(masks)
    nbrs = [set() for _ in range(N)]
    swaps = 0
    escaped = 0
    for i, cap in enumerate(masks):
        for m2, _x, _y in swap_neighbours(adj, n, cap):
            swaps += 1
            j = index.get(m2)
            if j is None:
                escaped += 1
            else:
                nbrs[i].add(j)
    return [sorted(s) for s in nbrs], {"swaps": swaps, "escaped": escaped}


def components(nbrs):
    """Connected components, each as a sorted list of vertex indices."""
    seen = [False] * len(nbrs)
    comps = []
    for s in range(len(nbrs)):
        if seen[s]:
            continue
        stack = [s]
        seen[s] = True
        comp = []
        while stack:
            v = stack.pop()
            comp.append(v)
            for w in nbrs[v]:
                if not seen[w]:
                    seen[w] = True
                    stack.append(w)
        comps.append(sorted(comp))
    comps.sort(key=lambda c: (-len(c), c[0]))
    return comps


def diameters(nbrs, exact_limit=500):
    """Exact diameter for small components, a double-sweep bound for big ones.

    BFS from every vertex is O(V*E); that is affordable up to `exact_limit`
    vertices and nowhere near affordable for a component of a few thousand, so
    larger components get the standard double sweep, which is a lower bound on
    the diameter and is labelled as such.
    """
    out = []
    for comp in components(nbrs):
        size = len(comp)
        if size == 1:
            out.append({"size": 1, "diameter": 0, "exact": True})
            continue
        compset = set(comp)

        def sweep(s):
            dist = {s: 0}
            queue = [s]
            head = 0
            far = s
            while head < len(queue):
                v = queue[head]
                head += 1
                for w in nbrs[v]:
                    if w in compset and w not in dist:
                        dist[w] = dist[v] + 1
                        if dist[w] > dist[far]:
                            far = w
                        queue.append(w)
            if len(dist) != size:
                raise AssertionError("component not connected in BFS")
            return far, dist[far]

        if size <= exact_limit:
            best = 0
            for s in comp:
                best = max(best, sweep(s)[1])
            out.append({"size": size, "diameter": best, "exact": True})
        else:
            u = sweep(comp[0])[0]
            out.append({"size": size, "diameter": sweep(u)[1],
                        "exact": False})
    return out


# ------------------------------------------------------------------ flag data


def flag_counts(small, large):
    """For each cap of `small`, how many caps of `large` contain it."""
    out = []
    for s in small:
        out.append(sum(1 for L in large if (L & s) == s))
    return out


# ------------------------------------------------- reconfiguration by depth


def layer_graph(M, N, floor):
    """Union of the relations R_j with j >= floor.

    This is the *d-swap* graph for floor = k - d.  A d-swap replaces d points
    at once, and any two caps at intersection at least k-d can be joined that
    way; going through intermediate caps of smaller size adds nothing, because
    the only size-(k-1) caps containing a maximum cap C are the C - {x}, and
    re-extending one of those is a single swap.
    """
    nbrs = [[] for _ in range(N)]
    for i in range(N):
        row = i * N
        for j in range(i + 1, N):
            if M[row + j] >= floor:
                nbrs[i].append(j)
                nbrs[j].append(i)
    return nbrs
