"""Exact construction / verification of the polar space W(3,7) board.

Points : 1-dimensional subspaces of F_7^4, represented by the canonical vector
         whose first non-zero coordinate is 1  (400 points).
Form   : B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 7)  -- non-degenerate
         alternating bilinear form.
Lines  : totally isotropic 2-dimensional subspaces, i.e. spans <u,v> with
         B(u,v) = 0  (each contains 8 points).
Planes : hyperplanes (3-dimensional subspaces), i.e. kernels of non-zero
         linear functionals (400 planes, 57 points each).

The module is deliberately written from the raw definitions (no reliance on an
external polar-space library) so that the board can be rebuilt and re-checked
independently.
"""

from itertools import product

P = 7
_INV = {c: pow(c, P - 2, P) for c in range(1, P)}


def canon(v):
    """Canonical representative of the 1-dim subspace spanned by v != 0."""
    for c in v:
        if c % P:
            f = _INV[int(c) % P]
            return tuple((int(x) * f) % P for x in v)
    raise ValueError("zero vector has no canonical representative")


def B(u, v):
    """Symplectic form B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 over F_7."""
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def build_points():
    pts, seen = [], set()
    for v in product(range(P), repeat=4):
        if not any(v):
            continue
        c = canon(v)
        if c in seen:
            continue
        seen.add(c)
        pts.append(c)
    return pts


def build_board():
    """Return (points, lines, index) with lines sorted lists of point indices."""
    points = build_points()
    index = {p: i for i, p in enumerate(points)}
    n = len(points)
    line_map = {}
    for i in range(n):
        u = points[i]
        for j in range(i + 1, n):
            v = points[j]
            if B(u, v) != 0:
                continue
            members = set()
            for a in range(P):
                for b in range(P):
                    if a == 0 and b == 0:
                        continue
                    w = ((a * u[0] + b * v[0]) % P, (a * u[1] + b * v[1]) % P,
                         (a * u[2] + b * v[2]) % P, (a * u[3] + b * v[3]) % P)
                    members.add(index[canon(w)])
            if len(members) != 8:
                raise AssertionError("span of isotropic pair does not have 8 points")
            key = frozenset(members)
            if key not in line_map:
                line_map[key] = len(line_map)
    lines = [None] * len(line_map)
    for key, li in line_map.items():
        lines[li] = sorted(key)
    lines.sort()
    return points, lines, index


def build_planes(points):
    """All hyperplanes as frozensets of point indices (kernel of functional f)."""
    funcs, seen = [], set()
    for f in product(range(P), repeat=4):
        if not any(f):
            continue
        c = canon(f)
        if c in seen:
            continue
        seen.add(c)
        funcs.append(c)
    planes = []
    for f in funcs:
        H = frozenset(i for i, p in enumerate(points)
                      if (f[0] * p[0] + f[1] * p[1] + f[2] * p[2] + f[3] * p[3]) % P == 0)
        planes.append(H)
    return planes


def point_lines_matrix(lines, n):
    """inc[p] = list of line ids through point p."""
    inc = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            inc[p].append(li)
    return inc


def verify_board(points, lines, planes, verbose=True):
    """Full structural verification from the definitions.  Returns a dict."""
    from collections import Counter
    n, m = len(points), len(lines)
    out = {}
    out["n_points"] = n
    out["n_lines"] = m
    out["n_planes"] = len(planes)
    out["line_size_ok"] = (m == 400 and n == 400 and all(len(L) == 8 for L in lines))
    out["lines_unique"] = len({tuple(L) for L in lines}) == m
    inc = point_lines_matrix(lines, n)
    out["lines_per_point"] = 8
    out["lines_per_point_ok"] = all(len(x) == 8 for x in inc)
    out["planes_ok"] = (len({tuple(sorted(H)) for H in planes}) == 400
                        and all(len(H) == 57 for H in planes))
    # every listed line is a genuine totally isotropic 2-space of 8 points
    iso_ok = True
    span_ok = True
    for L in lines:
        vs = [points[i] for i in L]
        for a in range(8):
            for b in range(a):
                if B(vs[a], vs[b]) != 0:
                    iso_ok = False
        # the 8 points span a 2-dim space: pick two independent vectors
        u = vs[0]
        v = next((w for w in vs[1:] if canon(tuple((w[k] - u[k]) % P for k in range(4))) is not None), None)
        # rank check over F_7 via cross products / linear algebra
        def rank2(ws):
            # rank of the 8 vectors as 1-dim points == 2
            base = ws[0]
            for w in ws[1:]:
                if w != base:
                    # check all are in span(base,w)
                    for x in ws:
                        # brute force 49 possibilities is fine for a check
                        ok = any(((a * base[0] + b * w[0]) % P, (a * base[1] + b * w[1]) % P,
                                  (a * base[2] + b * w[2]) % P, (a * base[3] + b * w[3]) % P) == x
                                 for a in range(P) for b in range(P))
                        if not ok:
                            return False
                    return True
            return False
        if not rank2(vs):
            span_ok = False
    out["lines_isotropic"] = iso_ok
    out["lines_are_2spaces"] = span_ok
    # completeness: every isotropic pair of distinct points lies on exactly one line
    pair_count = 0
    pair_on_line = Counter()
    for L in lines:
        for a in range(8):
            for b in range(a):
                pair_on_line[(L[b], L[a])] += 1
                pair_count += 1
    iso_pairs = 0
    bad = 0
    for i in range(n):
        u = points[i]
        for j in range(i + 1, n):
            if B(u, points[j]) == 0:
                iso_pairs += 1
                if pair_on_line[(i, j)] != 1:
                    bad += 1
    out["isotropic_pairs"] = iso_pairs
    out["pair_count_matches"] = (iso_pairs == 11200 and pair_count == 11200)
    out["every_isotropic_pair_on_exactly_one_line"] = (bad == 0 and pair_count == iso_pairs)
    out["every_line_pair_isotropic"] = all(B(points[L[a]], points[L[b]]) == 0
                                           for L in lines for a in range(8) for b in range(a))
    # plane structure: each plane = p^perp for a unique point p and contains the 8
    # lines through p (all lines of the polar space inside it).
    plane_ok = True
    radicals = []
    for H in planes:
        # radical = common intersection of all lines contained in H
        Hs = set(H)
        inside = [set(L) for L in lines if set(L) <= Hs]
        if len(inside) != 8:
            plane_ok = False
            radicals.append(None)
            continue
        common = set.intersection(*inside)
        if len(common) != 1:
            plane_ok = False
            radicals.append(None)
            continue
        radicals.append(next(iter(common)))
    out["plane_has_8_lines_meeting_in_radical"] = plane_ok
    out["radicals_bijective"] = bool(plane_ok and len(set(radicals)) == 400)
    out["ok"] = all(bool(out[k]) for k in (
        "line_size_ok", "lines_unique", "lines_per_point_ok", "planes_ok",
        "lines_isotropic", "lines_are_2spaces", "pair_count_matches",
        "every_isotropic_pair_on_exactly_one_line", "every_line_pair_isotropic",
        "plane_has_8_lines_meeting_in_radical", "radicals_bijective"))
    if verbose:
        print("BOARD VERIFICATION")
        for k, v in out.items():
            print(f"  {k}: {v}")
    return out


def plane_histogram(planes, ovoid):
    """Histogram of |plane cap ovoid| over all 400 planes, as a dict int->count."""
    from collections import Counter
    O = set(ovoid)
    return dict(sorted(Counter(len(H & O) for H in planes).items()))


def verify_ovoid(points, lines, planes, ovoid):
    """Exact verification that `ovoid` is a 3-ovoid of W(3,7)."""
    O = sorted(set(ovoid))
    out = {"size": len(O), "size_ok": len(O) == 150}
    sums = [sum(1 for p in L if p in set(O)) for L in lines]
    out["line_sums_all_3"] = all(s == 3 for s in sums)
    out["line_sum_histogram"] = dict(sorted(__import__("collections").Counter(sums).items()))
    out["distinct_indices"] = len(O) == len(ovoid)
    hist = plane_histogram(planes, O)
    out["plane_histogram"] = hist
    out["plane_histogram_ok"] = (hist.get(17, 0) == 150 and hist.get(24, 0) == 250
                                 and len(hist) == 2)
    out["ok"] = out["size_ok"] and out["line_sums_all_3"] and out["plane_histogram_ok"]
    return out


if __name__ == "__main__":
    import time
    t0 = time.time()
    pts, lns, idx = build_board()
    t1 = time.time()
    planes = build_planes(pts)
    t2 = time.time()
    res = verify_board(pts, lns, planes)
    t3 = time.time()
    print(f"build {t1-t0:.2f}s planes {t2-t1:.2f}s verify {t3-t2:.2f}s")
    print("index of (1,0,0,0):", idx[(1, 0, 0, 0)])
    print("index of (0,0,0,1):", idx[(0, 0, 0, 1)])
