"""Independent verifier for a candidate m-ovoid of W(3,7) = GQ(7,7).

This file does NOT import board.py: the board (points, lines) is rebuilt here
from the bilinear form by a separate code path, then the candidate 0/1 file is
checked against it.

usage: python verify_ovoid.py <sol_file> [--m 2]
prints a JSON report on stdout.
"""
import itertools
import json
import sys

Q = 7


def normalise(v):
    v = [c % Q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def form(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def rebuild():
    """Independent rebuild: points then lines."""
    # points: all nonzero vectors, normalised, deduplicated
    vecs = [v for v in itertools.product(range(Q), repeat=4) if any(v)]
    pset = sorted({normalise(v) for v in vecs})
    assert len(pset) == 400, len(pset)
    pidx = {p: i for i, p in enumerate(pset)}

    # lines: for every point u and every point v with B(u,v)=0, close the span;
    # collect as frozensets (total isotropy re-checked for every pair).
    lines = set()
    for u in pset:
        for v in pset:
            if form(u, v) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = normalise([(a * u[k] + b * v[k]) % Q for k in range(4)])
                    if w is None:
                        continue
                    span.add(pidx[w])
            span = frozenset(span)
            if len(span) != 8:
                continue
            ok = True
            for x, y in itertools.combinations(sorted(span), 2):
                if form(pset[x], pset[y]) != 0:
                    ok = False
                    break
            if ok:
                lines.add(span)
    lines = [sorted(L) for L in lines]
    return pset, lines


def main():
    path = sys.argv[1]
    m = 2
    if "--m" in sys.argv:
        m = int(sys.argv[sys.argv.index("--m") + 1])
    flags = [int(t) for t in open(path).read().split()]
    pts, lines = rebuild()
    assert len(pts) == 400 and len(lines) == 400, (len(pts), len(lines))

    S = [i for i, f in enumerate(flags) if f == 1]
    hist = {}
    for L in lines:
        c = sum(1 for p in L if flags[p] == 1)
        hist[c] = hist.get(c, 0) + 1

    # induced collinearity degree distribution inside S
    Sset = set(S)
    deg = {}
    inside_lines = 0
    for L in lines:
        cnt = sum(1 for p in L if p in Sset)
        if cnt == 8:
            inside_lines += 1
    for p in S:
        d = sum(1 for L in lines if p in L for q in L if q in Sset and q != p)
        deg[d] = deg.get(d, 0) + 1

    report = {
        "sol_file": path,
        "m_expected": m,
        "n_points": len(pts),
        "n_lines": len(lines),
        "size": len(S),
        "size_ok": len(S) == 50 * m,
        "line_histogram": {str(k): v for k, v in sorted(hist.items())},
        "all_lines_have_m": set(hist.keys()) == {m},
        "lines_inside_S": inside_lines,
        "induced_degree_distribution": {str(k): v for k, v in sorted(deg.items())},
        "plane_check": plane_report(pts, flags, planes(pts)),
        "ovoid": S,
    }
    print(json.dumps(report, indent=2))


def planes(pts):
    """The 400 hyperplanes (planes of PG(3,7)) as point-index sets.

    The symplectic polarity p -> p^perp is a bijection points -> planes, so the
    400 planes are exactly {p^perp : p a point}; each has 1+q+q^2 = 57 points.
    """
    out = []
    for p in pts:
        pl = tuple(q for q, r in enumerate(pts) if form(p, r) == 0)
        out.append(pl)
    assert len(out) == 400
    assert all(len(x) == 57 for x in out), sorted({len(x) for x in out})
    assert len({frozenset(x) for x in out}) == 400
    return out


def plane_report(pts, flags, planes_):
    """Hyperplane-intersection histogram, split by whether p in S (pi = p^perp)."""
    Sset = {i for i, f in enumerate(flags) if f == 1}
    inside, outside = {}, {}
    total = 0
    for i, pl in enumerate(planes_):
        c = sum(1 for q in pl if q in Sset)
        total += c
        if i in Sset:
            inside[c] = inside.get(c, 0) + 1
        else:
            outside[c] = outside.get(c, 0) + 1
    return {
        "sum_over_400_planes": total,
        "points_times_57": len(Sset) * 57,
        "identity_holds": total == len(Sset) * 57,
        "histogram_planes_through_S_points": {str(k): v for k, v in sorted(inside.items())},
        "histogram_other_planes": {str(k): v for k, v in sorted(outside.items())},
        "n_planes_through_S_points": sum(inside.values()),
        "n_other_planes": sum(outside.values()),
    }


if __name__ == "__main__":
    main()
