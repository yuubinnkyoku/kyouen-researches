"""W(3,7) k=53 blocking-set SAT encoding, COPY of ../../independent_sat/sat_common.py
plus ONE extra control: `force_points` (unit clauses x_p = 1).

Only differences from the original (which is untouched):
  * build(..., force_points=())  -> appends unit clauses geom.var_of_point(p) for p in force_points
  * the returned dict-free signature is unchanged otherwise.

Rationale (point-transitivity of Sp(4,7)) and the exact soundness status of the added
unit clause are discussed in SUMMARY.md; see also verify_symmetry.py.
"""

import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BASE = os.path.join(REPO, "research", "experiments", "tau-q7-and-w35-census-20261202")
BOARD = os.path.join(BASE, "w37_board.txt")
SPREAD = os.path.join(BASE, "independent_q7_machinery", "spread_w37.txt")
REPS = os.path.join(BASE, "independent_q7_machinery", "reps_m3.txt")


class Geom:
    def __init__(self, board=BOARD, spread=SPREAD):
        with open(board) as f:
            hdr = f.readline().split()
            assert hdr == ["400", "400"], hdr
            self.lines = [[int(t) for t in ln.split()] for ln in f if ln.strip()]
        assert len(self.lines) == 400
        assert all(len(L) == 8 for L in self.lines)
        self.line_of_point = [[] for _ in range(400)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.line_of_point[p].append(li)
        assert all(len(v) == 8 for v in self.line_of_point)

        with open(spread) as f:
            self.spread = [int(t) for t in f.read().split()]
        assert len(self.spread) == 50
        self.cls = {}
        self.spread_set = set(self.spread)
        for c, li in enumerate(self.spread):
            assert li not in self.cls
            self.cls[li] = c
        assert len(self.spread_set) == 50
        self.class_points = [self.lines[li][:] for li in self.spread]
        self.class_of_point = [None] * 400
        self.pos_in_class = [None] * 400
        for c, pts in enumerate(self.class_points):
            for pos, p in enumerate(pts):
                assert self.class_of_point[p] is None
                self.class_of_point[p] = c
                self.pos_in_class[p] = pos
        assert all(x is not None for x in self.class_of_point)
        self.nonspread = [li for li in range(400) if li not in self.spread_set]
        assert len(self.nonspread) == 350
        for li in self.nonspread:
            cs = set(self.class_of_point[p] for p in self.lines[li])
            assert len(cs) == 8, (li, cs)

    @staticmethod
    def var(c, pos):
        return 1 + 8 * c + pos

    def var_of_point(self, p):
        return self.var(self.class_of_point[p], self.pos_in_class[p])

    def point_of_var(self, v):
        c, pos = divmod(v - 1, 8)
        return self.class_points[c][pos]

    def line_vars(self, li):
        return [self.var_of_point(p) for p in self.lines[li]]

    def hits(self, C, li):
        return sum(1 for p in self.lines[li] if p in C)


def atmost(clauses, lits, k):
    if k < 0:
        clauses.append([])
        return
    if k >= len(lits):
        return
    for comb in itertools.combinations(lits, k + 1):
        clauses.append([-v for v in comb])


def build(geom, E, cap=False, cap_k=4, overlap=None, exact=False, cover_card=False,
          force_points=()):
    """Return (clauses, nvars, info).  E = list of extra point ids (m = len(E)).

    force_points: iterable of point ids whose variable is forced true by a unit clause
    (the added point-transitivity symmetry break).  info records the forced units.
    """
    nv = 400
    clauses = []
    mult = [0] * 50
    for e in E:
        mult[geom.class_of_point[e]] += 1
    extra_pts = [set() for _ in range(50)]
    for e in E:
        extra_pts[geom.class_of_point[e]].add(e)
    for c in range(50):
        clauses.append([geom.var(c, pos) for pos in range(8)])
    if exact:
        for c in range(50):
            others = [geom.var(c, pos) for pos in range(8)
                      if geom.class_points[c][pos] not in extra_pts[c]]
            clauses.append(others)
            atmost(clauses, others, 1)
    else:
        for c in range(50):
            atmost(clauses, [geom.var(c, pos) for pos in range(8)], 1 + mult[c])
    for e in E:
        clauses.append([geom.var_of_point(e)])

    covE = set()
    for e in E:
        for li in geom.line_of_point[e]:
            if li not in geom.spread_set:
                covE.add(li)
    required = [li for li in geom.nonspread if li not in covE]
    for li in required:
        clauses.append(geom.line_vars(li))

    if cap:
        for li in geom.nonspread:
            atmost(clauses, geom.line_vars(li), cap_k)

    if cover_card:
        zvars = []
        covE = set()
        for e in E:
            for li in geom.line_of_point[e]:
                if li not in geom.spread_set:
                    covE.add(li)
        for li in geom.nonspread:
            lv = geom.line_vars(li)
            nv += 1
            z = nv
            zvars.append(z)
            for v in lv:
                clauses.append([-v, z])
            if li in covE:
                clauses.append([-z] + lv)
        M = len([li for li in geom.nonspread if li not in covE])
        try:
            from pysat.card import CardEnc, EncType
            cnf = CardEnc.atleast(lits=zvars, bound=M, top_id=nv,
                                  encoding=EncType.seqcounter)
            nv = max(nv, cnf.nv)
            for cl in cnf.clauses:
                clauses.append(list(cl))
        except Exception:                                    # pragma: no cover
            pass

    if overlap is not None:
        yvars = []
        for li in geom.nonspread:
            lv = geom.line_vars(li)
            nv += 1
            y = nv
            yvars.append(y)
            for i, v in enumerate(lv):
                clauses.append([-y] + [w for w in lv if w != v])
            for i in range(8):
                for j in range(i + 1, 8):
                    clauses.append([y, -lv[i], -lv[j]])
        try:
            from pysat.card import CardEnc, EncType
        except Exception:                                    # pragma: no cover
            CardEnc = None
        if CardEnc is not None:
            cnf = CardEnc.atmost(lits=yvars, bound=overlap, top_id=nv,
                                 encoding=EncType.seqcounter)
            nv = max(nv, cnf.nv)
            for cl in cnf.clauses:
                clauses.append(list(cl))
        else:                                                # pragma: no cover
            atmost(clauses, yvars, overlap)

    # ---- THE ADDED LEVER: point-transitivity unit clauses -------------------
    forced_units = []
    for p in force_points:
        v = geom.var_of_point(p)
        clauses.append([v])
        forced_units.append(v)

    info = {"forced_points": list(force_points), "forced_units": forced_units,
            "n_forced": len(forced_units)}
    return clauses, nv, info


def verify_blocking(geom, C):
    C = set(C)
    bad = [li for li in range(400) if not (C & set(geom.lines[li]))]
    return (not bad), bad


def load_reps():
    with open(REPS) as f:
        return [[int(t) for t in ln.split()] for ln in f if ln.strip()]
