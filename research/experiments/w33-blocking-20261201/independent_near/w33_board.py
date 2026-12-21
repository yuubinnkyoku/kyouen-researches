"""Board construction for W(3,3) (symplectic generalised quadrangle of order 3).

Points : 1-dimensional subspaces of F_3^4, i.e. 40 points.
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 3).
Lines  : totally isotropic 2-dimensional subspaces (4 points each), 40 of them.
A set is line-free iff no line has all four of its points in the set.

Everything is encoded with 40-bit integers:
  point p  <-> bit p
  line  l  <-> bit l
"""
from itertools import combinations

MOD = 3


def canon(v):
    """Canonical representative of a nonzero 1-space: first nonzero entry = 1."""
    for x in v:
        if x % MOD:
            inv = 1 if x == 1 else 2  # 2 = -1 is its own inverse in F_3
            return tuple((y * inv) % MOD for y in v)
    return None


def bilin(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % MOD


def vadd(x, y):
    return tuple((a + b) % MOD for a, b in zip(x, y))


def build():
    # ---- 40 points -------------------------------------------------------
    pts = []
    for a in range(MOD):
        for b in range(MOD):
            for c in range(MOD):
                for d in range(MOD):
                    v = (a, b, c, d)
                    if any(v) and canon(v) == v:
                        pts.append(v)
    assert len(pts) == 40, len(pts)
    pidx = {v: i for i, v in enumerate(pts)}

    # ---- 40 lines (totally isotropic 2-spaces) ---------------------------
    lines = set()
    for i, j in combinations(range(40), 2):
        x, y = pts[i], pts[j]
        if bilin(x, y) != 0:
            continue
        # span(x,y) = {x, y, x+y, x+2y} up to scalars
        quad = {canon(x), canon(y), canon(vadd(x, y)), canon(vadd(x, vadd(y, y)))}
        assert len(quad) == 4
        lines.add(frozenset(pidx[q] for q in quad))
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 40, len(lines)
    assert all(len(L) == 4 for L in lines)

    line_pts = [tuple(sorted(L)) for L in lines]
    line_pt_mask = [sum(1 << p for p in L) for L in line_pts]
    # line index lookup "the line through p and q" (unique when B(p,q)=0)
    pair_line = {}
    for li, L in enumerate(line_pts):
        for a, b in combinations(L, 2):
            pair_line[(a, b)] = li
            pair_line[(b, a)] = li

    point_lines = [[] for _ in range(40)]
    for li, L in enumerate(line_pts):
        for p in L:
            point_lines[p].append(li)
    point_lines = [tuple(v) for v in point_lines]
    cover = [0] * 40  # lines through point p, as a 40-bit mask over lines
    for p, ls in enumerate(point_lines):
        m = 0
        for li in ls:
            m |= 1 << li
        cover[p] = m

    # ---- structural checks ----------------------------------------------
    assert len(set(point_lines)) and all(len(ls) == 4 for ls in point_lines)
    # any two points lie on at most one common line
    for a, b in combinations(range(40), 2):
        common = set(point_lines[a]) & set(point_lines[b])
        assert len(common) <= 1
        on_line = (b in line_pts[next(iter(common))]) if common else False
        assert on_line == (bilin(pts[a], pts[b]) == 0)
    # every line has 4 points, every point 4 lines: 40*4 = 40*4 = 160 incidences
    assert sum(len(L) for L in line_pts) == 160 == sum(len(ls) for ls in point_lines)
    # non-collinearity graph is 27-regular (12 collinear points per point)
    deg = [sum(1 for q in range(40) if q != p and pair_line.get((p, q)) is not None)
           for p in range(40)]
    assert deg == [12] * 40, deg

    return pts, line_pts, line_pt_mask, point_lines, cover, pair_line


if __name__ == "__main__":
    pts, line_pts, line_pt_mask, point_lines, cover, pair_line = build()
    print("points:", len(pts), "lines:", len(line_pts))
    print("first 5 lines:", line_pts[:5])
    print("lines through point 0:", point_lines[0])
    print("all line-free? n/a; structure verified (40 points, 40 lines, 4/4 incidence)")
