"""geom.py -- from-scratch geometry of the symplectic polar space W(3,q).

Written from the definition only; nothing is imported from, or copied out of,
any other experiment directory.  Standard library only.

    points of W(3,q)  :=  1-dimensional subspaces of V = F_q^4
    lines  of W(3,q)  :=  2-dimensional subspaces U of V that are *totally
                          isotropic* for a fixed nondegenerate alternating
                          bilinear form B, i.e. B(u,u') = 0 for all u,u' in U

Facts checked by `selftest()` below (all recomputed, none assumed):
    |points| = (q^2+1)(q+1) = 400   for q = 7
    |lines|  = (q^2+1)(q+1) = 400   for q = 7
    every line carries q+1 points, every point lies on q+1 lines
    two distinct points are collinear  <=>  B(p,q) = 0

Labelling conventions
---------------------
The stored witness files are plain index lists 0..N-1 and their enumeration is
*not* documented anywhere we are allowed to rely on, so we reconstruct it.
`point_orders()` enumerates the natural candidates:

  * sort the 1-spaces by their canonical representative, normalised either at
    the first or at the last nonzero coordinate taken in the order of a
    coordinate permutation `perm`.  Sorting by the lexicographically smallest
    representative == first-appearance order of the ascending lexicographic
    scan; sorting by the lexicographically largest representative ==
    first-appearance order of the *descending* lexicographic scan.  Both
    directions are produced, for all 4! = 24 coordinate orders.

A candidate labelling is accepted only if the stored set turns out to be a
genuine m-ovoid (every isotropic line meets it in exactly m points).  That test
is far too rigid to be passed by accident.
"""

from __future__ import annotations

import itertools
from typing import Dict, Iterable, List, Sequence, Tuple

# ---------------------------------------------------------------------------
# prime field
# ---------------------------------------------------------------------------


class Fp:
    """F_p for prime p, with a precomputed inverse table."""

    __slots__ = ("p", "inv", "neg")

    def __init__(self, p: int) -> None:
        self.p = p
        inv = [0] * p
        for a in range(1, p):
            for b in range(1, p):
                if a * b % p == 1:
                    inv[a] = b
                    break
            if inv[a] == 0:
                raise ValueError(f"{p} is not prime")
        self.inv = inv
        self.neg = [(-a) % p for a in range(p)]

    def scalar(self, a: int) -> Tuple[int, ...]:
        return tuple((x * a) % self.p for x in range(self.p))


# ---------------------------------------------------------------------------
# alternating forms
# ---------------------------------------------------------------------------
# A form is a list of (i, j, s) with i < j and s in {+1, -1}, meaning
#     B(u, v) = sum  s * (u_i v_j - u_j v_i) .
# Over a field of odd characteristic every nondegenerate alternating form on
# F_q^4 is GL(4,q)-equivalent to every other one, but the *line set on the
# fixed point labelling* depends on the choice, so the labelling search runs
# over several of them.

FORMS: Dict[str, Tuple[Tuple[int, int, int], ...]] = {
    # block-diagonal (symplectic basis e0,e1 | e2,e3), 3 pairings x signs
    "01+23": ((0, 1, 1), (2, 3, 1)),
    "01-23": ((0, 1, 1), (2, 3, -1)),
    "02+13": ((0, 2, 1), (1, 3, 1)),
    "02-13": ((0, 2, 1), (1, 3, -1)),
    "03+12": ((0, 3, 1), (1, 2, 1)),
    "03-12": ((0, 3, 1), (1, 2, -1)),
    # non-block-diagonal but still nondegenerate: the skew adjacency matrix of
    # the path 0-1-2-3 has a perfect matching, hence determinant != 0
    "path": ((0, 1, 1), (1, 2, 1), (2, 3, 1)),
    "path-rev": ((0, 1, 1), (1, 2, -1), (2, 3, 1)),
    "012+013": ((0, 1, 1), (0, 2, 1), (3, 2, 1)),
}


def form_matrix(q: int, form: Sequence[Tuple[int, int, int]]) -> List[List[int]]:
    """Skew-symmetric matrix M with B(u,v) = u^T M v (mod q)."""
    M = [[0] * 4 for _ in range(4)]
    for i, j, s in form:
        M[i][j] = (M[i][j] + s) % q
        M[j][i] = (M[j][i] - s) % q
    return M


def det_mod_p(M: Sequence[Sequence[int]], p: int) -> int:
    """Determinant over F_p by fraction-free elimination."""
    n = len(M)
    A = [[x % p for x in row] for row in M]
    det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = (-det) % p
        det = det * A[c][c] % p
        inv = pow(A[c][c], p - 2, p)
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv % p
                for k in range(c, n):
                    A[r][k] = (A[r][k] - f * A[c][k]) % p
    return det % p


def is_nondegenerate(q: int, form: Sequence[Tuple[int, int, int]]) -> bool:
    return det_mod_p(form_matrix(q, form), q) != 0


# ---------------------------------------------------------------------------
# points
# ---------------------------------------------------------------------------


def _canonical(v: Sequence[int], F: Fp) -> Tuple[int, ...]:
    """Representative of the 1-space <v> with its first nonzero entry equal to 1."""
    for x in v:
        if x:
            k = F.inv[x]
            return tuple((y * k) % F.p for y in v)
    raise ValueError("zero vector")


def all_points(q: int) -> Tuple[List[Tuple[int, ...]], Dict[Tuple[int, ...], int]]:
    """All 1-spaces of F_q^4, ordered by ascending canonical representative.

    The canonical representative (first nonzero entry = 1) is the smallest
    vector of its 1-space in lexicographic order, so this list *is* the
    first-appearance order of the plain lexicographic scan over F_q^4.
    """
    F = Fp(q)
    pts: List[Tuple[int, ...]] = []
    idx: Dict[Tuple[int, ...], int] = {}
    for v in itertools.product(range(q), repeat=4):
        if v == (0, 0, 0, 0):
            continue
        w = _canonical(v, F)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    return pts, idx


def point_orders(q: int) -> List[Tuple[str, List[int]]]:
    """Candidate point enumerations, as lists of `all_points(q)` ids in label order.

    For every permutation `perm` of the four coordinates we normalise each
    1-space at its first (resp. last) nonzero coordinate in `perm` order and
    sort by the resulting key, ascending and descending.  `first`+ascending is
    "sorted lexicographic canonical representatives" as well as "first
    appearance in an ascending lexicographic scan"; `last`+ascending is "first
    appearance in a descending lexicographic scan".
    """
    pts, _ = all_points(q)
    F = Fp(q)
    out: List[Tuple[str, List[int]]] = []
    for perm in itertools.permutations(range(4)):
        for mode in ("first", "last"):
            keys: List[Tuple[Tuple[int, ...], int]] = []
            for i, v in enumerate(pts):
                nz = [t for t in perm if v[t]]
                pivot = nz[0] if mode == "first" else nz[-1]
                k = F.inv[v[pivot]]
                w = tuple((x * k) % q for x in v)
                keys.append((tuple(w[t] for t in perm), i))
            for direction in ("asc", "desc"):
                order = [i for _, i in sorted(keys, reverse=(direction == "desc"))]
                out.append((f"{mode}-{direction}-{''.join(map(str, perm))}", order))
    return out


# ---------------------------------------------------------------------------
# geometry
# ---------------------------------------------------------------------------


class Geometry:
    """Point/line incidence of W(3,q) under one fixed alternating form."""

    __slots__ = ("q", "form", "points", "index", "lines", "point_lines", "adj", "M")

    def __init__(self, q: int, form: Sequence[Tuple[int, int, int]]) -> None:
        if not is_nondegenerate(q, form):
            raise ValueError("degenerate form")
        F = Fp(q)
        self.q = q
        self.form = tuple(form)
        pts, idx = all_points(q)
        self.points = pts
        self.index = idx
        n = len(pts)
        assert n == (q * q + 1) * (q + 1), (n, (q * q + 1) * (q + 1))
        M = form_matrix(q, form)
        self.M = M

        def B(u: Sequence[int], v: Sequence[int]) -> int:
            s = 0
            for a in range(4):
                ua = u[a]
                if ua:
                    Ma = M[a]
                    for b in range(4):
                        s += ua * Ma[b] * v[b]
            return s % q

        # --- lines, obtained as spans of orthogonal pairs of points ---------
        lines = set()
        seen = set()
        for i in range(n):
            pi = pts[i]
            for j in range(n):
                if j <= i:
                    continue
                # only orthogonal pairs span a totally isotropic 2-space
                if B(pi, pts[j]) % q:
                    continue
                key = (i, j)
                if key in seen:
                    continue
                L = set()
                qj = pts[j]
                for t in range(q):
                    w = tuple((pi[a] + t * qj[a]) % q for a in range(4))
                    L.add(idx[_canonical(w, F)])
                L.add(j)
                L = tuple(sorted(L))
                assert len(L) == q + 1, (len(L), q + 1)
                lines.add(L)
                seen.add(key)
        self.lines = sorted(lines)
        assert len(self.lines) == (q * q + 1) * (q + 1), len(self.lines)

        # --- derived incidence -------------------------------------------------
        point_lines: List[List[int]] = [[] for _ in range(n)]
        adj: List[List[int]] = [[] for _ in range(n)]
        for li, L in enumerate(self.lines):
            for p in L:
                point_lines[p].append(li)
                adj[p].extend(x for x in L if x != p)
        for p in range(n):
            adj[p].sort()
            assert len(point_lines[p]) == q + 1, (p, len(point_lines[p]))
            assert len(set(adj[p])) == (q + 1) * q, (p, len(set(adj[p])))
        self.point_lines = point_lines
        self.adj = adj

        # --- cross-check: collinear <=> B = 0 -------------------------------
        for p in range(n):
            expect = [j for j in range(n) if j != p and B(pts[p], pts[j]) == 0]
            assert expect == adj[p], p

    def count_nonisotropic_2spaces(self) -> int:
        """Number of 2-spaces of V that are *not* totally isotropic.

        Enumerated directly (spans of non-orthogonal point pairs) so that the
        split  isotropic + non-isotropic = Gaussian binomial [4 choose 2]_q  is
        checked by counting, not by subtraction.
        """
        F = Fp(self.q)
        idx = self.index
        q = self.q
        M = self.M
        pts = self.points
        n = len(pts)
        seen = set()
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                pj = pts[j]
                b = 0
                for a in range(4):
                    if pi[a]:
                        Ma = M[a]
                        for c in range(4):
                            b += pi[a] * Ma[c] * pj[c]
                if b % q == 0:
                    continue  # isotropic: already counted as a line
                L = set()
                for t in range(q):
                    w = tuple((pi[a] + t * pj[a]) % q for a in range(4))
                    L.add(idx[_canonical(w, F)])
                L.add(j)
                if len(L) != q + 1:
                    continue
                seen.add(tuple(sorted(L)))
        return len(seen)

    # -- convenient views ---------------------------------------------------
    def relabel(self, order: Sequence[int]) -> List[Tuple[int, ...]]:
        """Line list re-indexed so that base point `order[L]` gets label L."""
        inv = [0] * len(order)
        for lab, base in enumerate(order):
            inv[base] = lab
        return [tuple(sorted(inv[b] for b in L)) for L in self.lines]

    def relabel_adj(self, order: Sequence[int]) -> List[List[int]]:
        inv = [0] * len(order)
        for lab, base in enumerate(order):
            inv[base] = lab
        return [sorted(inv[b] for b in self.adj[b0]) for b0 in order]


# ---------------------------------------------------------------------------
# bitmask helpers (a point set is one integer over labels 0..N-1)
# ---------------------------------------------------------------------------


def mask_of(ids: Iterable[int]) -> int:
    m = 0
    for i in ids:
        m |= 1 << i
    return m


def mask_list(lines: Sequence[Sequence[int]]) -> List[int]:
    return [mask_of(L) for L in lines]


def popcount(x: int) -> int:
    return x.bit_count()


def loads(line_masks: Sequence[int], S: int) -> List[int]:
    return [popcount(L & S) for L in line_masks]


def load_hist(line_masks: Sequence[int], S: int) -> Dict[int, int]:
    h: Dict[int, int] = {}
    for L in line_masks:
        k = popcount(L & S)
        h[k] = h.get(k, 0) + 1
    return dict(sorted(h.items()))


def adj_masks(adj: Sequence[Sequence[int]]) -> List[int]:
    return [mask_of(a) for a in adj]


def induced_degrees_from_masks(adjm: Sequence[int], S: int) -> List[int]:
    return [popcount(adjm[v] & S) if (S >> v) & 1 else 0 for v in range(len(adjm))]


def induced_edges_from_masks(adjm: Sequence[int], S: int) -> int:
    tot = 0
    for v in range(len(adjm)):
        if (S >> v) & 1:
            tot += popcount(adjm[v] & S)
    assert tot % 2 == 0
    return tot // 2


def induced_components(adj: Sequence[Sequence[int]], S: int) -> List[int]:
    """Sizes of the connected components of the induced subgraph on S."""
    verts = [v for v in range(len(adj)) if (S >> v) & 1]
    seen = set()
    sizes: List[int] = []
    for v in verts:
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        cnt = 0
        while stack:
            x = stack.pop()
            cnt += 1
            for y in adj[x]:
                if (S >> y) & 1 and y not in seen:
                    seen.add(y)
                    stack.append(y)
        sizes.append(cnt)
    sizes.sort(reverse=True)
    return sizes


def induced_components_from_masks(adjm: Sequence[int], S: int) -> List[int]:
    """Same, from precomputed adjacency bitmasks."""
    verts = [v for v in range(len(adjm)) if (S >> v) & 1]
    seen = set()
    sizes: List[int] = []
    for v in verts:
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        cnt = 0
        while stack:
            x = stack.pop()
            cnt += 1
            nb = adjm[x] & S
            while nb:
                low = nb & -nb
                y = low.bit_length() - 1
                nb ^= low
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        sizes.append(cnt)
    sizes.sort(reverse=True)
    return sizes


# ---------------------------------------------------------------------------
# self-test
# ---------------------------------------------------------------------------


def selftest(q: int = 7, form: Sequence[Tuple[int, int, int]] = FORMS["01+23"]) -> dict:
    """Rebuild the geometry and check the textbook counts from scratch."""
    G = Geometry(q, form)
    n = len(G.points)
    gauss = 1
    # Gaussian binomial [4 choose 2]_q
    num = (q ** 4 - 1) * (q ** 4 - q)
    den = (q ** 2 - 1) * (q ** 2 - q)
    assert num % den == 0
    gauss = num // den
    line_sizes = sorted({len(L) for L in G.lines})
    point_degrees = sorted({len(G.adj[p]) for p in range(n)})
    return {
        "q": q,
        "form": list(map(list, form)),
        "n_points": n,
        "n_lines": len(G.lines),
        "n_2spaces_in_PG(3,q)": gauss,
        "n_isotropic_lines": len(G.lines),
        "line_sizes": line_sizes,
        "point_collinearity_degrees": point_degrees,
        "all_lines_pairwise_distinct": len({tuple(L) for L in G.lines}) == len(G.lines),
        "expected_n_points": (q * q + 1) * (q + 1),
        "expected_n_lines": (q * q + 1) * (q + 1),
        "expected_n_2spaces": gauss,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(selftest(7), indent=2))
    print(json.dumps(selftest(5), indent=2))
    print(json.dumps(selftest(3), indent=2))
    print("candidate labelings at q=7:", len(point_orders(7)))
