"""Shared machinery: W(3,q) boards, collinear double plane D, exact min blocking set inside D u Z.

Conventions
-----------
board.txt : first line "npoints nlines"; each following line is one LINE, listing its
            q+1 point ids.  (same convention as tau-q7-and-w35-census-20261202/w37_board.txt)
perp(x)   : {x} u {points collinear with x};   |perp(x)| = q^2+q+1
D         : perp(x) u perp(y) for a collinear pair x,y;  |D| = 2q^2+q+1
"""
import itertools
import random

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix


# ---------------------------------------------------------------- boards
def load_board(path):
    toks = open(path, encoding="utf-8").read().split()
    npnt, nlin = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    per = len(vals) // nlin
    assert len(vals) == nlin * per, (len(vals), nlin)
    lines = [vals[i * per:(i + 1) * per] for i in range(nlin)]
    return npnt, lines


def build_board(q):
    """Coordinate model of W(3,q) (same construction as build_w37.py)."""
    def canon(v):
        for x in v:
            if x % q:
                inv = pow(int(x), -1, q)
                return tuple((inv * y) % q for y in v)
        raise ValueError

    pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)

    def bform(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    lines = set()
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            if bform(pi, pts[j]) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * pts[j][k]) % q for k in range(4))
                    span.add(idx[canon(w)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    return n, sorted(lines)


def adj_of(npnt, lines):
    a = [set() for _ in range(npnt)]
    for L in lines:
        for x in L:
            for y in L:
                if x != y:
                    a[x].add(y)
    return a


def double_plane(npnt, lines, x=0):
    adj = adj_of(npnt, lines)
    y = sorted(adj[x])[0]
    D = {x, y} | adj[x] | adj[y]
    return D, x, y


# ---------------------------------------------------------------- exact ILP
class Board:
    def __init__(self, npnt, lines):
        self.npnt = npnt
        self.lines = lines
        self.nl = len(lines)
        self.line_pts = [np.array(sorted(L), dtype=np.int64) for L in lines]

    def disjoint_lines(self, U):
        """lines meeting none of U."""
        return [li for li, L in enumerate(self.lines) if not (set(L) & U)]

    def min_blocking(self, U, timelimit=120.0):
        """Exact min |C|, C subset of U, hitting every line.
        Returns (value, C) ; (None, None) if some line misses U (infeasible)
        or if the solver failed / hit the time limit."""
        pos = np.full(self.npnt, -1, dtype=np.int64)
        Usort = np.array(sorted(U), dtype=np.int64)
        pos[Usort] = np.arange(len(Usort))
        rows, cols = [], []
        for li, L in enumerate(self.line_pts):
            m = pos[L] >= 0
            if not m.any():
                return None, None
            rows.append(np.full(int(m.sum()), li, dtype=np.int64))
            cols.append(pos[L[m]])
        rows = np.concatenate(rows)
        cols = np.concatenate(cols)
        A = csr_matrix((np.ones(len(rows)), (rows, cols)),
                       shape=(self.nl, len(Usort)))
        res = milp(c=np.ones(len(Usort)),
                   constraints=LinearConstraint(A, np.ones(self.nl),
                                                np.full(self.nl, np.inf)),
                   integrality=np.ones(len(Usort)),
                   bounds=Bounds(0, 1),
                   options={"time_limit": timelimit, "mip_rel_gap": 0.0,
                            "presolve": True})
        if res.fun is None or res.x is None:
            return None, None
        x = np.round(res.x).astype(int)
        C = set(Usort[x == 1].tolist())
        if res.status != 0:            # e.g. time limit: value is only an upper bound
            return None, C
        return int(round(res.fun)), C


# ---------------------------------------------------------------- checking
def is_blocking(C, lines):
    return all(any(p in C for p in L) for L in lines)


def check_inside(C, U):
    return set(C) <= set(U)


# ---------------------------------------------------------------- Z samplers
def structured_Z(board, D, outside, f, rng, q):
    """Named structured families of Z (size f) inside the 294 points outside D."""
    outs = list(outside)
    out_set = set(outs)
    out_adj = {p: None for p in outs}
    # adjacency restricted to outside, and lines fully tracked
    fams = {}
    # (a) f points on one line, as many of them outside D as possible
    best = None
    for L in board.lines:
        k = [p for p in L if p in out_set]
        if len(k) >= f and (best is None or len(k) > len(best)):
            best = k
    if best is not None:
        fams["line"] = sorted(rng.sample(best, f))
    # (b) f points on one line through a single outside point z (pencil of z)
    z = rng.choice(outs)
    pen = [p for p in outs if p != z and any(p in L for L in board.lines if z in L)]
    if len(pen) >= f - 1:
        fams["pencil_z"] = sorted([z] + rng.sample(pen, f - 1))
    # (c) partial ovoid: pairwise non-collinear outside points
    cap = []
    used_lines = set()
    order = outs[:]
    rng.shuffle(order)
    for p in order:
        ls = {li for li, L in enumerate(board.lines) if p in L}
        if ls & used_lines:
            continue
        cap.append(p)
        used_lines |= ls
        if len(cap) == f:
            break
    if len(cap) == f:
        fams["partial_ovoid"] = sorted(cap)
    # (d) whole outside part of a plane perp(z) for outside z
    adj = adj_of(board.npnt, board.lines)
    zz = rng.choice(outs)
    pl = sorted((({zz} | adj[zz]) & out_set) - D)
    if len(pl) >= f:
        fams["plane_trim"] = sorted(rng.sample(pl, f))
    # (e) f points on f distinct lines of a spread-like matching hitting the same
    #     set of D-lines: points outside D that each meet a line disjoint from D
    dis = board.disjoint_lines(D)
    if dis and f >= len(dis):
        fams["hit_disjoint"] = None
    return fams


def random_Z(outside, f, rng):
    return tuple(sorted(rng.sample(list(outside), f)))
