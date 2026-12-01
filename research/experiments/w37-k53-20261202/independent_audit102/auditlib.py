"""Fresh audit library (independent_audit102).

Finite fields, projective/polar geometries (W(3,q), Q(4,q), H(3,q^2)),
generalized-quadrangle axiom checks, and thin wrappers around HiGHS
(scipy.optimize.milp).  Written from scratch for the audit; no code is
imported from the items or from previous experiment directories.
"""
import itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix


# --------------------------------------------------------------------------
# finite fields
# --------------------------------------------------------------------------
class GF:
    """GF(p^k) with elements encoded as base-p digit ints.

    irr = coefficients [c0,...,c_{k-1}] of the monic irreducible
    x^k + c_{k-1} x^{k-1} + ... + c0  (so x^k = -(c0 + c1 x + ...)).
    """

    def __init__(self, p, k=1, irr=None):
        self.p, self.k = p, k
        q = self.q = p ** k
        if k == 1:
            irr = [0]
        self.mul = [[0] * q for _ in range(q)]
        self.add = [[0] * q for _ in range(q)]
        self.neg = [0] * q
        self.inv = [0] * q
        dig = lambda a: [(a // p ** i) % p for i in range(k)]
        val = lambda ds: sum(int(d) * p ** i for i, d in enumerate(ds))
        for a in range(q):
            da = dig(a)
            self.neg[a] = val([(-d) % p for d in da])
            for b in range(q):
                db = dig(b)
                self.add[a][b] = val([(da[i] + db[i]) % p for i in range(k)])
                prod = [0] * (2 * k - 1)
                for i in range(k):
                    for j in range(k):
                        prod[i + j] = (prod[i + j] + da[i] * db[j]) % p
                for d in range(2 * k - 2, k - 1, -1):
                    c = prod[d] % p
                    if c:
                        prod[d] = 0
                        for i in range(k):
                            prod[d - k + i] = (prod[d - k + i] - c * irr[i]) % p
                self.mul[a][b] = val(prod[:k])
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
        self.inv[0] = None
        # Frobenius a -> a^p (used for Hermitian forms with q = p)
        self.frob = [a ** p for a in range(q)] if False else None

    def power(self, a, e):
        if e == 0:
            return 1 if self.k > 0 else 1
        r, b = 1, a
        while e:
            if e & 1:
                r = self.mul[r][b]
            b = self.mul[b][b]
            e >>= 1
        return r

    def pow_p(self, a):
        """a^p (generator of the Galois group of GF(p^k)/GF(p))."""
        return self.power(a, self.p)


def projective_points(f, n):
    """All 1-spaces of f^n, normalised so the first nonzero coordinate is 1."""
    pts, idx = [], {}
    for v in itertools.product(range(f.q), repeat=n):
        if not any(v):
            continue
        first = next(c for c in v if c)
        iv = f.inv[first]
        nv = tuple(f.mul[c][iv] for c in v)
        if nv not in idx:
            idx[nv] = len(pts)
            pts.append(nv)
    return pts, idx


def subspaces2(f, n):
    """All 2-dimensional subspaces of f^n as reduced row-echelon bases."""
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            f1 = [c for c in range(i + 1, n) if c != j]
            f2 = [c for c in range(j + 1, n)]
            for a in itertools.product(range(f.q), repeat=len(f1)):
                r1 = [0] * n
                r1[i] = 1
                for c, v in zip(f1, a):
                    r1[c] = v
                for b in itertools.product(range(f.q), repeat=len(f2)):
                    r2 = [0] * n
                    r2[j] = 1
                    for c, v in zip(f2, b):
                        r2[c] = v
                    out.append((tuple(r1), tuple(r2)))
    return out


# --------------------------------------------------------------------------
# geometries
# --------------------------------------------------------------------------
class Geometry:
    def __init__(self, name, s, t, points, idx, lines, f=None):
        self.name, self.s, self.t = name, s, t
        self.points, self.idx, self.lines = points, idx, lines
        self.f = f
        self.np_, self.nl = len(points), len(lines)
        self.point_lines = [[] for _ in points]
        for li, L in enumerate(lines):
            for p in L:
                self.point_lines[p].append(li)

    def __repr__(self):
        return (f"<GQ {self.name} ({self.s},{self.t}) "
                f"{self.np_} points / {self.nl} lines>")

    def meet(self, p, q):
        """common line index or None"""
        for li in self.point_lines[p]:
            if q in self.lines[li]:
                return li
        return None

    def axiom_check(self):
        """Verify the GQ(s,t) axioms and the srg parameters of the point graph."""
        f = self.f
        out = {}
        out['line_sizes'] = sorted(set(len(L) for L in self.lines))
        out['point_degrees'] = sorted(set(len(x) for x in self.point_lines))
        # two points on at most one line
        bad = 0
        for p in range(self.np_):
            for q in range(p + 1, self.np_):
                if sum(1 for li in self.point_lines[p] if q in self.lines[li]) > 1:
                    bad += 1
        out['pairs_on_two_lines'] = bad
        # point not on a line has exactly one collinear point on it
        cov = np.zeros((self.np_, self.np_), dtype=bool)
        for L in self.lines:
            for p in L:
                for q in L:
                    if p != q:
                        cov[p, q] = True
        out['max_collinear_on_line_projection'] = None
        proj = set()
        for L in self.lines:
            Ls = set(L)
            for p in range(self.np_):
                if p in Ls:
                    continue
                c = int(cov[p, list(L)].sum())
                proj.add(c)
        out['projection_counts'] = sorted(proj)
        k = cov.sum(axis=1)
        out['k_set'] = sorted(set(k.tolist()))
        lam = set()
        mu = set()
        C = cov.astype(np.int32)
        Cn = C @ C
        for p in range(0, self.np_, max(1, self.np_ // 50)):
            nb = np.nonzero(C[p])[0]
            if len(nb):
                lam.update(Cn[p, nb].tolist())
            nnb = np.nonzero(~C[p])[0]
            nnb = nnb[nnb != p]
            if len(nnb):
                mu.update(Cn[p, nnb].tolist())
        out['lambda_set'] = sorted(lam)
        out['mu_set'] = sorted(mu)
        out['collinear_pairs'] = int(C.sum() // 2)
        return out

    def perp(self, x):
        """points collinear with x, including x itself (polar hyperplane)"""
        return [p for p in range(self.np_) if p == x or self.cov_row(x)[p]]

    def cov_row(self, x):
        r = np.zeros(self.np_, dtype=bool)
        for li in self.point_lines[x]:
            for p in self.lines[li]:
                r[p] = True
        r[x] = True
        return r

    def collinearity_matrix(self):
        C = np.zeros((self.np_, self.np_), dtype=np.int8)
        for L in self.lines:
            for i, p in enumerate(L):
                for q in L[i + 1:]:
                    C[p, q] = C[q, p] = 1
        return C


def build_polar(name, f, n, singular, polar_zero):
    """Build the point set of a polar space and its totally singular lines."""
    pts, idx = projective_points(f, n)
    keep = [p for p in pts if singular(p)]
    kidx = {p: i for i, p in enumerate(keep)}
    lines = []
    seen = set()
    for (r1, r2) in subspaces2(f, n):
        if not polar_zero(r1, r2):
            continue
        # the q+1 projective points of this 2-space
        lp = []
        ok = True
        for a in range(f.q):
            for b in range(f.q):
                if a == 0 and b == 0:
                    continue
                v = tuple(f.add[f.mul[a][r1[c]]][f.mul[b][r2[c]]] for c in range(n))
                first = next(c for c in v if c)
                iv = f.inv[first]
                nv = tuple(f.mul[c][iv] for c in v)
                if not singular(nv):
                    ok = False
                    break
                lp.append(nv)
            if not ok:
                break
        if not ok:
            continue
        key = frozenset(idx[v] for v in lp)
        if key in seen:
            continue
        seen.add(key)
        lines.append(tuple(sorted(set(idx[v] for v in lp))))
    # restrict to singular points only (all line points are singular anyway)
    remap = {}
    P = []
    for p in range(len(pts)):
        if pts[p] in kidx:
            remap[p] = len(P)
            P.append(pts[p])
    lines = [tuple(sorted(remap[p] for p in L)) for L in lines]
    return Geometry(name, 0, 0, P, {p: i for i, p in enumerate(P)},
                    sorted(set(lines)), f)


def build_W3(f, q):
    """Symplectic W(3,q): points = 1-spaces, B = x0y1-x1y0+x2y3-x3y2."""
    def B(u, v):
        return f.add[f.add[f.mul[u[0]][v[1]]][f.neg[f.mul[u[1]][v[0]]]]][
            f.add[f.mul[u[2]][v[3]]][f.neg[f.mul[u[3]][v[2]]]]]
    g = build_polar(f"W(3,{q})", f, 4, lambda v: True,
                    lambda u, v: B(u, v) == 0)
    g.s = g.t = q
    g.form = B
    g.collinear = lambda u, v: B(u, v) == 0
    return g


def build_Q4(f, q):
    """Parabolic quadric Q(4,q): Q = x0^2 + x1 x2 + x3 x4."""
    def Q(v):
        return f.add[f.add[f.mul[v[0]][v[0]]][f.mul[v[1]][v[2]]]][f.mul[v[3]][v[4]]]
    def B(u, v):
        # 2 u0 v0 + u1 v2 + u2 v1 + u3 v4 + u4 v3
        t1 = f.add[f.mul[u[0]][v[0]]][f.mul[u[0]][v[0]]]
        t2 = f.add[f.mul[u[1]][v[2]]][f.mul[u[2]][v[1]]]
        t3 = f.add[f.mul[u[3]][v[4]]][f.mul[u[4]][v[3]]]
        return f.add[f.add[t1][t2]][t3]
    g = build_polar(f"Q(4,{q})", f, 5, lambda v: Q(v) == 0,
                    lambda u, v: B(u, v) == 0)
    g.s = g.t = q
    g.form = B
    g.collinear = lambda u, v: B(u, v) == 0
    return g


def build_H3(f, q):
    """Hermitian H(3,q^2): points of PG(3,q^2), h(x,y) = sum x_i^q y_i."""
    def h(u, v):
        acc = 0
        for i in range(4):
            acc = f.add[acc][f.mul[f.pow_p(u[i])][v[i]]]
        return acc
    def B(u, v):
        return h(u, v)
    g = build_polar(f"H(3,{q*q})", f, 4, lambda v: h(v, v) == 0,
                    lambda u, v: h(u, v) == 0)
    g.s, g.t = q * q, q
    g.form = B
    g.collinear = lambda u, v: h(u, v) == 0
    return g


def dual_geometry(g):
    """Dual GQ: points <-> lines, incidence reversed."""
    pts = list(range(g.nl))
    lines = []
    for p in range(g.np_):
        lines.append(tuple(sorted(g.point_lines[p])))
    d = Geometry(g.name + "^D", g.t, g.s, pts, {i: i for i in pts},
                 sorted(set(lines)), g.f)
    return d


# --------------------------------------------------------------------------
# blocking-set ILPs (HiGHS through scipy)
# --------------------------------------------------------------------------
def _incidence(g, allowed):
    allowed = sorted(allowed)
    pos = {p: i for i, p in enumerate(allowed)}
    rows, cols = [], []
    empty = 0
    for li, L in enumerate(g.lines):
        hit = False
        for p in L:
            if p in pos:
                rows.append(li)
                cols.append(pos[p])
                hit = True
        if not hit:
            empty += 1
    A = csr_matrix((np.ones(len(rows)), (rows, cols)),
                   shape=(len(g.lines), len(allowed)))
    return A, allowed, pos, empty


def min_blocking(g, allowed=None, time_limit=120, mip_rel_gap=0.0):
    """Minimum S subseteq `allowed` meeting every line of g."""
    if allowed is None:
        allowed = set(range(g.np_))
    A, allowed, pos, empty = _incidence(g, allowed)
    if empty:
        return {'status': 'infeasible (a line misses the region)',
                'value': None, 'gap': None, 'subset': None, 'seconds': 0.0}
    import time
    t0 = time.time()
    res = milp(c=np.ones(len(allowed)),
               constraints=LinearConstraint(A, lb=np.ones(g.nl),
                                            ub=np.full(g.nl, np.inf)),
               integrality=np.ones(len(allowed)), bounds=Bounds(0, 1),
               options={'time_limit': time_limit, 'mip_rel_gap': mip_rel_gap,
                        'disp': False})
    dt = time.time() - t0
    out = {'status': res.status, 'message': res.message, 'seconds': dt,
           'gap': getattr(res, 'mip_gap', None),
           'dual_bound': getattr(res, 'mip_dual_bound', None)}
    if res.x is not None and res.status in (0, 1):
        sel = [allowed[i] for i in range(len(allowed)) if res.x[i] > 0.5]
        # independent verification of coverage
        cov = np.zeros(g.nl, dtype=bool)
        for p in sel:
            for li in g.point_lines[p]:
                cov[li] = True
        out['value'] = len(sel)
        out['subset'] = sel
        out['covers_all'] = bool(cov.all())
        out['obj'] = float(res.fun)
    else:
        out['value'] = None
        out['subset'] = None
    return out


def m_ovoid_ilp(g, m, time_limit=120):
    """Feasibility of an m-ovoid: every line exactly m points, x in {0,1}."""
    A, allowed, pos, empty = _incidence(g, set(range(g.np_)))
    import time
    t0 = time.time()
    res = milp(c=np.zeros(g.np_),
               constraints=LinearConstraint(A, lb=np.full(g.nl, m),
                                            ub=np.full(g.nl, m)),
               integrality=np.ones(g.np_), bounds=Bounds(0, 1),
               options={'time_limit': time_limit, 'mip_rel_gap': 0.0,
                        'disp': False})
    dt = time.time() - t0
    out = {'status': res.status, 'message': res.message, 'seconds': dt}
    if res.x is not None and res.status in (0, 1):
        sel = [i for i in range(g.np_) if res.x[i] > 0.5]
        hist = [0] * (g.s + 2)
        for L in g.lines:
            hist[sum(1 for p in L if p in set(sel))] += 1
        out['subset'] = sel
        out['size'] = len(sel)
        out['line_histogram'] = {k: v for k, v in enumerate(hist) if v}
        out['is_m_ovoid'] = all(sum(1 for p in L if p in set(sel)) == m
                                for L in g.lines)
    else:
        out['subset'] = None
    return out


# --------------------------------------------------------------------------
# spreads
# --------------------------------------------------------------------------
def find_spread(g, seed=0, max_nodes=400000):
    """Exact cover: partition the points into lines (a spread).
    Most-constrained-point branching with random tie order."""
    import random
    rng = random.Random(seed)
    nodes = [0]

    def dfs(uncovered, chosen):
        if not uncovered:
            return list(chosen)
        if nodes[0] > max_nodes:
            return None
        nodes[0] += 1
        best, bestc = None, None
        for p in uncovered:
            cand = [li for li in g.point_lines[p]
                    if all(q in uncovered for q in g.lines[li])]
            if bestc is None or len(cand) < len(bestc):
                best, bestc = p, cand
            if len(cand) == 0:
                return None
            if len(cand) == 1:
                break
        rng.shuffle(bestc)
        for li in bestc:
            r = dfs(uncovered - set(g.lines[li]), chosen + [li])
            if r is not None:
                return r
        return None

    return dfs(set(range(g.np_)), [])


def load_board(path):
    with open(path) as fh:
        first = fh.readline().split()
        npts, nlines = int(first[0]), int(first[1])
        lines = []
        for ln in fh:
            ln = ln.strip()
            if not ln:
                continue
            lines.append(tuple(int(x) for x in ln.split()))
    return npts, nlines, lines


def board_geometry(npts, lines, name="board"):
    g = Geometry(name, 0, 0, list(range(npts)), {i: i for i in range(npts)},
                 sorted(set(lines)), None)
    g.np_ = npts
    return g
