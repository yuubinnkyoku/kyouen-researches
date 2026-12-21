"""Independent from-scratch construction of the symplectic polar space W(3,7).

Everything here is written directly from the definition; no repository code is
read or imported.

    V   = F_7^4
    B   = x1*y3 - x3*y1 + x2*y4 - x4*y2      (nondegenerate alternating form)
    pts = 1-dimensional subspaces of V                        (400 of them)
    lines = 2-dimensional totally isotropic subspaces of V    (400 of them)

Point representatives are canonical: the first nonzero coordinate equals 1.
"""

Q = 7
FORMULA = "B(x,y) = x1*y3 - x3*y1 + x2*y4 - x4*y2"


# ---------------------------------------------------------------- basic algebra
def canon(v):
    """Canonical representative of the 1-dim subspace F_7 * v, or None for v=0.

    First nonzero coordinate is scaled to 1.
    """
    v = [x % Q for x in v]
    for x in v:
        if x != 0:
            inv = pow(x, Q - 2, Q)  # F_7 is a field, Q prime
            return tuple((c * inv) % Q for c in v)
    return None


def B(u, v):
    """The alternating form, with 1-based formula indices mapped to 0-based:
    x1*y3 - x3*y1 + x2*y4 - x4*y2  ->  u[0]*v[2] - u[2]*v[0] + u[1]*v[3] - u[3]*v[1]."""
    return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % Q


def add(a, b):
    return [(a[i] + b[i]) % Q for i in range(4)]


def smul(s, a):
    return [(s * a[i]) % Q for i in range(4)]


# ------------------------------------------------------------------- the space
def build_points():
    pts = []
    seen = set()
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    v = (a, b, c, d)
                    if v == (0, 0, 0, 0):
                        continue
                    p = canon(v)
                    if p not in seen:
                        seen.add(p)
                        pts.append(p)
    pts.sort()
    return pts


def span_points(u, v):
    """All points of the F_7-span of the two nonzero vectors u, v."""
    inside = set()
    for a in range(Q):
        for b in range(Q):
            if a == 0 and b == 0:
                continue
            w = canon(add(smul(a, u), smul(b, v)))
            if w is not None:
                inside.add(w)
    return frozenset(inside)


def build_geometry():
    pts = build_points()
    pidx = {p: i for i, p in enumerate(pts)}

    # A 2-space <u,v> (u,v independent) is totally isotropic iff B(u,v) = 0,
    # because B is alternating so B(u,u) = B(v,v) = 0 automatically and
    # B(au+bv, cu+dv) = (ad-bc) B(u,v).
    lines = set()
    collinear_pairs = 0
    for i in range(len(pts)):
        u = pts[i]
        for j in range(i + 1, len(pts)):
            v = pts[j]
            if B(u, v) == 0:
                collinear_pairs += 1
                lines.add(span_points(u, v))

    lines = sorted(lines, key=lambda L: sorted(pidx[p] for p in L))
    line_idx = [[pidx[p] for p in sorted(L, key=lambda p: pidx[p])] for L in lines]
    return pts, pidx, line_idx, collinear_pairs


# ------------------------------------------------------------------ validation
def validate(verbose=True):
    pts, pidx, lines, collinear_pairs = build_geometry()
    n = len(pts)
    report = {}
    report["n_points"] = n
    report["n_lines"] = len(lines)

    line_sizes = sorted({len(L) for L in lines})
    report["line_sizes"] = line_sizes

    # lines per point; all lines pairwise distinct; the point set per line is a
    # projective line, so the incidence structure is simple.
    per_point = [0] * n
    for L in lines:
        for p in L:
            per_point[p] += 1
    report["lines_per_point_set"] = sorted(set(per_point))
    report["lines_distinct"] = len(set(tuple(L) for L in lines)) == len(lines)

    # collinearity iff B = 0, checked exhaustively over all unordered pairs.
    coll = [set() for _ in range(n)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    coll[a].add(b)
    mismatches = 0
    for i in range(n):
        for j in range(i + 1, n):
            on_common_line = j in coll[i]
            zero_form = B(pts[i], pts[j]) == 0
            if on_common_line != zero_form:
                mismatches += 1
    report["collinearity_iff_B0_mismatches"] = mismatches
    report["n_pairs_with_B0"] = collinear_pairs
    report["expected_pairs_with_B0"] = n * sorted(set(len(c) for c in coll))[0] // 2
    report["points_collinear_per_point"] = sorted(set(len(c) for c in coll))
    report["per_point_total_other_points"] = n - 1

    # nondegeneracy of B: radical is trivial
    radical = [p for p in pts if all(B(p, x) == 0 for x in pts)]
    report["radical_points"] = radical

    # every pair of distinct points spans a 2-space with 8 or more points; check
    # the "unique line through two collinear points" property (line = span).
    dup = 0
    for L in lines:
        for a_i in range(len(L)):
            for b_i in range(a_i + 1, len(L)):
                if span_points(pts[L[a_i]], pts[L[b_i]]) != frozenset(pts[k] for k in L):
                    dup += 1
    report["pair_span_mismatch"] = dup

    # a point not on a line: does it meet it in 0 or 1 point?  (GQ axioms)
    bad = 0
    worst = 0
    for P in range(n):
        on = set()
        for L in lines:
            if P in L:
                on.update(L)
        if len(on) != 1 + 8 * (Q + 1) - 8:
            pass
        # count how many lines through P meet a given line off P
        for L in lines:
            if P in L:
                continue
            inter = len(set(L) & on)
            worst = max(worst, inter)
            if inter != 1:
                bad += 1
    report["gq_axiom_violations"] = bad
    report["max_common_points_point_vs_disjoint_line"] = worst

    if verbose:
        for k, v in report.items():
            print(f"{k}: {v}")
    return report, (pts, pidx, lines)


if __name__ == "__main__":
    validate()
