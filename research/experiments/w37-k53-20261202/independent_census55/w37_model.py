"""W(3,7) model + double-pencil structure verification (independent census of 55-sets).

Board: research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt
       (first line "400 400", then 400 lines of 8 point ids = one board line each).
The board was produced by build_w37.py in that directory from
    points = sorted canonical reps of 1-dim subspaces of F_7^4,
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 mod 7,  lines = spans of collinear pairs,
    lines sorted lexicographically.
We rebuild exactly the same object here with a verbatim copy of that logic and
require literal equality with the file (so board ids == rebuild ids).

Everything else is derived combinatorially from the board (collinearity graph /
line masks); coordinates are used only for the independent plane-line check.
"""
import itertools
import json
from pathlib import Path

Q = 7
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
BOARD = REPO / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"


def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def canon3(f):
    for z in f:
        if z % Q:
            inv = pow(int(z), -1, Q)
            return tuple((inv * y) % Q for y in f)
    raise ValueError("zero vector")


def rebuild():
    """Verbatim re-derivation of build_w37.py (coordinates + line list)."""
    pts = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        pi = pts[i]
        for j in range(i + 1, len(pts)):
            pj = pts[j]
            if bform(pi, pj) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * pj[k]) % Q for k in range(4))
                    span.add(idx[canon(w)])
            if len(span) == Q + 1:
                lines.add(tuple(sorted(span)))
    return pts, sorted(lines)


def read_board():
    rows = [ln.split() for ln in BOARD.read_text().splitlines() if ln.strip()]
    assert rows[0] == [str(len(rows) - 1)] * 2, rows[0]
    return [tuple(int(x) for x in r) for r in rows[1:]]


class Model:
    def __init__(self):
        self.lines_from_file = read_board()
        self.points_coords, self.lines_from_coords = rebuild()
        self.board_matches_rebuild = self.lines_from_file == self.lines_from_coords
        self.v = len(self.points_coords)
        self.lines = self.lines_from_file
        self.b = len(self.lines)
        assert self.v == 400 and self.b == 400
        self.line_masks = [sum(1 << p for p in L) for L in self.lines]
        self.lines_of = [set() for _ in range(self.v)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.lines_of[p].add(li)
        self.adj = [set() for _ in range(self.v)]
        for L in self.lines:
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    self.adj[L[i]].add(L[j])
                    self.adj[L[j]].add(L[i])
        self.perp = [frozenset(self.adj[p]) | {p} for p in range(self.v)]
        self.bm = []
        for p in range(self.v):
            m = 1 << p
            for q in self.adj[p]:
                m |= 1 << q
            self.bm.append(m)

    # --- geometric (coordinate) helpers, used for independent checks -----------
    def plane_lines(self, x):
        """57 projective lines of the plane perp(x) (= PG(2,7) inside F_7^4).

        Points of perp(x) are identified with their board id via the rebuild order.
        The 3-dim space V = span(perp(x)) is row-reduced; each plane line is the
        zero set in V of one of the 57 projective linear functionals (i.e. the
        lines of PG(2,7) are the 2-dim subspaces of V, dual to the 1-dim ones).
        """
        vx = self.points_coords[x]
        ids = [p for p in range(self.v) if bform(vx, self.points_coords[p]) == 0]
        assert len(ids) == Q * Q + Q + 1 == 57
        rows_u = [list(self.points_coords[p]) for p in ids]
        # Gaussian elimination to RREF over F_7
        rref, piv = [], []
        avail = list(range(len(rows_u)))
        for col in range(4):
            nice = None
            for r in avail:
                if rows_u[r][col] % Q:
                    nice = r
                    break
            if nice is None:
                continue
            inv = pow(rows_u[nice][col] % Q, -1, Q)
            rows_u[nice] = [(inv * z) % Q for z in rows_u[nice]]
            for r in range(len(rows_u)):
                if r != nice and rows_u[r][col] % Q:
                    f = rows_u[r][col] % Q
                    rows_u[r] = [(rows_u[r][k] - f * rows_u[nice][k]) % Q for k in range(4)]
            piv.append(col)
            rref.append(rows_u[nice])
            avail.remove(nice)
        assert len(rref) == 3, piv
        j1, j2, j3 = piv
        # coordinates of each plane point in the RREF basis
        coords = {}
        for p in ids:
            w = self.points_coords[p]
            c = (w[j1] % Q, w[j2] % Q, w[j3] % Q)
            rec = tuple(sum(c[t] * rref[t][k] for t in range(3)) % Q for k in range(4))
            assert rec == tuple(w), (p, rec, w)
            coords[p] = c
        # 57 projective functionals on F_7^3
        funs = sorted({canon3(f) for f in itertools.product(range(Q), repeat=3) if any(f)})
        assert len(funs) == 57
        out = []
        for f in funs:
            line = frozenset(p for p in ids
                             if (f[0] * coords[p][0] + f[1] * coords[p][1] + f[2] * coords[p][2]) % Q == 0)
            assert len(line) == Q + 1
            out.append(line)
        out.sort(key=sorted)
        return out

    # --- combinatorial helpers -------------------------------------------------
    def polar_line_of_two_noncollinear(self, y, u):
        """span(y,u) as a point set, computed WITHOUT coordinates.

        For y ~!= u the polar perp(y) ^ perp(u) is span(y,u)^perp, an 8-point cap
        (a non-isotropic 2-space); taking any two of its points w1,w2 gives
        perp(w1) ^ perp(w2) = span(w1,w2)^perp = (span(y,u)^perp)^perp = span(y,u).
        """
        rad = self.perp[y] & self.perp[u]
        assert len(rad) == Q + 1
        w1, w2 = sorted(rad)[:2]
        assert w1 not in self.adj[w2]          # the polar 2-space is a cap
        s = self.perp[w1] & self.perp[w2]
        assert len(s) == Q + 1
        return frozenset(s)


def components_of(U, W, adj):
    """Connected components of the bipartite collinearity graph on U x W."""
    seen = set()
    comps = []
    for u in U:
        if u in seen:
            continue
        side_u, side_w = set(), set()
        stack = [(u, 0)]
        seen.add(u)
        while stack:
            z, s = stack.pop()
            if s == 0:
                side_u.add(z)
                nb = adj[z] & W
            else:
                side_w.add(z)
                nb = adj[z] & U
            for y2 in nb:
                if y2 not in seen:
                    seen.add(y2)
                    stack.append((y2, 1 - s))
        comps.append((frozenset(side_u), frozenset(side_w)))
    return comps


def set_for_T(x, y, model, comps, T):
    """S(T) = (L\\{x,y}) u U_{t in T} u W_{t not in T}."""
    L = frozenset(model.lines[model.line_of_pair(x, y)])
    S = set(L) - {x, y}
    for t, (Ut, Wt) in enumerate(comps):
        S |= Ut if t in T else Wt
    return frozenset(S)


def attach_line_of_pair(model):
    lut = {}
    for li, L in enumerate(model.lines):
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                lut[(L[i], L[j])] = li
    model.line_of_pair = lambda x, y: lut[(min(x, y), max(x, y))] if (min(x, y), max(x, y)) in lut else lut[(max(x, y), min(x, y))]
    return model


def collinear_pairs(model):
    return [(p, q) for p in range(model.v) for q in model.adj[p] if p < q]


if __name__ == "__main__":
    m = attach_line_of_pair(Model())
    pairs = collinear_pairs(m)
    print("board matches rebuild:", m.board_matches_rebuild)
    print("v,b,pairs:", m.v, m.b, len(pairs))
    print("degrees:", sorted({len(a) for a in m.adj}))
    print("perp sizes:", sorted({len(x) for x in m.perp}))
    x, y = pairs[0]
    comps = components_of(m.perp[x] - set(m.lines[m.line_of_pair(x, y)]),
                          m.perp[y] - set(m.lines[m.line_of_pair(x, y)]), m.adj)
    print("sample pair", (x, y), "comps:", sorted((len(a), len(b)) for a, b in comps))
    pl = m.plane_lines(x)
    print("plane lines of perp(%d):" % x, len(pl), sorted({len(s) for s in pl}))
