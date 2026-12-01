"""W(3,7) k=53 blocking-set SAT encoding: parsing, geometry, CNF construction.

Reduction used here (see task spec / parent SUMMARY.md):
  A blocking C with |C| = 50 + m, m = 3, decomposes w.r.t. a fixed spread S (50 lines,
  partitioning the 400 points) as a choice of at least one point in each spread class,
  with exactly m 'extra' points.  Fix the set E of extra points (the triple orbit
  representative).  Then remaining freedom: pick a set C with E subset C, |C n class| >= 1
  for all 50 classes and |C n class| <= 1 + (number of points of E in that class).
  Every such C has |C| <= 53 and C is blocking iff every spread line is hit (automatic)
  and every non-spread line disjoint from E is hit by C.

  So SAT(E) => a blocking set of size <= 53 exists => (monotone) a 53-point blocking set
  exists.  Conversely a 53-point blocking set C gives, for any choice of one representative
  per spread class inside C, an excess triple E with C a model of SAT(E).
"""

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
        # line_of_point[p] = the 8 line ids through p
        self.line_of_point = [[] for _ in range(400)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.line_of_point[p].append(li)
        assert all(len(v) == 8 for v in self.line_of_point)

        with open(spread) as f:
            self.spread = [int(t) for t in f.read().split()]
        assert len(self.spread) == 50
        self.cls = {}                      # line id -> spread class 0..49
        self.spread_set = set(self.spread)
        for c, li in enumerate(self.spread):
            assert li not in self.cls
            self.cls[li] = c
        assert len(self.spread_set) == 50
        # classes are a partition of the 400 points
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
        # each non-spread line meets each spread class in at most one point
        for li in self.nonspread:
            cs = set(self.class_of_point[p] for p in self.lines[li])
            assert len(cs) == 8, (li, cs)

    # variable id for the point at (class, position); 1-based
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
    """Encode sum(lits) <= k by forbidding all (k+1)-subsets (correct for small k)."""
    import itertools
    if k < 0:
        clauses.append([])
        return
    if k >= len(lits):
        return
    for comb in itertools.combinations(lits, k + 1):
        clauses.append([-v for v in comb])


def build(geom, E, cap=False, cap_k=4, overlap=None, exact=False, cover_card=False,
          extra_clauses_out=None):
    """Return (clauses, nvars).  E = list of extra point ids (m = len(E)).

    exact=True additionally forces |C n class| = 1 + multiplicity for every spread
    class, i.e. |C| = 50 + m exactly (WLOG: any 53-blocking set has exactly one point
    of C on each spread line beyond its designated extras).  Note that with extras
    forced by unit clauses this is just 'one more non-extra point per extra class'.
    """
    nv = 400
    clauses = []
    mult = [0] * 50
    for e in E:
        mult[geom.class_of_point[e]] += 1
    extra_pts = [set() for _ in range(50)]
    for e in E:
        extra_pts[geom.class_of_point[e]].add(e)
    # at least one point per spread class
    for c in range(50):
        clauses.append([geom.var(c, pos) for pos in range(8)])
    if exact:
        for c in range(50):
            others = [geom.var(c, pos) for pos in range(8)
                      if geom.class_points[c][pos] not in extra_pts[c]]
            # at least one non-extra point  (= 1 + mult_c points in total)
            clauses.append(others)
            # at most one non-extra point
            atmost(clauses, others, 1)
    else:
        # at most (1 + multiplicity) points per spread class
        for c in range(50):
            atmost(clauses, [geom.var(c, pos) for pos in range(8)], 1 + mult[c])
    # unit clauses for the extras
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
        # CAP LEMMA: any blocking C with |C| <= K has |C n L| <= K - 49 for every line L.
        # (Spread lines are already <= cap_k by the per-class at-most constraints.)
        for li in geom.nonspread:
            atmost(clauses, geom.line_vars(li), cap_k)

    if cover_card:
        # CAPACITY / WASTE PRUNE as one global cardinality constraint.
        # For the transversal T: sum over the 350 non-spread lines of |T n L| = 50*7 = 350,
        # so  #lines covered by T = 350 - waste  and  waste = #{lines missed by T}.
        # Every line missed by T must be covered by E, hence at most 350 - M of them:
        #        sum_{L non-spread} z_L  >=  M,   z_L <-> (|T n L| >= 1).
        # (In the exact-53 encoding C and T agree on all but the 3 extras, and the extras
        #  sit on lines that z_L counts, so the same bound M = 350 - |cov(E)| is valid:
        #  a line can only be "missed" by C if it is one of the M lines not covered by E.)
        nyz = 0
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
        nyz = len(zvars)

    ny = 0
    if overlap is not None:
        # y_L <-> (|C n L| >= 2) for non-spread lines L, then sum y_L <= overlap.
        # sum max(0,t_L-1) <= overlap implies sum [t_L>=2] <= overlap, so this is a
        # sound (relaxed) form of the capacity/overlap bound; it cuts partial assignments.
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
        ny = len(yvars)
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
    return clauses, nv


def verify_blocking(geom, C):
    C = set(C)
    bad = [li for li in range(400) if not (C & set(geom.lines[li]))]
    return (not bad), bad


def load_reps():
    with open(REPS) as f:
        return [[int(t) for t in ln.split()] for ln in f if ln.strip()]
