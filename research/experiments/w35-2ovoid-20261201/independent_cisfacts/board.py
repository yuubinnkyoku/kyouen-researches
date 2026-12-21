"""Independent construction of W(3,5) = GQ(5,5) (symplectic polar space in PG(3,5)).

Board definition (from the task statement):
  points = 1-dimensional subspaces of F_5^4
  B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5)   [alternating bilinear form]
  lines  = totally isotropic 2-dimensional subspaces of F_5^4, 6 points each.

Everything here is built from the raw field arithmetic; no data from the parent
experiment is imported.
"""
from collections import Counter

P = 5

# canonical representatives: first non-zero coordinate is 1
_INV = {1: 1, 2: 3, 3: 2, 4: 4}  # multiplicative inverses in F_5


def normalize(v):
    """Scale v so that its first non-zero coordinate equals 1 (mod 5)."""
    for i in range(4):
        if v[i] % P:
            c = _INV[v[i] % P]
            return tuple((c * v[k]) % P for k in range(4))
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


def enumerate_points():
    pts = set()
    for a in range(P):
        for b in range(P):
            for c in range(P):
                for d in range(P):
                    v = (a, b, c, d)
                    if any(v):
                        pts.add(normalize(v))
    return sorted(pts)


def build_board():
    """Return dict with points (list of tuples), index, lines (list of point-index sets),
    line index, incidences."""
    pts = enumerate_points()
    idx = {p: i for i, p in enumerate(pts)}
    v = len(pts)

    # all 2-dimensional subspaces, kept iff totally isotropic; dedupe via frozensets
    lines = {}
    for i in range(v):
        pi = pts[i]
        for j in range(i + 1, v):
            pj = pts[j]
            if bform(pi, pj) != 0:
                continue
            span = set()
            for a in range(P):
                for b in range(P):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * pi[k] + b * pj[k]) % P for k in range(4))
                    span.add(idx[normalize(w)])
            # total isotropy: every pair in the span must be orthogonal
            ok = True
            sl = sorted(span)
            for s in range(len(sl)):
                for t in range(s + 1, len(sl)):
                    if bform(pts[sl[s]], pts[sl[t]]) != 0:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                lines[frozenset(span)] = True

    line_list = sorted(lines.keys(), key=lambda s: sorted(s))
    return {"points": pts, "index": idx, "lines": line_list, "v": v, "b": len(line_list)}


def adjacency(board):
    v = board["v"]
    A = [[0] * v for _ in range(v)]
    for line in board["lines"]:
        line = sorted(line)
        for a in range(len(line)):
            for bb in range(a + 1, len(line)):
                A[line[a]][line[bb]] = 1
                A[line[bb]][line[a]] = 1
    return A


def incidence(board):
    v, b = board["v"], board["b"]
    N = [[0] * b for _ in range(v)]
    for li, line in enumerate(board["lines"]):
        for p in line:
            N[p][li] = 1
    return N


def verify_board(board):
    """All structural checks demanded by the task."""
    v, b = board["v"], board["b"]
    lines = board["lines"]
    checks = {}
    checks["v_156"] = (v == 156)
    checks["b_156"] = (b == 156)
    checks["all_lines_size_6"] = all(len(L) == 6 for L in lines)
    # r = number of lines through each point
    through = Counter()
    for L in lines:
        for p in L:
            through[p] += 1
    checks["r_6"] = all(through[p] == 6 for p in range(v))
    # any two distinct points on at most one line
    pair_count = Counter()
    for L in lines:
        sl = sorted(L)
        for i in range(6):
            for j in range(i + 1, 6):
                pair_count[(sl[i], sl[j])] += 1
    checks["pairs_at_most_one_line"] = all(c == 1 for c in pair_count.values())
    checks["num_collinear_pairs"] = len(pair_count)
    checks["num_all_pairs"] = v * (v - 1) // 2
    checks["total_incidences_936"] = sum(len(L) for L in lines) == 936
    # every point lies on a line, and point set is covered
    checks["points_covered"] = len(through) == v
    # a GQ(5,5) has k = 6 points per line, r = 6 lines per point, v = b = 156
    return checks
