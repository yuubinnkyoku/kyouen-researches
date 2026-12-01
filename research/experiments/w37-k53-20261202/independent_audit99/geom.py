"""Fresh, independent W(3,q) geometry code for audit99.

Points = 1-dim subspaces of F_q^4, B(x,y) = x0y1 - x1y0 + x2y3 - x3y2,
lines = totally isotropic 2-spaces.
Supports prime q and q=4 via GF(4) = GF(2)[t]/(t^2+t+1).
No code from the audited artifacts is imported.
"""
import itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


class Field:
    def __init__(self, q):
        self.q = q
        if q == 4:
            els = [0, 1, 2, 3]

            def mul(a, b):
                r = 0
                while b:
                    if b & 1:
                        r ^= a
                    b >>= 1
                    a <<= 1
                    if a & 4:
                        a ^= 7
                return r

            self.add = lambda a, b: a ^ b
            self.sub = lambda a, b: a ^ b
            self.neg = lambda a: a
            self.mul = mul
        else:
            els = list(range(q))
            self.add = lambda a, b: (a + b) % q
            self.sub = lambda a, b: (a - b) % q
            self.neg = lambda a: (-a) % q
            self.mul = lambda a, b: (a * b) % q
        self.els = els
        self.inv = {}
        for a in els[1:]:
            for b in els[1:]:
                if self.mul(a, b) == 1:
                    self.inv[a] = b
                    break
            else:
                raise ValueError("no inverse for %r in GF(%d)" % (a, q))
        # dense tables for speed
        self.Tadd = [[self.add(a, b) for b in els] for a in els]
        self.Tsub = [[self.sub(a, b) for b in els] for a in els]
        self.Tmul = [[self.mul(a, b) for b in els] for a in els]


def canon(v, F):
    for x in v:
        if x:
            iv = F.inv[x]
            return tuple(F.Tmul[y][iv] for y in v)
    raise ValueError("zero vector")


def build(q):
    F = Field(q)
    pts = []
    idx = {}
    for v in itertools.product(F.els, repeat=4):
        if not any(v):
            continue
        w = canon(v, F)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    n = len(pts)
    Ta, Ts, Tm = F.Tadd, F.Tsub, F.Tmul

    def B(a, b):
        return Ta[Ts[Tm[a[0]][b[1]]][Tm[a[1]][b[0]]]][Ts[Tm[a[2]][b[3]]][Tm[a[3]][b[2]]]]

    Bm = [[0] * n for _ in range(n)]
    for i in range(n):
        a = pts[i]
        for j in range(i + 1, n):
            v = B(a, pts[j])
            Bm[i][j] = v
            Bm[j][i] = v
    lineset = set()
    for i in range(n):
        for j in range(i + 1, n):
            if Bm[i][j]:
                continue
            a, b = pts[i], pts[j]
            span = set()
            for s in F.els:
                for t in F.els:
                    if s == 0 and t == 0:
                        continue
                    v = tuple(Ta[Tm[s][a[k]]][Tm[t][b[k]]] for k in range(4))
                    span.add(idx[canon(v, F)])
            lineset.add(frozenset(span))
    lines = sorted((tuple(sorted(L)) for L in lineset))
    return Geo(q, F, pts, idx, lines, Bm)


class Geo:
    def __init__(self, q, F, pts, idx, lines, Bm):
        self.q = q
        self.F = F
        self.pts = pts
        self.idx = idx
        self.n = len(pts)
        self.lines = lines
        self.m = len(lines)
        self.Bm = Bm
        self.lid = {frozenset(L): i for i, L in enumerate(lines)}
        self.lines_through = [[] for _ in range(self.n)]
        for li, L in enumerate(lines):
            for p in L:
                self.lines_through[p].append(li)
        self.pairline = {}
        for li, L in enumerate(lines):
            for a, b in itertools.combinations(L, 2):
                self.pairline[(a, b)] = li
                self.pairline[(b, a)] = li

    def coll(self, a, b):
        return self.Bm[a][b] == 0

    def perp(self, x):
        return set([x]) | {y for y in range(self.n) if y != x and self.Bm[x][y] == 0}

    def blocking(self, C):
        C = set(C)
        return all(C.intersection(L) for L in self.lines)

    def histogram(self, C):
        C = set(C)
        h = {}
        for L in self.lines:
            k = len(C.intersection(L))
            h[k] = h.get(k, 0) + 1
        return dict(sorted(h.items()))

    def ncoll(self, C):
        C = set(C)
        return sum(len(C.intersection(L)) * (len(C.intersection(L)) - 1) // 2 for L in self.lines)


def read_board_lines(path):
    with open(path) as f:
        head = f.readline().split()
        n, m = int(head[0]), int(head[1])
        lines = []
        for _ in range(m):
            parts = f.readline().split()
            if not parts:
                break
            lines.append(tuple(sorted(int(x) for x in parts)))
    assert len(lines) == m, (len(lines), m)
    return n, m, lines


def board_geo(n, lines, q):
    g = Geo.__new__(Geo)
    g.q = q
    g.F = None
    g.n = n
    g.lines = lines
    g.m = len(lines)
    g.pts = None
    g.idx = None
    g.Bm = None
    g.lid = {frozenset(L): i for i, L in enumerate(lines)}
    g.lines_through = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            g.lines_through[p].append(li)
    g.pairline = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            g.pairline[(a, b)] = li
            g.pairline[(b, a)] = li
    return g


def line_masks(g):
    out = []
    for L in g.lines:
        m = 0
        for p in L:
            m |= 1 << p
        out.append(m)
    return out


def point_line_masks(g):
    pl = [0] * g.n
    for li, L in enumerate(g.lines):
        for p in L:
            pl[p] |= 1 << li
    return pl


def min_cover(g, cand, forced=(), time_limit=180.0):
    """Exact minimum blocking set inside cand (points), with forced points."""
    return _solve(g, cand, list(range(g.m)), forced, time_limit)


def min_cover_lines(g, cand, line_ids, time_limit=180.0):
    """Exact minimum set of cand-points meeting every line in line_ids."""
    return _solve(g, cand, list(line_ids), (), time_limit)


def _solve(g, cand, line_ids, forced, time_limit):
    cand = sorted(set(cand))
    col = {p: i for i, p in enumerate(cand)}
    rows = []
    for li in line_ids:
        js = [col[p] for p in g.lines[li] if p in col]
        if not js:
            return (None, "infeasible-empty-line-%d" % li, [])
        rows.append(js)
    nv = len(cand)
    A = np.zeros((len(rows), nv))
    for r, js in enumerate(rows):
        for j in js:
            A[r, j] = 1.0
    lo = np.zeros(nv)
    for p in forced:
        if p not in col:
            return (None, "forced-not-in-cand", [])
        lo[col[p]] = 1.0
    res = milp(c=np.ones(nv),
               constraints=LinearConstraint(A, np.ones(len(rows)), np.full(len(rows), np.inf)),
               integrality=np.ones(nv), bounds=Bounds(lo, np.ones(nv)),
               options={"time_limit": time_limit, "presolve": True})
    if res.x is None:
        return (None, "status=%s %s" % (res.status, res.message), [])
    chosen = sorted(p for p in cand if res.x[col[p]] > 0.5)
    return (int(round(res.fun)), "status=%s" % res.status, chosen)


def dp_decompose(g, x, y):
    q = g.q
    L = set(g.lines[g.pairline[(x, y)]])
    U = g.perp(x) - L
    W = g.perp(y) - L
    adj_u = {u: {w for w in W if g.coll(u, w)} for u in U}
    adj_w = {w: set() for w in W}
    for u in U:
        for w in adj_u[u]:
            adj_w[w].add(u)
    seen = set()
    comps = []
    for u0 in sorted(U):
        if u0 in seen:
            continue
        cu, cw = {u0}, set()
        seen.add(u0)
        stack = [u0]
        while stack:
            u = stack.pop()
            for w in adj_u[u]:
                if w not in cw:
                    cw.add(w)
                    for u2 in adj_w[w]:
                        if u2 not in cu:
                            cu.add(u2)
                            seen.add(u2)
                            stack.append(u2)
        comps.append((cu, cw))
    return L, U, W, comps


def equality_sets(g, x, y):
    q = g.q
    L, U, W, comps = dp_decompose(g, x, y)
    Lm = set(L) - {x, y}
    out = []
    for bits in range(1 << q):
        if bits == 0 or bits == (1 << q) - 1:
            continue
        S = set(Lm)
        for t, (cu, cw) in enumerate(comps):
            S |= cu if (bits >> t & 1) else cw
        out.append(S)
    return L, U, W, comps, out
