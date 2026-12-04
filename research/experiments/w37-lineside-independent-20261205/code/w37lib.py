"""Independent from-scratch construction of the generalised quadrangle W(3,q)
and of its point-line incidence structure.

No module from any other experiment directory is imported.  Only numpy is used
here (scipy appears only in the MILP driver).

Definitions implemented here
----------------------------
V = F_q^4, alternating form
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod q)
Points of W(3,q) = 1-dimensional subspaces of V (all are isotropic because B is
alternating: B(v,v) = 0 for every v).
Lines of W(3,q) = 2-dimensional subspaces <u,v> with B(u,v) = 0 (totally
isotropic; B(u,u) = B(v,v) = 0 holds automatically).
A = incidence matrix, rows = lines, columns = points.
"""

from __future__ import annotations

import itertools
from typing import Iterable, Sequence

import numpy as np


# --------------------------------------------------------------------------- #
# prime field arithmetic
# --------------------------------------------------------------------------- #
class GF:
    """Prime field F_p (only primes are needed here: q = 3, 5, 7)."""

    def __init__(self, p: int):
        if p < 2:
            raise ValueError("p must be >= 2")
        self.p = p

    def inv(self, a: int) -> int:
        a %= self.p
        if a == 0:
            raise ZeroDivisionError("0 has no inverse")
        return pow(a, self.p - 2, self.p)  # Fermat, p prime

    def rref(self, rows: Sequence[Sequence[int]], ncols: int):
        """Reduced row echelon form over F_p.

        Returns (M, pivots).  The RREF of a matrix is unique, so (M, pivots) is
        a canonical form for the *row space*: two matrices have the same row
        space iff their (M, pivots) agree.
        """
        p = self.p
        M = [[int(x) % p for x in r] for r in rows]
        nr = len(M)
        pivots: list[int] = []
        r = 0
        for c in range(ncols):
            piv = None
            for i in range(r, nr):
                if M[i][c] % p:
                    piv = i
                    break
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            f = self.inv(M[r][c])
            M[r] = [(x * f) % p for x in M[r]]
            for i in range(nr):
                if i != r and M[i][c] % p:
                    g = M[i][c] % p
                    M[i] = [(a - g * b) % p for a, b in zip(M[i], M[r])]
            pivots.append(c)
            r += 1
            if r == nr:
                break
        return M, pivots


# --------------------------------------------------------------------------- #
# the geometry
# --------------------------------------------------------------------------- #
class W3:
    """W(3,q): points, lines, incidence matrix, plus structural identities."""

    def __init__(self, q: int):
        self.q = q
        self.F = GF(q)
        self.points: list[tuple[int, ...]] = self._enumerate_points()
        self.point_index = {p: i for i, p in enumerate(self.points)}
        self._line_keys: list[tuple] = []
        self._line_bases: list[list[tuple[int, ...]]] = []
        self._enumerate_lines()
        self.line_points: list[list[int]] = self._compute_line_points()
        self.point_lines: list[list[int]] = self._transpose_incidence()
        self.A = self._incidence_matrix()

    # -- field / form helpers ----------------------------------------------
    def B(self, x, y) -> int:
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % self.q

    def normalize(self, v: Iterable[int], n: int = 4) -> tuple[int, ...]:
        """Canonical representative of the projective point <v> in PG(n-1,q)."""
        p = self.q
        w = [int(a) % p for a in v]
        if not any(w):
            raise ValueError("zero vector is not a projective point")
        first = next(i for i, a in enumerate(w) if a)
        f = self.F.inv(w[first])
        return tuple((a * f) % p for a in w)

    def is_proportional(self, u, v) -> bool:
        return self.normalize(u) == self.normalize(v)

    # -- points -------------------------------------------------------------
    def _enumerate_points(self) -> list[tuple[int, ...]]:
        """All 1-dim subspaces of F_q^4, each exactly once (pivot coord = 1)."""
        q = self.q
        pts: list[tuple[int, ...]] = []
        for pivot in range(4):
            free = [i for i in range(4) if i > pivot]
            for vals in itertools.product(range(q), repeat=len(free)):
                v = [0, 0, 0, 0]
                v[pivot] = 1
                for i, a in zip(free, vals):
                    v[i] = a
                pts.append(tuple(v))
        return pts

    # -- lines --------------------------------------------------------------
    def _enumerate_lines(self) -> None:
        """All 2-dim totally isotropic subspaces, canonicalised by RREF."""
        seen: set[tuple] = set()
        for i, j in itertools.combinations(range(len(self.points)), 2):
            u, v = self.points[i], self.points[j]
            if self.B(u, v) != 0:
                continue                      # <u,v> is not totally isotropic
            key = self.span_key([u, v])
            if len(key[0]) != 2:              # degenerate span; cannot happen
                continue
            if key in seen:
                continue
            seen.add(key)
            self._line_keys.append(key)
            self._line_bases.append([tuple(r) for r in key[1]])

    def span_key(self, rows) -> tuple:
        """Canonical key of a row space: (pivots, RREF rows).

        NOTE: the pivot set alone does NOT identify a subspace (e.g. <e0,e1> and
        <e0, (0,1,2,3)> both have pivots (0,1)); the full RREF is needed.
        """
        M, piv = self.F.rref(rows, 4)
        nz = tuple(tuple(r) for r in M if any(r))   # drop zero rows
        return (tuple(piv), nz)

    def _compute_line_points(self) -> list[list[int]]:
        """For every line, the sorted indices of its q+1 points."""
        out: list[list[int]] = []
        cache: dict[tuple, list[int]] = {}
        for key, basis in zip(self._line_keys, self._line_bases):
            if key in cache:
                out.append(list(cache[key]))
                continue
            idxs = [pi for pi, p in enumerate(self.points)
                    if self.span_key(list(basis) + [p]) == key]
            cache[key] = idxs
            out.append(list(idxs))
        return out

    def _transpose_incidence(self) -> list[list[int]]:
        pl: list[list[int]] = [[] for _ in self.points]
        for li, pts in enumerate(self.line_points):
            for pi in pts:
                pl[pi].append(li)
        return pl

    def _incidence_matrix(self) -> np.ndarray:
        A = np.zeros((len(self.line_points), len(self.points)), dtype=np.int64)
        for li, pts in enumerate(self.line_points):
            A[li, pts] = 1
        return A

    # -- independent re-derivation of the pencil through a point ------------
    def pencil_keys(self, p: tuple[int, ...]) -> set[tuple]:
        """The q+1 lines through p, built from a basis of {w : B(p,w) = 0}.

        p^perp is 3-dimensional with radical <p>, so p^perp/<p> is a
        non-degenerate 2-space; its 1-dim subspaces (q+1 of them) lift to
        exactly the q+1 lines through p.  Degenerate spans (size != q+1) are
        discarded.  Returns canonical line keys so the result can be compared
        with the globally enumerated line list.
        """
        q = self.q
        basis = [v for v in itertools.product(range(q), repeat=4)
                 if any(v) and self.B(p, v) == 0]
        # greedily extract 3 independent vectors of p^perp
        indep: list[tuple[int, ...]] = []
        for v in basis:
            if len(self.F.rref(indep + [v], 4)[1]) > len(indep):
                indep.append(v)
            if len(indep) == 3:
                break
        assert len(indep) == 3, "p^perp should be 3-dimensional"

        def independent_mod_p(x, y):
            return len(self.F.rref([p, x, y], 4)[1]) == 3

        pair = next((c for c in itertools.combinations(indep, 2)
                     if independent_mod_p(*c)), None)
        assert pair is not None
        x, y = pair
        out: set[tuple] = set()
        spans = [tuple(y)] + [tuple((x[i] + t * y[i]) % q for i in range(4))
                              for t in range(q)]
        for s in spans:
            if not any(s) or self.is_proportional(s, p):
                continue                       # discard degenerate span
            key = self.span_key([p, s])
            if len(key[0]) != 2:
                continue                       # not a line (size != q+1)
            out.add(key)
        return out

    def line_key_of(self, li: int) -> tuple:
        return self._line_keys[li]

    # -- convenience --------------------------------------------------------
    @property
    def n_points(self) -> int:
        return len(self.points)

    @property
    def n_lines(self) -> int:
        return len(self.line_points)

    def sanity(self, check_pairs: bool = True) -> dict:
        """All structural assertions; raises AssertionError on any failure."""
        q = self.q
        n = self.n_points
        exp = (q + 1) * (q * q + 1)
        assert n == exp, (n, exp)
        assert self.n_lines == exp, (self.n_lines, exp)
        assert self.A.shape == (exp, exp), self.A.shape

        sizes = [len(s) for s in self.line_points]
        assert set(sizes) == {q + 1}, sorted(set(sizes))
        degs = [len(s) for s in self.point_lines]
        assert set(degs) == {q + 1}, sorted(set(degs))

        ones = np.ones(n, dtype=np.int64)
        assert np.all(self.A @ ones == q + 1)
        assert np.all(self.A.T @ ones == q + 1)
        assert int(self.A.sum()) == n * (q + 1)

        # distinct lines meet in at most one point
        for a, b in itertools.combinations(range(self.n_lines), 2):
            if len(set(self.line_points[a]) & set(self.line_points[b])) > 1:
                raise AssertionError(f"lines {a},{b} share >1 point")

        # two points are collinear iff B = 0; count = n*q(q+1)/2
        nB0 = sum(1 for i, j in itertools.combinations(range(n), 2)
                  if self.B(self.points[i], self.points[j]) == 0)
        assert nB0 == n * (q + 1) * q // 2, (nB0, n * (q + 1) * q // 2)

        # pencil construction reproduces exactly the q+1 lines through p
        npen = min(12, n)
        for p in self.points[:npen]:
            keys = self.pencil_keys(p)
            actual = {self.line_key_of(li)
                      for li in self.point_lines[self.point_index[p]]}
            assert keys == actual, (p, len(keys), len(actual))

        # every line is generated by >= 1 pair and the incidence really is
        # "p lies on L" for the geometric objects (already used in
        # _compute_line_points via row spaces).
        inc_per_line = int((self.A @ self.A.T).diagonal().sum())
        assert inc_per_line == self.n_lines * (q + 1), inc_per_line

        return {
            "q": q,
            "n_points": n,
            "n_lines": self.n_lines,
            "expected_points_equals_lines": exp,
            "points_per_line": sorted(set(sizes)),
            "lines_per_point": sorted(set(degs)),
            "total_incidences": int(self.A.sum()),
            "collinear_point_pairs_2B0": nB0,
            "pencils_reconstructed": npen,
            "lines_meet_in_at_most_one_point": True,
        }


# --------------------------------------------------------------------------- #
# verification helpers  (always recompute from the matrix, never trust solver)
# --------------------------------------------------------------------------- #
def verify_point_side(A: np.ndarray, x, m: int, q: int) -> dict:
    """Full independent verification of a claimed m-ovoid (point side)."""
    xa = np.asarray(x)
    n = A.shape[1]
    info: dict = {"m": m, "shape_ok": xa.shape == (n,)}
    if not info["shape_ok"]:
        info["valid"] = False
        return info
    xi = np.rint(xa).astype(np.int64)
    info["binary"] = bool(np.all((xi == 0) | (xi == 1)))
    info["max_abs_dev_from_integrality"] = float(np.max(np.abs(xa - xi)))
    Ax = A @ xi
    info["line_count_values"] = sorted(set(int(v) for v in Ax))
    info["all_lines_equal_m"] = bool(np.all(Ax == m))
    info["weight"] = int(xi.sum())
    info["expected_weight"] = m * (q * q + 1)
    info["weight_ok"] = info["weight"] == info["expected_weight"]
    info["valid"] = bool(info["binary"] and info["all_lines_equal_m"]
                         and info["weight_ok"])
    return info


def verify_line_side(A: np.ndarray, y, m: int, q: int) -> dict:
    """Full independent verification of a claimed m-cover (line side)."""
    ya = np.asarray(y)
    nl = A.shape[0]
    info: dict = {"m": m, "shape_ok": ya.shape == (nl,)}
    if not info["shape_ok"]:
        info["valid"] = False
        return info
    yi = np.rint(ya).astype(np.int64)
    info["binary"] = bool(np.all((yi == 0) | (yi == 1)))
    info["max_abs_dev_from_integrality"] = float(np.max(np.abs(ya - yi)))
    Aty = A.T @ yi
    info["point_count_values"] = sorted(set(int(v) for v in Aty))
    info["all_points_equal_m"] = bool(np.all(Aty == m))
    info["weight"] = int(yi.sum())
    info["expected_weight"] = m * (q * q + 1)
    info["weight_ok"] = info["weight"] == info["expected_weight"]
    info["valid"] = bool(info["binary"] and info["all_points_equal_m"]
                         and info["weight_ok"])
    return info


# --------------------------------------------------------------------------- #
# Klein correspondence: the line side of W(3,q) is the point side of Q(4,q)
# --------------------------------------------------------------------------- #
def klein_check(geom: W3) -> dict:
    """Map every line of W(3,q) to its Pluecker point and verify that the image
    is exactly the point set of a non-degenerate parabolic quadric Q(4,q) in
    PG(4,q), with collinearity matching line incidence.

    For <u,v>:  p_ij = u_i v_j - u_j v_i  (0<=i<j<=3).
    Klein quadric: p01 p23 - p02 p13 + p03 p12 = 0.
    Totally isotropic lines satisfy B(u,v) = p01 + p23 = 0, hence their images
    lie on the hyperplane p23 = -p01, i.e. on
        Q(y) = -y0^2 - y1 y4 + y2 y3 = 0 ,  y = (p01,p02,p03,p12,p13),
    a non-degenerate quadratic form of rank 5 (parabolic quadric Q(4,q)).
    Two points X,Y of Q are on a common line of Q iff beta(X,Y) = 0, where beta
    is the polar form; so we can test the Klein correspondence end to end.
    """
    q = geom.q
    idx = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    pluecker: list[tuple[int, ...]] = []
    for basis in geom._line_bases:
        u, v = basis[0], basis[1]
        pluecker.append(tuple((u[i] * v[j] - u[j] * v[i]) % q for i, j in idx))
    # projective image, dropping p23 (it is -p01 for isotropic lines)
    img = [geom.normalize(p, 6)[:5] for p in pluecker]
    d = len(set(img))

    def Qform(y):
        y0, y1, y2, y3, y4 = y
        return (-y0 * y0 - y1 * y4 + y2 * y3) % q

    def beta(x, y):
        x0, x1, x2, x3, x4 = x
        y0, y1, y2, y3, y4 = y
        return (-2 * x0 * y0 - x1 * y4 - x4 * y1 + x2 * y3 + x3 * y2) % q

    on_Q = sum(1 for y in img if Qform(y) == 0)
    iso = sum(1 for p in pluecker if (p[0] + p[5]) % q == 0)

    # meet matrix from the geometry, collinearity matrix from the quadric
    n = geom.n_lines
    meet = np.zeros((n, n), dtype=bool)
    for li, pts in enumerate(geom.line_points):
        for pi in pts:
            for lj in geom.point_lines[pi]:
                meet[li, lj] = True
    coll = np.zeros((n, n), dtype=bool)
    for i in range(n):
        yi = img[i]
        for j in range(n):
            if i != j and beta(yi, img[j]) == 0:
                coll[i, j] = True
    off = ~np.eye(n, dtype=bool)
    agree = bool(np.all(meet[off] == coll[off]))
    return {
        "q": q,
        "n_lines": n,
        "n_distinct_pluecker_points_in_PG4": d,
        "expected_points_of_Q4q": (q + 1) * (q * q + 1),
        "all_satisfy_p01_plus_p23_zero": iso == n,
        "all_lie_on_Q4q": on_Q == n,
        "meet_iff_collinear": agree,
    }
