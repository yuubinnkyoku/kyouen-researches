"""Generalized-quadrangle toolkit for the double-pencil exploration.

Builds GQ(s,t) from coordinates, verifies the axioms, and computes
blocking numbers with an exact ILP (scipy.optimize.milp -> HiGHS).

Point sets are represented as tuples of field elements in normal form
(first non-zero coordinate equal to 1).  Lines are frozensets of points.
"""
import itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix


# ---------------------------------------------------------------- fields
class PF:
    """prime field F_q, q prime."""

    def __init__(self, q):
        self.q = q
        self.zero = 0
        self.one = 1
        self.elems = list(range(q))

    def add(self, a, b):
        return (a + b) % self.q

    def sub(self, a, b):
        return (a - b) % self.q

    def mul(self, a, b):
        return (a * b) % self.q

    def neg(self, a):
        return (-a) % self.q

    def inv(self, a):
        return pow(int(a), self.q - 2, self.q)

    def is_zero(self, a):
        return a % self.q == 0

    def frob(self, a):
        return a % self.q

    def key(self, a):
        return ("p", a % self.q)


class EF:
    """F_{q^2} = F_q[t]/(t^2 - t - 1); works for q = 2, 3."""

    def __init__(self, q):
        self.q = q
        self.zero = (0, 0)
        self.one = (1, 0)
        self.elems = [(a, b) for a in range(q) for b in range(q)]

    def add(self, a, b):
        return ((a[0] + b[0]) % self.q, (a[1] + b[1]) % self.q)

    def sub(self, a, b):
        return ((a[0] - b[0]) % self.q, (a[1] - b[1]) % self.q)

    def mul(self, a, b):
        a0, a1 = a
        b0, b1 = b
        q = self.q
        # (a0+a1 t)(b0+b1 t) = a0b0 + (a0b1+a1b0) t + a1b1 t^2,  t^2 = t+1
        return ((a0 * b0 + a1 * b1) % q,
                (a0 * b1 + a1 * b0 + a1 * b1) % q)

    def neg(self, a):
        return ((-a[0]) % self.q, (-a[1]) % self.q)

    def is_zero(self, a):
        return a[0] % self.q == 0 and a[1] % self.q == 0

    def pow(self, a, n):
        r = self.one
        b = a
        while n:
            if n & 1:
                r = self.mul(r, b)
            b = self.mul(b, b)
            n >>= 1
        return r

    def frob(self, a):
        return self.pow(a, self.q)

    def norm(self, a):
        return self.mul(a, self.frob(a))          # in F_q (t-part 0)

    def inv(self, a):
        n = self.norm(a)
        assert n[1] % self.q == 0 and n[0] % self.q != 0
        ni = pow(int(n[0]), self.q - 2, self.q)
        c = self.frob(a)
        return ((c[0] * ni) % self.q, (c[1] * ni) % self.q)

    def key(self, a):
        return ("e", a[0] % self.q, a[1] % self.q)


# ------------------------------------------------------- projective space
def normalize(F, v):
    for c in v:
        if not F.is_zero(c):
            ci = F.inv(c)
            return tuple(F.mul(x, ci) for x in v)
    return None


def projectivize(F, dim, keep=None):
    """all 1-dim subspaces, optionally filtered by keep(v)."""
    pts = set()
    for v in itertools.product(F.elems, repeat=dim):
        nv = normalize(F, v)
        if nv is None:
            continue
        if keep is not None and not keep(nv):
            continue
        pts.add(nv)
    return sorted(pts)


def span_points(F, u, v):
    out = set()
    for a, b in itertools.product(F.elems, repeat=2):
        if F.is_zero(a) and F.is_zero(b):
            continue
        w = tuple(F.add(F.mul(a, x), F.mul(b, y)) for x, y in zip(u, v))
        out.add(normalize(F, w))
    return frozenset(out)


# -------------------------------------------------------------- geometry
class GQ:
    def __init__(self, name, points, lines, s, t, F=None):
        self.name = name
        self.F = F
        self.points = list(points)
        self.pidx = {p: i for i, p in enumerate(self.points)}
        self.lines = [frozenset(L) for L in lines]
        self.s, self.t = s, t
        self.lines_at = {p: [] for p in self.points}
        self.lineidx = {}
        for j, L in enumerate(self.lines):
            self.lineidx[L] = j
            for p in L:
                self.lines_at[p].append(j)
        self._perp = {}

    # -------------------------------------------------- structure checks
    def verify(self):
        rep = {}
        rep["n_points"] = len(self.points)
        rep["n_lines"] = len(self.lines)
        ls = {len(L) for L in self.lines}
        rep["line_sizes"] = sorted(ls)
        rep["deg_per_point"] = sorted({len(self.lines_at[p]) for p in self.points})
        # two points on at most one line
        pair_count = {}
        for L in self.lines:
            for a, b in itertools.combinations(sorted(L), 2):
                pair_count[(a, b)] = pair_count.get((a, b), 0) + 1
        rep["max_pair_multiplicity"] = max(pair_count.values())
        rep["predicted_n_points"] = (self.s + 1) * (self.s * self.t + 1)
        rep["predicted_n_lines"] = (self.t + 1) * (self.s * self.t + 1)
        # GQ axiom
        bad = 0
        zero_hits = 0
        for P in self.points:
            per = self.perp(P)
            for L in self.lines:
                if P in L:
                    continue
                hits = len([q for q in L if q in per])
                if hits > 1:
                    bad += 1
                elif hits == 0:
                    zero_hits += 1
        rep["axiom_violations"] = bad
        rep["nonincident_pairs_with_no_collinear_point"] = zero_hits
        rep["ok"] = (bad == 0
                     and rep["line_sizes"] == [self.s + 1]
                     and rep["deg_per_point"] == [self.t + 1]
                     and rep["max_pair_multiplicity"] == 1
                     and rep["n_points"] == rep["predicted_n_points"]
                     and rep["n_lines"] == rep["predicted_n_lines"])
        return rep

    # ------------------------------------------------------------ perps
    def dual(self):
        """point-line dual: points become lines and vice versa (s,t) -> (t,s)."""
        pts = [frozenset(L) for L in self.lines]                       # dual points
        ln = [frozenset(frozenset(self.lines[j]) for j in self.lines_at[P])
              for P in self.points]                                    # dual lines
        return GQ(self.name + "^D", pts, ln, self.t, self.s, self.F)

    def perp(self, p):
        if p in self._perp:
            return self._perp[p]
        S = {p}
        for j in self.lines_at[p]:
            S |= self.lines[j]
        self._perp[p] = frozenset(S)
        return self._perp[p]

    def collinear(self, p, q):
        per = self.perp(p)
        return q in per

    def double_perp(self, x, y):
        return frozenset(self.perp(x) | self.perp(y))

    # --------------------------------------------------------- blocking
    def blocking_number(self, candidate=None, time_limit=120, extra_rows=None):
        """exact min blocking set with all its points inside `candidate`."""
        cand = self.points if candidate is None else sorted(candidate)
        idx = {p: i for i, p in enumerate(cand)}
        rows = []
        for L in self.lines:
            cols = [idx[p] for p in L if p in idx]
            if not cols:
                return {"status": "infeasible", "tau": None,
                        "witness_line": sorted(L)[:3]}
            rows.append(cols)
        if extra_rows:
            rows.extend(extra_rows)
        A = lil_matrix((len(rows), len(cand)))
        for i, cols in enumerate(rows):
            for c in cols:
                A[i, c] = 1
        res = milp(c=np.ones(len(cand)),
                   constraints=LinearConstraint(csr_matrix(A), lb=1, ub=np.inf),
                   integrality=np.ones(len(cand)),
                   bounds=Bounds(0, 1),
                   options={"time_limit": time_limit, "mip_rel_gap": 0.0,
                            "presolve": True})
        out = {"status": res.status, "message": res.message,
               "n_candidates": len(cand)}
        if res.x is not None:
            sol = [cand[i] for i in range(len(cand)) if res.x[i] > 0.5]
            out["tau"] = len(sol)
            out["solution"] = sol
        else:
            out["tau"] = None
        out["dual_bound"] = getattr(res, "mip_dual_bound", None)
        out["gap"] = getattr(res, "mip_gap", None)
        return out


# ------------------------------------------------------------ builders
def build_Q4q(q):
    """parabolic quadrangle Q(4,q), q odd: x0x1 + x2x3 + x4^2 = 0 in PG(4,q)."""
    F = PF(q)
    two = (2 * 1) % q

    def Q(v):
        return F.add(F.add(F.mul(v[0], v[1]), F.mul(v[2], v[3])),
                     F.mul(v[4], v[4]))

    def B(u, v):
        t = F.add(F.add(F.mul(u[0], v[1]), F.mul(u[1], v[0])),
                  F.add(F.mul(u[2], v[3]), F.mul(u[3], v[2])))
        return F.add(t, F.mul(two, F.mul(u[4], v[4])))

    pts = projectivize(F, 5, keep=lambda v: F.is_zero(Q(v)))
    lines = set()
    for u, v in itertools.combinations(pts, 2):
        if not F.is_zero(B(u, v)):
            continue
        lines.add(span_points(F, u, v))
    return GQ(f"Q(4,{q})", pts, lines, q, q, F)


def build_H3q2(q):
    """Hermitian surface H(3,q^2): x0^q y1 + x1^q y0 + x2^q y3 + x3^q y2 = 0."""
    F = EF(q)

    def h(u, v):
        t = F.add(F.mul(F.frob(u[0]), v[1]), F.mul(F.frob(u[1]), v[0]))
        t = F.add(t, F.add(F.mul(F.frob(u[2]), v[3]), F.mul(F.frob(u[3]), v[2])))
        return t

    pts = projectivize(F, 4, keep=lambda v: F.is_zero(h(v, v)))
    lines = set()
    for u, v in itertools.combinations(pts, 2):
        if not F.is_zero(h(u, v)):
            continue
        lines.add(span_points(F, u, v))
    # H(3,q^2) is a GQ of order (q^2, q): lines have q^2+1 points, q+1 lines per point
    return GQ(f"H(3,{q*q})", pts, lines, q * q, q, F)


def build_W3q(q):
    """symplectic W(3,q) (control): x0y1-x1y0+x2y3-x3y2."""
    F = PF(q)

    def B(u, v):
        t = F.sub(F.mul(u[0], v[1]), F.mul(u[1], v[0]))
        t = F.add(t, F.sub(F.mul(u[2], v[3]), F.mul(u[3], v[2])))
        return t

    pts = projectivize(F, 4, keep=lambda v: True)   # alternating form: all isotropic
    lines = set()
    for u, v in itertools.combinations(pts, 2):
        if not F.is_zero(B(u, v)):
            continue
        lines.add(span_points(F, u, v))
    return GQ(f"W(3,{q})", pts, lines, q, q, F)


def build_doily():
    """GQ(2,2): points = 2-subsets of {1..6}, lines = 1-factors of K_6."""
    V = range(1, 7)
    pts = [frozenset(e) for e in itertools.combinations(V, 2)]
    lines = []
    for perm_pairs in _one_factors(V):
        lines.append(frozenset(perm_pairs))
    return GQ("GQ(2,2) doily", pts, lines, 2, 2)


def _one_factors(V):
    V = list(V)

    def rec(rem):
        if not rem:
            yield []
            return
        a = rem[0]
        for i in range(1, len(rem)):
            b = rem[i]
            rest = [x for x in rem[1:] if x != b]
            for tail in rec(rest):
                yield [frozenset((a, b))] + tail

    return list(rec(V))
