"""Validate the orbit-count aggregation against the published 3-cover of W(3,7).

K1692 carries explicit coordinates for the dual of the FMX 3-ovoid of Q(4,7): a set
of 150 totally isotropic lines of W(3,7) with exactly 3 through every point.  That
object is *not* Singer invariant (K1697), so it is the ideal test: a real solution
that is not an orbit union must still satisfy the aggregate system

        sum_k N[k][j] c_k = 25 m        for every point orbit j,

with m = 3, where c_k = |S intersect line orbit k|.  Nothing in this script uses
the construction; only the 150 coordinate sets are read.
"""

import json

from geom import Geometry

import os

import geom as _geom

_FORM = os.environ.get("W37_FORM", "std")
if _FORM == "fmx":
    _geom.set_form(_geom.form_fmx)
SUF = "" if _FORM == "std" else "_" + _FORM
from orbit_counts import build

SRC = "../q47-fmx-three-ovoid-20261205/output/w37_dual.json"


def main():
    geo = Geometry()
    mat, porbs, lorbs, N = build(geo)

    pt_of_vec = {geo.points[i]: i for i in range(geo.n)}
    line_of_pts = {frozenset(L): i for i, L in enumerate(geo.lines)}

    with open(SRC) as f:
        d = json.load(f)

    ids = []
    for ps in d["cover_lines_point_sets"]:
        key = frozenset(pt_of_vec[tuple(x)] for x in ps)
        assert len(key) == 8, ps
        lid = line_of_pts.get(key)
        assert lid is not None, ps
        ids.append(lid)
    assert len(ids) == 150 and len(set(ids)) == 150, (len(ids), len(set(ids)))
    ids = sorted(ids)
    print("3-cover lines matched in this geometry:", len(ids), flush=True)

    cnt = [0] * geo.n
    for lid in ids:
        for p in geo.lines[lid]:
            cnt[p] += 1
    hist = {v: cnt.count(v) for v in sorted(set(cnt))}
    print("points covered exactly:", hist, flush=True)
    assert hist == {3: 400}, hist

    orbit_of_line = {}
    for k, lo in enumerate(lorbs):
        for l in lo:
            orbit_of_line[l] = k
    c = [0] * 16
    for lid in ids:
        c[orbit_of_line[lid]] += 1
    print("line-orbit counts:", c, "sum", sum(c), flush=True)

    lhs = [sum(N[k][j] * c[k] for k in range(16)) for j in range(16)]
    print("aggregate sum_k N[k][j] c_k =", lhs, flush=True)
    ok = set(lhs) == {75}
    print("all equal 75 = 25*3:", ok, flush=True)

    # the object is not an orbit union, so no c_k may sit at 0 or 25 unless it is
    interior = [x for x in c if 0 < x < 25]
    print("orbit counts strictly between 0 and 25:", len(interior), flush=True)

    out = {
        "source": SRC,
        "lines_matched": len(ids),
        "point_cover_histogram": {str(k): v for k, v in hist.items()},
        "line_orbit_counts": c,
        "aggregate": lhs,
        "aggregate_all_75": ok,
        "orbit_counts_strictly_interior": len(interior),
        "note": (
            "This validates the orbit-count aggregation on a real, non-Singer-invariant "
            "solution of the line-side system at m=3."
        ),
    }
    with open("output/validate_three_cover%s.json" % SUF, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote output/validate_three_cover%s.json" % SUF, flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
