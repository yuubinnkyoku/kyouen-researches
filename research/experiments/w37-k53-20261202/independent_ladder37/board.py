"""W(3,q) board utilities: build from coordinates, load from the shared board file.

Board convention (see tau-q7-and-w35-census-20261202/w37_board.txt):
    line 1:      "<npoints> <nlines>"
    next nlines: the point indices of each line (q+1 per line)
Points are canonical representatives of 1-dimensional subspaces of F_q^4,
the symplectic form is B(x,y) = x1*y2 - x2*y1 + x3*y4 - x4*y3, and lines are
the totally isotropic 2-spaces.
"""
from __future__ import annotations

import itertools
from pathlib import Path

B37_BOARD = (
    Path(__file__).resolve().parents[2]
    / "tau-q7-and-w35-census-20261202"
    / "w37_board.txt"
)


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector has no canonical representative")


def build_board(q):
    """Return (points, lines) for W(3,q), points sorted lexicographically."""
    points = sorted(
        {canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)}
    )
    index = {p: i for i, p in enumerate(points)}

    def bform(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    lines = set()
    n = len(points)
    for i in range(n):
        pi = points[i]
        for j in range(i + 1, n):
            if bform(pi, points[j]) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * points[j][k]) % q for k in range(4))
                    span.add(index[canon(w, q)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    return points, sorted(lines)


def load_board(path=B37_BOARD):
    """Load a board file, return (npoints, lines, point_lines)."""
    text = Path(path).read_text().split()
    n, m = int(text[0]), int(text[1])
    vals = list(map(int, text[2:]))
    assert len(vals) == n_lines_width(m, vals), "malformed board file"
    k = len(vals) // m
    lines = [vals[i * k:(i + 1) * k] for i in range(m)]
    return n, lines, point_lines(n, lines)


def n_lines_width(m, vals):
    return m * (len(vals) // m)


def point_lines(npoints, lines):
    pl = [[] for _ in range(npoints)]
    for li, L in enumerate(lines):
        for p in L:
            pl[p].append(li)
    return pl


def save_board(path, n, lines):
    with open(path, "w") as f:
        f.write(f"{n} {len(lines)}\n")
        for L in lines:
            f.write(" ".join(map(str, L)) + "\n")


def counts(npoints, lines, S):
    """Line-intersection histogram for point set S."""
    members = set(S)
    hist = {}
    for L in lines:
        c = sum(1 for p in L if p in members)
        hist[c] = hist.get(c, 0) + 1
    return hist


def sanity(npoints, lines):
    """Structural checks of a GQ(q,q) board."""
    pl = point_lines(npoints, lines)
    widths = sorted({len(L) for L in lines})
    degrees = sorted({len(x) for x in pl})
    return {
        "npoints": npoints,
        "nlines": len(lines),
        "line_widths": widths,
        "point_degrees": degrees,
        "distinct_lines": len({tuple(sorted(L)) for L in lines}),
    }
