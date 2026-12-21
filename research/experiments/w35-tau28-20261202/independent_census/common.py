"""Shared machinery for the W(3,5) blocking-set census via spread reduction.

Board: 156 points, 156 lines, 6 points per line, 6 lines per point.
A set C is BLOCKING iff it meets every line.  A SPREAD is 26 pairwise
disjoint lines covering all 156 points (a partition of the points into
lines).  Points are labelled 0..155 throughout (the board file is
0-indexed, verified independently below).
"""
import os
import sys
import itertools
from collections import defaultdict

sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))

BOARD = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "w35-close-k1-tau-20261201", "independent_tau", "board.txt",
)

HERE = os.path.dirname(os.path.abspath(__file__))


def load_board(path=BOARD):
    tok = open(path, encoding="utf-8").read().split()
    v, b = int(tok[0]), int(tok[1])
    rest = list(map(int, tok[2:]))
    assert len(rest) == b * 6, (len(rest), b)
    lines = [tuple(rest[6 * i:6 * i + 6]) for i in range(b)]
    return v, lines


def check_structure(v, lines):
    """Verify the incidence structure actually is what the task states."""
    assert len(lines) == v == 156
    assert len(set(lines)) == len(lines), "duplicate lines"
    assert all(len(set(L)) == 6 for L in lines), "repeated point inside a line"
    assert all(0 <= p < v for L in lines for p in L)
    # every pair of points on at most one line  <=>  any two lines meet in <=1 point
    pair_owner = {}
    for i, L in enumerate(lines):
        for a, b in itertools.combinations(sorted(L), 2):
            assert (a, b) not in pair_owner, ("pair on 2 lines", a, b)
            pair_owner[a, b] = i
    deg_pt = defaultdict(int)
    for L in lines:
        for p in L:
            deg_pt[p] += 1
    assert set(deg_pt.values()) == {6}, sorted(set(deg_pt.values()))
    return {
        "points": v,
        "lines": len(lines),
        "points_per_line": 6,
        "lines_per_point": 6,
        "collinear_pairs": len(pair_owner),
        "total_pairs": v * (v - 1) // 2,
        "linear_space": "any two lines meet in at most one point",
    }


def incidence(v, lines):
    pt_lines = [[] for _ in range(v)]
    for i, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(i)
    return pt_lines


def covers_all(points, lines):
    """Is the point set blocking?"""
    s = set(points)
    return all(s.intersection(L) for L in lines)


def find_spread(v, lines, seed=12345):
    """Backtracking exact cover: 26 pairwise disjoint lines covering all points."""
    nlines = len(lines)
    pt_lines = incidence(v, lines)
    order = sorted(range(nlines), key=lambda i: lines[i])
    # simple exact cover with MRV on uncovered points
    covered = [False] * v
    chosen = []

    def rec():
        if len(chosen) == 26:
            return all(covered)
        # pick uncovered point with fewest feasible lines
        best, best_opts = None, None
        for p in range(v):
            if covered[p]:
                continue
            opts = [i for i in pt_lines[p]
                    if not any(covered[q] for q in lines[i])]
            if best_opts is None or len(opts) < len(best_opts):
                best, best_opts = p, opts
                if len(opts) <= 1:
                    break
        if not best_opts:
            return False
        for i in best_opts:
            for q in lines[i]:
                covered[q] = True
            chosen.append(i)
            if rec():
                return True
            chosen.pop()
            for q in lines[i]:
                covered[q] = False
        return False

    assert rec(), "no spread found (should never happen)"
    return [lines[i] for i in chosen]


class Spread:
    """Fix a spread S = {L_1..L_26}; class(p) is the index of p's class."""

    def __init__(self, v, lines, spread_lines):
        self.v, self.lines = v, lines
        self.spread = [tuple(sorted(L)) for L in spread_lines]
        assert len(self.spread) == 26
        assert sum(len(L) for L in self.spread) == v
        allp = sorted(p for L in self.spread for p in L)
        assert allp == list(range(v)), "spread is not a partition of the points"
        self.class_of = {}
        for ci, L in enumerate(self.spread):
            for p in L:
                self.class_of[p] = ci
        self.spread_ids = set()
        for L in self.spread:
            self.spread_ids.add(frozenset(L))
        self.nonspread = [L for L in lines if frozenset(L) not in self.spread_ids]
        # a non-spread line meets 6 distinct classes, one point each
        for L in self.nonspread:
            assert len({self.class_of[p] for p in L}) == 6


def enumerate_transversal_solutions(sp, extra_points, limit_models=10000):
    """Given the extra set E, return ALL transversals T (one point per class,
    disjoint from E) hitting every non-spread line that E misses.

    C = T u E is then a blocking set with |C| = 26 + |E|.
    """
    from pysat.solvers import Cadical153
    v = sp.v
    clauses = []
    for L in sp.spread:                      # exactly one point per class
        clauses.append([p + 1 for p in L])
        for a, b in itertools.combinations(L, 2):
            clauses.append([-(a + 1), -(b + 1)])
    for p in extra_points:                   # transversal disjoint from E
        clauses.append([-(p + 1)])
    E = set(extra_points)
    for L in sp.nonspread:                   # uncovered lines must be hit
        if E.intersection(L):
            continue
        clauses.append([p + 1 for p in L])
    sols = []
    with Cadical153(bootstrap_with=clauses) as s:
        while len(sols) < limit_models:
            if not s.solve():
                break
            model = s.get_model()
            T = tuple(sorted(p for p in range(v) if model[p] > 0))
            sols.append(T)
            s.add_clause([-(p + 1) for p in T])
    return sols


def blocking_profile(C, lines):
    """Line histogram of a blocking set."""
    hist = defaultdict(int)
    for L in lines:
        k = len(set(C).intersection(L))
        hist[k] += 1
    return dict(sorted(hist.items()))


def collinear_pairs(C, lines):
    """Number of unordered pairs of points of C that lie on a common line
    (not every pair is collinear: this is a partial linear space)."""
    C = set(C)
    n = 0
    for L in lines:
        k = len(C.intersection(L))
        n += k * (k - 1) // 2
    return n
