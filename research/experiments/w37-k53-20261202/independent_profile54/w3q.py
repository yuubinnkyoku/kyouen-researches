"""W(3,q) board construction, load profiles, moment identity, symmetry checks.

Board = symplectic polar space W(3,q): points = canonical nonzero vectors of F_q^4,
lines = totally isotropic 2-spaces (q+1 points), form B(x,y) = x0y1-x1y0+x2y3-x3y2.
"""
import itertools
import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]


# ---------------------------------------------------------------- board
def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def build_board(q):
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)

    def bform(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if bform(pts[i], pts[j]) % q:
                continue
            span = set()
            for a, b in itertools.product(range(q), repeat=2):
                if (a, b) == (0, 0):
                    continue
                span.add(idx[canon(tuple((a * pts[i][k] + b * pts[j][k]) % q
                                        for k in range(4)), q)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    return pts, sorted(lines)


class Board:
    def __init__(self, q, points, lines):
        self.q = q
        self.points = points
        self.lines = lines
        self.n = len(points)
        self.nl = len(lines)
        self.lines_of = [[] for _ in range(self.n)]
        for li, L in enumerate(lines):
            for p in L:
                self.lines_of[p].append(li)
        self.line_of_pair = {}
        for li, L in enumerate(lines):
            for a in L:
                for b in L:
                    if a < b:
                        self.line_of_pair[(a, b)] = li

    def loads(self, C):
        ld = [0] * self.nl
        for p in C:
            for li in self.lines_of[p]:
                ld[li] += 1
        return ld

    def is_blocking(self, C):
        ld = self.loads(C)
        return min(ld) >= 1, ld

    def profile_of(self, C):
        ld = self.loads(C)
        prof = {}
        for x in ld:
            prof[x] = prof.get(x, 0) + 1
        return dict(sorted(prof.items()))

    def excess(self, C):
        return sum(x - 1 for x in self.loads(C))

    def E(self, C):
        return sum(comb(x, 2) for x in self.loads(C))

    def collinear(self, a, b):
        return (min(a, b), max(a, b)) in self.line_of_pair

    def nbrs(self, p):
        return [q for q in range(self.n) if q != p and (min(p, q), max(p, q)) in self.line_of_pair]


_CACHE = {}


def get_board(q):
    if q in _CACHE:
        return _CACHE[q]
    pts, lines = build_board(q)
    b = Board(q, pts, lines)
    _CACHE[q] = b
    return b


def load_w37_txt(path=None):
    """Load the reference board, return (n, nl, [line tuples])."""
    path = path or (REPO / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")
    with open(path) as f:
        n, nl = map(int, f.readline().split())
        lines = [tuple(map(int, f.readline().split())) for _ in range(nl)]
    return n, nl, lines


# ---------------------------------------------------------------- moment identity
def moment_T(q, K, E):
    """T = sum_u C(e(u),2) predicted by the moment identity (K1514)."""
    v = q ** 3 + q ** 2 + q + 1
    X = (q + 1) * K - v
    return (q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K) - (q + 1) ** 2 * X + 2 * q * E


def moment_bounds(q, K):
    """Rigorous [E_min, E_max] from T >= 0 and T <= ((q+1)X^2-(q+1)X)/2.

    T = 0 at the lower endpoint; the upper endpoint uses e(u) <= X for all u,
    hence sum e(u)^2 <= (max e) * sum e = X * (q+1)X.
    """
    v = q ** 3 + q ** 2 + q + 1
    X = (q + 1) * K - v
    # T = A + 2q E  with A = (q+1)C(K,2) - C(q+1,2)(v-K) - (q+1)^2 X
    A = (q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K) - (q + 1) ** 2 * X
    # T >= 0  =>  E >= -A/(2q)
    e_min = -(-(-A) // (2 * q))  # placeholder, fixed below
    import math
    e_min = math.ceil(-A / (2 * q))
    t_max = ((q + 1) * X * X - (q + 1) * X) // 2
    import math
    e_max = math.floor((t_max - A) / (2 * q))
    return X, e_min, e_max


def cap_bound(q, K):
    """|C cap L| <= K - q^2  (spread through L: 50 lines, K-q^2 others need a point)."""
    return K - q ** 2


def enumerate_profiles(q, K, verbose=True):
    """All (t_2,...,t_cap) with sum (j-1) t_j = X and E in [E_min, E_max]."""
    v = q ** 3 + q ** 2 + q + 1
    X, e_min, e_max = moment_bounds(q, K)
    cap = cap_bound(q, K)
    out = []
    # t[j] for j=2..cap
    js = list(range(2, cap + 1))
    def rec(i, rem, acc):
        if i == len(js):
            if rem != 0:          # exact excess sum required
                return
            t = {j: acc.get(j, 0) for j in js}
            nh = sum(t.values())
            if nh > v:
                return
            E = sum(comb(j, 2) * t[j] for j in js)
            if not (e_min <= E <= e_max):
                return
            t[1] = v - nh
            out.append((dict(sorted(t.items())), E))
            return
        j = js[i]
        w = j - 1
        for m in range(rem // w + 1):
            acc[j] = m
            rec(i + 1, rem - m * w, acc)
        acc.pop(j, None)
    rec(0, X, {})
    out.sort(key=lambda z: (-max(k for k in z[0] if z[0][k] > 0), z[1]))
    if verbose:
        print(f"q={q} K={K}: X={X} cap={cap} E in [{e_min},{e_max}] -> {len(out)} profiles")
    return out, X, (e_min, e_max), cap


# ---------------------------------------------------------------- group / symmetry
def transvections(q):
    """Permutations of the point set induced by x -> x + a*B(x,u)*u (u isotropic)."""
    b = get_board(q)
    pts = b.points
    idx = {p: i for i, p in enumerate(pts)}
    iso = [p for p in pts]  # every point is isotropic for a symplectic form
    perms = []
    for u in iso:
        for a in range(1, q):
            perm = []
            for x in pts:
                B = (x[0] * u[1] - x[1] * u[0] + x[2] * u[3] - x[3] * u[2]) % q
                y = tuple((x[k] + a * B * u[k]) % q for k in range(4))
                perm.append(idx[canon(y, q)])
            perms.append(tuple(perm))
    return perms


def orbit_check(q, verbose=True):
    """Verify: (a) transitivity on points, (b) transitivity on lines,
    (c) transitivity on ordered collinear pairs.  BFS under the transvection group."""
    b = get_board(q)
    perms = transvections(q)
    # points
    seen = {0}
    frontier = [0]
    while frontier:
        nf = []
        for p in frontier:
            for g in perms:
                r = g[p]
                if r not in seen:
                    seen.add(r)
                    nf.append(r)
        frontier = nf
    pts_ok = len(seen) == b.n
    # lines
    lof = {frozenset(L): i for i, L in enumerate(b.lines)}
    seenl = {0}
    frontl = [0]
    while frontl:
        nf = []
        for li in frontl:
            for g in perms:
                img = frozenset(g[p] for p in b.lines[li])
                r = lof[img]
                if r not in seenl:
                    seenl.add(r)
                    nf.append(r)
        frontl = nf
    lines_ok = len(seenl) == b.nl
    # ordered collinear pairs
    gen = []
    n = b.n
    for g in perms:
        gen.append(g)
    start = (b.lines[0][0], b.lines[0][1])
    seenp = {start}
    frontp = [start]
    while frontp:
        nf = []
        for (a, c) in frontp:
            for g in gen:
                r = (g[a], g[c])
                if r[0] == r[1]:
                    continue
                if r[0] > r[1]:
                    r = (r[1], r[0])
                if r not in seenp:
                    seenp.add(r)
                    nf.append(r)
        frontp = nf
    target = sum(1 for (a, c) in b.line_of_pair)
    pairs_ok = len(seenp) == target
    if verbose:
        print(f"q={q}: point-transitive={pts_ok} ({len(seen)}/{b.n}), "
              f"line-transitive={lines_ok} ({len(seenl)}/{b.nl}), "
              f"collinear-pair-transitive={pairs_ok} ({len(seenp)}/{target})")
    return pts_ok, lines_ok, pairs_ok


def find_spread(q, seed=0):
    """Exact cover of the point set by lines (one spread), via DFS."""
    import random
    b = get_board(q)
    rng = random.Random(seed)
    order = list(range(b.n))
    rng.shuffle(order)
    cover = [None] * b.n
    used = [False] * b.nl
    chosen = []

    def rec():
        # pick the uncovered point with fewest available lines
        best, bestopts = None, None
        for p in order:
            if cover[p] is not None:
                continue
            opts = [li for li in b.lines_of[p] if not used[li]]
            if best is None or len(opts) < len(bestopts):
                best, bestopts = p, opts
                if len(opts) <= 1:
                    break
        if best is None:
            return True
        for li in bestopts:
            chosen.append(li)
            used[li] = True
            covered = [p for p in b.lines[li] if cover[p] is None]
            for p in b.lines[li]:
                cover[p] = li
            if rec():
                return True
            for p in covered:
                cover[p] = None
            used[li] = False
            chosen.pop()
        return False

    ok = rec()
    return (list(chosen), cover) if ok else (None, None)


# ---------------------------------------------------------------- misc
def set_from_str(s):
    return sorted(int(t) for t in s.replace(",", " ").split())


if __name__ == "__main__":
    b7 = get_board(7)
    print("q=7 points", b7.n, "lines", b7.nl)
    n, nl, lines = load_w37_txt()
    print("reference board:", n, nl)
    same = (n == b7.n and nl == b7.nl and [tuple(L) for L in lines] == [tuple(L) for L in b7.lines])
    print("board identical to w37_board.txt:", same)
    b5 = get_board(5)
    print("q=5 points", b5.n, "lines", b5.nl)
    print("degrees q=7:", sorted({len(x) for x in b7.lines_of}))
    print("degrees q=5:", sorted({len(x) for x in b5.lines_of}))
    for q in (5, 7):
        orbit_check(q)
    sp, cov = find_spread(7)
    print("spread q=7 found:", sp is not None, "size", len(sp) if sp else 0)
    if sp:
        cover_ok = len(set(p for li in sp for p in get_board(7).lines[li])) == 400
        print("spread covers all points:", cover_ok)
        ld = get_board(7).loads(set(p for li in sp for p in get_board(7).lines[li]))
        print("spread point-set load histogram:", {x: ld.count(x) for x in set(ld)})
