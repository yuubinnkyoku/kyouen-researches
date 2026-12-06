"""W(3,q) and its dual quadrangle Q(4,q), built from one incidence table.

Points of W(3,q) are the projective points of PG(3,q); the line through two
orthogonal points is totally isotropic.  The polar form used here is

    <x,y> = x0 y1 - x1 y0 + x2 y3 - x3 y2   (mod q),

which is alternating and nondegenerate, so the geometry is W(3,q).

The dual quadrangle Q(4,q) is, by the Klein correspondence, the point-line
dual of W(3,q): its points are the lines of W(3,q) and its lines are the
stars at points of W(3,q).  Two points of Q(4,q) are collinear exactly when
the two lines of W(3,q) meet.  This lets both point graphs be built from the
same table, which is what the cospectral comparison needs.

Nothing is imported from other experiments.
"""

import numpy as np


def _canon(q, v):
    """Normalise a projective vector: first nonzero entry becomes 1."""
    for x in v:
        x %= q
        if x:
            inv = pow(x, q - 2, q) if q > 2 else 1
            return tuple((y * inv) % q for y in v)
    raise ValueError("zero vector")


def build(q):
    """Return the incidence data of W(3,q) and of its dual quadrangle."""
    pts = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if a or b or c or d:
                        t = _canon(q, (a, b, c, d))
                        if t not in seen:
                            seen.add(t)
                            pts.append(t)
    pts.sort()
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    X = np.array(pts, dtype=np.int64)

    F = (
        np.outer(X[:, 0], X[:, 1])
        - np.outer(X[:, 1], X[:, 0])
        + np.outer(X[:, 2], X[:, 3])
        - np.outer(X[:, 3], X[:, 2])
    ) % q
    col = F == 0
    np.fill_diagonal(col, False)

    spans = {}
    for i in range(n):
        for j in range(i + 1, n):
            if not col[i, j]:
                continue
            s = {i, j}
            for t in range(q):
                s.add(idx[_canon(q, tuple((pts[i][k] + t * pts[j][k]) % q for k in range(4)))])
            spans[frozenset(s)] = None
    line_sets = [frozenset(s) for s in sorted(spans, key=lambda s: tuple(sorted(s)))]
    nlines = len(line_sets)

    line_points = [tuple(sorted(s)) for s in line_sets]
    line_masks = []
    for L in line_points:
        m = 0
        for p in L:
            m |= 1 << p
        line_masks.append(m)

    # dual adjacency: two lines of W are adjacent in Q iff they meet
    LM = np.array(line_masks, dtype=object)
    dual = np.zeros((nlines, nlines), dtype=bool)
    for i in range(nlines):
        dual[i] = np.array([bool(LM[i] & LM[j]) for j in range(nlines)])
    np.fill_diagonal(dual, False)

    return {
        "q": q,
        "points": pts,
        "n": n,
        "form": F,
        "col": col,
        "line_points": line_points,
        "line_masks": line_masks,
        "nlines": nlines,
        "dual": dual,
    }


def verify(g, verbose=True):
    """Check every structural assertion the later steps rely on."""
    q, n, nl = g["q"], g["n"], g["nlines"]
    out = {}

    out["points"] = n
    out["lines"] = nl
    out["expected_points"] = (q * q + 1) * (q + 1)
    out["expected_lines"] = (q * q + 1) * (q + 1)
    out["points_ok"] = n == (q * q + 1) * (q + 1)
    out["lines_ok"] = nl == (q * q + 1) * (q + 1)

    out["line_sizes"] = sorted({len(L) for L in g["line_points"]})
    out["line_sizes_ok"] = out["line_sizes"] == [q + 1]

    per_point = np.zeros(n, dtype=np.int64)
    for L in g["line_points"]:
        for p in L:
            per_point[p] += 1
    out["lines_per_point"] = sorted(set(per_point.tolist()))
    out["lines_per_point_ok"] = out["lines_per_point"] == [q + 1]
    out["incidences"] = int(per_point.sum())
    out["incidences_ok"] = out["incidences"] == nl * (q + 1)

    # on every line all pairs are orthogonal
    F = g["form"]
    bad = 0
    for L in g["line_points"]:
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                if F[L[a], L[b]] % q:
                    bad += 1
    out["nonorthogonal_pairs_on_lines"] = bad
    out["lines_isotropic_ok"] = bad == 0

    # conversely orthogonal pairs span one of the enumerated lines
    bad2 = 0
    for i in range(n):
        for j in range(i + 1, n):
            if F[i, j] % q == 0:
                if not any(i in L and j in L for L in g["line_points"]):
                    bad2 += 1
    out["orthogonal_pairs_off_lines"] = bad2
    out["perpendicular_is_collinear_ok"] = bad2 == 0

    # every line is maximal totally isotropic: L^perp = L
    bad3 = 0
    for L in g["line_points"][:40]:
        ok = True
        for k in range(n):
            if k in L:
                continue
            if all(F[k, p] % q == 0 for p in L):
                ok = False
                break
        if not ok:
            bad3 += 1
    out["nonmaximal_lines_sampled"] = bad3
    out["lines_maximal_ok"] = bad3 == 0

    # polar lemma: x^perp minus x splits over the q+1 lines through x
    out["points_on_xperp"] = int((F[0] % q == 0).sum())
    out["points_on_xperp_ok"] = out["points_on_xperp"] == 1 + (q + 1) * q

    # the two point graphs are both SRG((q+1)(q^2+1), q(q+1), q-1, q+1)
    out["srg_local"] = {
        "W": _srg_check(g["col"], q),
        "Q": _srg_check(g["dual"], q),
    }
    out["both_srg_ok"] = all(v["ok"] for v in out["srg_local"].values())

    # the two families of lines of Q are the stars at points of W: q+1 per
    # point of Q.  (g["dual"] is the dual *point graph*, so its degree is
    # q(q+1), not q+1.)
    out["dual_point_graph_degree"] = sorted(set(g["dual"].sum(axis=1).tolist()))
    out["dual_point_graph_degree_ok"] = out["dual_point_graph_degree"] == [q * (q + 1)]

    if verbose:
        for k, v in out.items():
            print(f"  {k}: {v}")
    return out


def _srg_check(A, q):
    n = A.shape[0]
    deg = A.sum(axis=1)
    k = q * (q + 1)
    lam = np.zeros(n, dtype=np.int64)
    mu = np.zeros(n, dtype=np.int64)
    A2 = A.astype(np.int64) @ A.astype(np.int64)
    for i in range(n):
        nbr = np.flatnonzero(A[i])
        for j in nbr:
            lam[i] = A2[i, j]
            break
        for j in range(n):
            if j != i and not A[i, j]:
                mu[i] = A2[i, j]
                break
    return {
        "n": n,
        "degree": sorted(set(deg.tolist())),
        "lambda": sorted(set(lam.tolist())),
        "mu": sorted(set(mu.tolist())),
        "ok": sorted(set(deg.tolist())) == [k]
        and sorted(set(lam.tolist())) == [q - 1]
        and sorted(set(mu.tolist())) == [q + 1],
    }


if __name__ == "__main__":
    for qq in (3, 5, 7):
        print(f"q = {qq}")
        verify(build(qq))
