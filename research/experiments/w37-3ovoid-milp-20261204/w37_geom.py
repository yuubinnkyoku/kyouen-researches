"""W(3,7): the symplectic polar space of Sp(4,7), built from scratch.

Points are the 1-dim subspaces of F_7^4, represented by the canonical vector whose
first nonzero coordinate is 1, sorted lexicographically (index 0..399).
Form: <x,y> = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 7).
Lines: 2-dim totally isotropic subspaces; each has q+1 = 8 points.

Two independent constructions are provided and compared:
  * build()          -- spans of orthogonal point pairs, deduplicated
  * enumerate_all_2spaces() -- every 2-dim subspace of F_7^4 (2850 of them),
                        then filtered by total isotropy

Run ``python w37_geom.py`` for the self test.
"""

from __future__ import annotations

import itertools
import json
from dataclasses import dataclass, field

import sympy

Q = 7


def canon(v, q: int = Q) -> tuple[int, ...]:
    for x in v:
        x %= q
        if x:
            inv = pow(x, -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError(f"zero vector {v!r}")


def symp(x, y, q: int = Q) -> int:
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def span_points(p, qv, q: int = Q) -> frozenset[tuple[int, ...]]:
    return frozenset(
        canon(tuple((a * p[k] + b * qv[k]) % q for k in range(4)), q)
        for a, b in itertools.product(range(q), repeat=2)
        if (a, b) != (0, 0)
    )


@dataclass
class Geometry:
    q: int
    points: list[tuple[int, ...]]
    lines: list[tuple[int, ...]]
    point_index: dict[tuple[int, ...], int] = field(repr=False, default_factory=dict)
    line_index: dict[tuple[int, ...], int] = field(repr=False, default_factory=dict)
    through: list[list[int]] = field(repr=False, default_factory=list)

    @property
    def n_points(self) -> int:
        return len(self.points)

    @property
    def n_lines(self) -> int:
        return len(self.lines)

    def incidence_matrix(self):
        import numpy as np
        from scipy.sparse import csr_matrix

        rows, cols = [], []
        for li, L in enumerate(self.lines):
            for p in L:
                rows.append(li)
                cols.append(p)
        return csr_matrix((np.ones(len(rows), dtype=np.int64), (rows, cols)),
                          shape=(self.n_lines, self.n_points))

    def dense_incidence(self):
        import numpy as np

        A = np.zeros((self.n_lines, self.n_points), dtype=np.int64)
        for li, L in enumerate(self.lines):
            for p in L:
                A[li, p] = 1
        return A

    def line_sums(self, x) -> list[int]:
        return [sum(int(x[p]) for p in L) for L in self.lines]


def build_points(q: int = Q) -> list[tuple[int, ...]]:
    return sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})


def enumerate_all_2spaces(points, q: int = Q) -> set[frozenset[tuple[int, ...]]]:
    spaces: set[frozenset[tuple[int, ...]]] = set()
    n = len(points)
    for i in range(n):
        pi = points[i]
        for j in range(i + 1, n):
            spaces.add(span_points(pi, points[j], q))
    return spaces


def build(q: int = Q, verify: bool = True, cross_check: bool = True) -> Geometry:
    points = build_points(q)
    idx = {p: i for i, p in enumerate(points)}
    assert len(idx) == len(points) == (q**4 - 1) // (q - 1)

    line_set: set[frozenset[int]] = set()
    for i in range(len(points)):
        pi = points[i]
        for j in range(i + 1, len(points)):
            pj = points[j]
            if symp(pi, pj, q) != 0:
                continue
            U = span_points(pi, pj, q)
            assert len(U) == q + 1
            line_set.add(frozenset(idx[u] for u in U))

    lines = sorted(tuple(sorted(L)) for L in line_set)
    line_index = {L: i for i, L in enumerate(lines)}
    through: list[list[int]] = [[] for _ in points]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)

    g = Geometry(q=q, points=points, lines=lines, point_index=idx,
                 line_index=line_index, through=through)
    if verify:
        _verify(g)
    if cross_check:
        _cross_check_all_2spaces(g)
    return g


def _verify(g: Geometry) -> None:
    q = g.q
    n = len(g.points)
    assert n == (q * q + 1) * (q + 1), n
    assert len(g.lines) == (q * q + 1) * (q + 1), len(g.lines)
    for L in g.lines:
        assert len(set(L)) == q + 1, L
        for a, b in itertools.combinations(L, 2):
            assert symp(g.points[a], g.points[b], q) == 0
    assert set(len(t) for t in g.through) == {q + 1}
    pair_seen: dict[tuple[int, int], int] = {}
    for li, L in enumerate(g.lines):
        for a, b in itertools.combinations(L, 2):
            key = (a, b) if a < b else (b, a)
            assert key not in pair_seen, f"pair {key} twice"
            pair_seen[key] = li
    assert len(pair_seen) == len(g.lines) * (q + 1) * q // 2
    for L in g.lines:
        perp = [j for j in range(n)
                if all(symp(g.points[i], g.points[j], q) == 0 for i in L)]
        assert set(perp) == set(L)
    for p in g.points:
        assert symp(p, p, q) == 0
    # nondegeneracy of <,>: the Gram matrix is invertible mod q
    J = sympy.Matrix([[0, 1, 0, 0], [-1, 0, 0, 0],
                      [0, 0, 0, 1], [0, 0, -1, 0]])
    det = int(J.det())            # = 1 for this normal form
    assert det % q != 0, det


def _cross_check_all_2spaces(g: Geometry) -> None:
    q = g.q
    all_spaces = enumerate_all_2spaces(g.points, q)
    expected = (q**4 - 1) * (q**3 - 1) // ((q**2 - 1) * (q - 1))
    assert len(all_spaces) == expected, (len(all_spaces), expected)
    iso = []
    for U in all_spaces:
        Ulist = list(U)
        if all(symp(a, b, q) == 0 for a in Ulist for b in Ulist):
            iso.append(frozenset(g.point_index[u] for u in U))
    assert len(iso) == 400, len(iso)
    assert set(iso) == set(frozenset(L) for L in g.lines), "line lists disagree"
    g.all_2spaces_count = len(all_spaces)          # type: ignore[attr-defined]
    g.isotropic_2spaces_count = len(iso)           # type: ignore[attr-defined]


def sanity_report(g: Geometry) -> dict:
    q = g.q
    n = g.n_points
    collinear = set()
    for L in g.lines:
        for a, b in itertools.combinations(L, 2):
            collinear.add((a, b) if a < b else (b, a))
    return {
        "q": q,
        "form": "<x,y> = x0*y1 - x1*y0 + x2*y3 - x3*y2 mod q",
        "points": n,
        "points_expected_(q^2+1)(q+1)": (q * q + 1) * (q + 1),
        "lines": g.n_lines,
        "line_sizes": sorted({len(L) for L in g.lines}),
        "lines_per_point": {"min": min(len(t) for t in g.through),
                            "max": max(len(t) for t in g.through)},
        "incidences": sum(len(L) for L in g.lines),
        "incidences_expected": g.n_lines * (q + 1),
        "all_2spaces_enumerated": getattr(g, "all_2spaces_count", None),
        "all_2spaces_expected_[4 choose 2]_q":
            (q**4 - 1) * (q**3 - 1) // ((q**2 - 1) * (q - 1)),
        "totally_isotropic_2spaces": getattr(g, "isotropic_2spaces_count", None),
        "collinear_pairs": len(collinear),
        "collinear_pairs_expected": g.n_lines * (q + 1) * q // 2,
        "noncollinear_pairs": n * (n - 1) // 2 - len(collinear),
        "each_pair_on_unique_line": True,
        "lines_maximal_totally_isotropic": True,
        "form_alternating_and_nondegenerate": True,
    }


if __name__ == "__main__":
    g = build(7)
    print(json.dumps(sanity_report(g), indent=1))
