"""Independent construction of the generalised quadrangle W(3,3) = GQ(3,3).

Points : the 40 one-dimensional subspaces of F_3^4.
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 3).
Lines  : the 40 totally isotropic 2-dimensional subspaces (4 points each).

This module is written from scratch for the independent K-ladder check; it shares
no code with the other experiment directories.  Everything is verified by
assertions in ``build()`` before any search runs.

Encoding: a point is an integer 0..39 and a set of points is a bit mask of 40 bits.
"""
from __future__ import annotations

import itertools

MOD = 3
N = 40          # number of points
K = 40          # number of lines
LS = 4          # points per line


# ---------------------------------------------------------------- field helpers
def canon(v):
    """Canonical representative of a nonzero 1-space: first nonzero entry is 1."""
    for x in v:
        if x % MOD:
            inv = 1 if x == 1 else 2       # 2 == -1 is its own inverse mod 3
            return tuple((y * inv) % MOD for y in v)
    return None


def bilin(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % MOD


def vadd(x, y):
    return tuple((a + b) % MOD for a, b in zip(x, y))


def smul(c, x):
    return tuple((c * a) % MOD for a in x)


# ---------------------------------------------------------------- the board
def build():
    """Return a dict describing W(3,3); all structural facts are asserted."""
    pts = sorted({canon(v) for v in itertools.product(range(MOD), repeat=4) if any(v)})
    assert len(pts) == N, len(pts)
    pidx = {p: i for i, p in enumerate(pts)}

    # every totally isotropic 2-space arises as the span of two perpendicular points
    lines = set()
    for i, j in itertools.combinations(range(N), 2):
        x, y = pts[i], pts[j]
        if bilin(x, y) != 0:
            continue
        span = frozenset(
            pidx[canon(vadd(smul(a, x), smul(b, y)))]
            for a in range(MOD)
            for b in range(MOD)
            if (a, b) != (0, 0)
        )
        assert len(span) == LS
        lines.add(span)
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == K, len(lines)

    line_pts = [tuple(sorted(L)) for L in lines]
    line_mask = [sum(1 << p for p in L) for L in line_pts]

    lines_of_point = [[] for _ in range(N)]
    for li, L in enumerate(line_pts):
        for p in L:
            lines_of_point[p].append(li)
    lines_of_point = [tuple(v) for v in lines_of_point]

    # ---- structural assertions (independent checks of the model) -----------
    # 1. every line has exactly 4 points, every point lies on exactly 4 lines
    assert all(len(L) == LS for L in line_pts)
    assert all(len(ls) == 4 for ls in lines_of_point)
    assert sum(len(L) for L in line_pts) == 160 == sum(len(ls) for ls in lines_of_point)
    # 2. two points lie on at most one line, and exactly when B(p,q) == 0
    common = {(p, q): set() for p in range(N) for q in range(N) if p != q}
    for li, L in enumerate(line_pts):
        for p, q in itertools.combinations(L, 2):
            common[(p, q)].add(li)
            common[(q, p)].add(li)
    for p in range(N):
        for q in range(N):
            if p == q:
                continue
            assert len(common[(p, q)]) <= 1
            assert bool(common[(p, q)]) == (bilin(pts[p], pts[q]) == 0)
    # 3. any two distinct lines meet in at most one point (GQ axiom via polar space)
    for a, b in itertools.combinations(range(K), 2):
        assert len(set(line_pts[a]) & set(line_pts[b])) <= 1
    # 4. collinearity graph is srg(40,12,2,4); non-collinearity graph is 27-regular
    for p in range(N):
        assert sum(1 for q in range(N) if q != p and bilin(pts[p], pts[q]) == 0) == 12
    for p, q in itertools.combinations(range(N), 2):
        adj = bilin(pts[p], pts[q]) == 0
        lam = sum(1 for r in range(N)
                  if r != p and r != q and bilin(pts[p], pts[r]) == 0 and bilin(pts[q], pts[r]) == 0)
        assert lam == (2 if adj else 4), (p, q, adj, lam)
    # 5. each point's 4 lines cover exactly the 12 collinear partners plus itself
    for p in range(N):
        cover = set()
        for li in lines_of_point[p]:
            cover |= set(line_pts[li])
        assert cover == {p} | {q for q in range(N) if q != p and bilin(pts[p], pts[q]) == 0}
    # 6. the symplectic polarity: perp(point) is a 13-point plane, line <-> line
    for p in range(N):
        perp = {q for q in range(N) if bilin(pts[p], pts[q]) == 0}
        assert len(perp) == 13

    # perp of a point and of an arbitrary projective line (2-space).
    # perp(point) is a 13-point plane; perp(2-space) is again a 4-point projective line.
    perp_point = [frozenset(q for q in range(N) if bilin(pts[p], pts[q]) == 0) for p in range(N)]

    # every 2-dimensional subspace = 4 points {x, y, x+y, x+2y}; there are 130 of them
    proj_lines = set()
    for i, j in itertools.combinations(range(N), 2):
        x, y = pts[i], pts[j]
        proj_lines.add(frozenset(
            pidx[canon(vadd(smul(a, x), smul(b, y)))]
            for a in range(MOD)
            for b in range(MOD)
            if (a, b) != (0, 0)
        ))
    proj_lines = sorted(proj_lines, key=lambda s: sorted(s))
    assert len(proj_lines) == 130, len(proj_lines)
    assert {frozenset(L) for L in line_pts} <= set(proj_lines)

    def perp_of_2space(U):
        a = pts[min(U)]
        b = pts[min(q for q in U if q != min(U))]
        return frozenset(q for q in range(N)
                         if bilin(pts[q], a) == 0 and bilin(pts[q], b) == 0)

    perp_2space = {U: perp_of_2space(U) for U in proj_lines}
    assert all(len(v) == 4 for v in perp_2space.values())
    # the 40 totally isotropic lines are exactly the self-perpendicular 2-spaces
    selfperp = {U for U in proj_lines if perp_2space[U] == U}
    assert selfperp == {frozenset(L) for L in line_pts}, (len(selfperp), len(line_pts))
    # polarity is an involution
    assert all(perp_2space[perp_2space[U]] == U for U in proj_lines)

    return {
        "pts": pts,
        "pidx": pidx,
        "line_pts": line_pts,
        "line_mask": line_mask,
        "lines_of_point": lines_of_point,
        "perp_point": perp_point,
        "proj_lines": proj_lines,
        "perp_2space": perp_2space,
    }


def set_mask(pts_idx):
    m = 0
    for p in pts_idx:
        m |= 1 << p
    return m


def mask_to_list(m):
    return [p for p in range(N) if m >> p & 1]


def line_intersection_profile(mask, line_mask):
    """histogram {k: number of lines meeting the set in exactly k points}."""
    hist = [0] * (LS + 1)
    for lm in line_mask:
        hist[(mask & lm).bit_count()] += 1
    return {k: hist[k] for k in range(LS + 1) if hist[k]}


def max_line_intersection(mask, line_mask):
    return max((mask & lm).bit_count() for lm in line_mask)


if __name__ == "__main__":
    board = build()
    print("points:", N, "lines:", K, "points per line:", LS)
    print("model verified: srg(40,12,2,4) collinearity graph, self-dual polar space")
    print("first line:", board["line_pts"][0], "lines through point 0:", board["lines_of_point"][0])
