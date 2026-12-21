"""From-scratch model of W(3,7) (written for this lane; no other lane's code imported).

Conventions
-----------
* field F_7, vectors are 4-tuples over F_7.
* alternating form   B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 7)
  (so B is alternating: B(x,x)=0, and non-degenerate: matrix J = [[0,1,0,0],
  [-1,0,0,0],[0,0,0,1],[0,0,-1,0]]).
* POINTS: the 1-dimensional subspaces of F_7^4, each written as its unique
  representative whose first non-zero coordinate is 1, and the 400 of them are
  sorted lexicographically -> point index 0..399.  This is *the* ordering used by
  the stored 2-ovoid we have to verify, so the indexes below are comparable with
  it.  (We do not import anything; we only reproduce the documented ordering.)
* LINES: the 2-dimensional subspaces that are totally isotropic, i.e. B|_U == 0.
  For an alternating form every 1-space is isotropic, so W(3,7) has 400 points;
  the totally isotropic 2-spaces number (q^2+1)(q+1) = 400.

Everything here is plain integer arithmetic; no library beyond itertools.
"""

Q = 7

def mod7(x):
    return x % 7


def norm(v):
    """Normalise a non-zero vector over F_7 so that its first non-zero coord is 1."""
    for c in v:
        if c % 7:
            inv = pow(c % 7, -1, 7)
            return tuple((x * inv) % 7 for x in v)
    raise ValueError("zero vector")


def B(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % 7


def build_points():
    pts = []
    for a in range(7):
        for b in range(7):
            for c in range(7):
                for d in range(7):
                    v = (a, b, c, d)
                    if not any(v):
                        continue
                    if norm(v) != v:
                        continue
                    pts.append(v)
    pts.sort()
    return pts


def build_lines(points):
    """All totally isotropic 2-spaces, each as the sorted tuple of its 8 point indexes."""
    idx = {p: i for i, p in enumerate(points)}
    seen = {}
    n = len(points)
    for i in range(n):
        x = points[i]
        for j in range(i + 1, n):
            y = points[j]
            if B(x, y) != 0:
                continue
            # span(x,y): all normalised combinations a*x + b*y, (a,b) != (0,0)
            span = set()
            for a in range(7):
                for b in range(7):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a*x[k] + b*y[k]) % 7 for k in range(4))
                    span.add(norm(v))
            key = tuple(sorted(idx[v] for v in span))
            seen[key] = True
    lines = sorted(seen)
    return lines


class Design37:
    def __init__(self):
        self.points = build_points()
        self.lines = build_lines(self.points)
        self.point_lines = [[] for _ in self.points]
        for li, L in enumerate(self.lines):
            for p in L:
                self.point_lines[p].append(li)
        # masks
        self.line_masks = [sum(1 << p for p in L) for L in self.lines]
        self.point_masks = [1 << p for p in range(len(self.points))]

    # ---- basic predicate -------------------------------------------------
    def line_histogram(self, S):
        """histogram of |S cap L| over all 400 isotropic lines; S is an iterable of indexes."""
        cnt = {}
        for L in self.lines:
            c = 0
            for p in L:
                if p in S:
                    c += 1
            cnt[c] = cnt.get(c, 0) + 1
        return cnt

    def line_histogram_mask(self, mask):
        cnt = {}
        for lm in self.line_masks:
            c = bin(lm & mask).count("1")
            cnt[c] = cnt.get(c, 0) + 1
        return cnt

    def is_m_ovoid(self, S, m):
        S = set(S)
        if len(S) != 50 * m:
            return False, {"size": len(S)}
        h = self.line_histogram(S)
        return h == {m: 400}, {"size": len(S), "hist": h}

    def parameters(self):
        pts, lines = self.points, self.lines
        pl = [len(self.point_lines[i]) for i in range(len(pts))]
        pairs = set()
        multi = 0
        for L in lines:
            for a in range(len(L)):
                for b in range(a + 1, len(L)):
                    key = (L[a], L[b])
                    if key in pairs:
                        multi += 1
                    pairs.add(key)
        return {
            "q": Q,
            "points": len(pts),
            "lines": len(lines),
            "points_per_line": sorted({len(L) for L in lines}),
            "lines_per_point": sorted(set(pl)),
            "total_incidences": sum(len(L) for L in lines),
            "collinear_pairs": len(pairs),
            "pairs_on_two_lines": multi,
            "expected_collinear_pairs": len(pts) * (Q + 1) * Q // 2,
            "expected_points": (Q + 1) * (Q * Q + 1),
            "expected_lines": (Q + 1) * (Q * Q + 1),
            "all_points_isotropic": all(B(p, p) == 0 for p in pts),
            "each_line_totally_isotropic": all(B(pts[a], pts[b]) == 0 for L in lines for a in L for b in L),
        }


if __name__ == "__main__":
    D = Design37()
    import json
    print(json.dumps(D.parameters(), indent=1))
