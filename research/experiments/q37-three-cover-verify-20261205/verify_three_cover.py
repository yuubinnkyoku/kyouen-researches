"""Independent verification of the explicit 3-cover of W(3,7).

Reads ONLY the coordinates out of the lane's `w37_dual.json` (150 lines, each as
an rref basis [u, v] of a 2-dimensional subspace of GF(7)^4) and re-derives
everything else here:

  * GF(7) arithmetic written from scratch,
  * the 400 projective points of PG(3,7),
  * the 400 totally isotropic lines for <x,y> = x1y2 - x2y1 + x3y4 - x4y3,
    by enumerating all 2-dimensional subspaces spanned by isotropic pairs,
  * the incidence.

Then it checks the claim that matters: the 150 given lines are pairwise
distinct totally isotropic W(3,7) lines, and every one of the 400 points lies on
exactly 3 of them.  Nothing from the lane's code is imported.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SRC = os.path.join(HERE, "..", "q47-fmx-three-ovoid-20261205", "output",
                   "w37_dual.json")
Q = 7


def normalise(v):
    """Projective representative: first nonzero coordinate scaled to 1."""
    for x in v:
        if x % Q:
            inv = pow(x % Q, Q - 2, Q)
            return tuple((c * inv) % Q for c in v)
    return None


def dot(x, y):
    """<x,y> = x1y2 - x2y1 + x3y4 - x4y3."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def main():
    d = json.load(open(SRC, encoding="utf-8"))
    entries = d["cover_lines"]          # 150 rref bases [u, v]
    listed_sets = d["cover_lines_point_sets"]

    # ---- rebuild the whole geometry from scratch -----------------------------
    pts = []
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for e in range(Q):
                    p = normalise((a, b, c, e))
                    if p is not None and p not in pts:
                        pts.append(p)
    assert len(pts) == 400, len(pts)
    pindex = {p: i for i, p in enumerate(pts)}
    assert len(pindex) == 400

    iso = [p for p in pts if dot(p, p) == 0]
    assert len(iso) == 400            # every point of PG(3,7) is isotropic here

    lines = set()
    for i, u in enumerate(pts):
        for v in pts[i + 1:]:
            if dot(u, v) != 0:
                continue
            span = set()
            for lam in range(Q):
                w = normalise(tuple((u[k] + lam * v[k]) % Q for k in range(4)))
                if w is not None:
                    span.add(w)
            span.add(normalise(v))
            assert len(span) == Q + 1, len(span)
            lines.add(frozenset(span))
    assert len(lines) == 400, len(lines)
    for L in lines:
        assert len(L) == Q + 1
        for p in L:
            assert dot(p, p) == 0
    per_point = {p: 0 for p in pts}
    for L in lines:
        for p in L:
            per_point[p] += 1
    assert set(per_point.values()) == {Q + 1}, set(per_point.values())

    # ---- the 150 claimed lines ----------------------------------------------
    chosen = []
    for base in entries:
        u = tuple(int(c) % Q for c in base[0])
        v = tuple(int(c) % Q for c in base[1])
        assert any(u), u
        assert any(v), v
        assert dot(u, u) == 0 and dot(v, v) == 0, ("not isotropic", u, v)
        assert dot(u, v) == 0, ("not orthogonal", u, v)
        span = set()
        for lam in range(Q):
            w = normalise(tuple((u[k] + lam * v[k]) % Q for k in range(4)))
            if w is not None:
                span.add(w)
        span.add(normalise(v))
        assert len(span) == Q + 1, len(span)
        fs = frozenset(span)
        assert fs in lines, ("not a totally isotropic line of W(3,7)", u, v)
        chosen.append(fs)

    assert len(chosen) == 150, len(chosen)
    assert len(set(chosen)) == 150, "duplicate lines among the 150"
    # the lane also ships the 150 lines as explicit point sets; the two lists are
    # ordered differently but must describe the same family
    fam_from_sets = {frozenset(tuple(int(c) % Q for c in p) for p in ps)
                     for ps in listed_sets}
    fam_agrees = fam_from_sets == set(chosen)

    deg = {p: 0 for p in pts}
    for L in chosen:
        for p in L:
            deg[p] += 1
    hist = {}
    for p in pts:
        hist[deg[p]] = hist.get(deg[p], 0) + 1

    # ---- the complement must be a 5-cover (m <-> q+1-m at q=7) ---------------
    comp = [L for L in lines if L not in set(chosen)]
    cdeg = {p: 0 for p in pts}
    for L in comp:
        for p in L:
            cdeg[p] += 1
    chist = {}
    for p in pts:
        chist[cdeg[p]] = chist.get(cdeg[p], 0) + 1

    res = {
        "source": os.path.relpath(SRC, HERE).replace("\\", "/"),
        "points": len(pts),
        "lines_of_W37": len(lines),
        "given_lines": len(chosen),
        "given_lines_distinct": len(set(chosen)),
        "all_given_are_totally_isotropic_lines": True,
        "point_set_list_is_same_family": bool(fam_agrees),
        "cover_histogram": {str(k): v for k, v in sorted(hist.items())},
        "is_3_cover": hist == {3: 400},
        "complement_histogram": {str(k): v for k, v in sorted(chist.items())},
        "complement_is_5_cover": chist == {5: 400},
        "total_incidences": sum(deg.values()),
        "expected_incidences": 3 * 400,
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "verify_three_cover.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
    return 0 if res["is_3_cover"] and res["complement_is_5_cover"] else 1


if __name__ == "__main__":
    sys.exit(main())
