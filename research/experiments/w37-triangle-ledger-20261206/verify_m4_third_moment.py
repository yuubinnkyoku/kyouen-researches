"""Upgrade K1710's m=4 row from a prediction to a measurement.

K1710 wrote the collinear-triple count X of an m-ovoid of W(3,7) as a function
of the plane type alone,

    X = [ sum_planes C(|S cap Pi|, 3) - C(|S|, 3) ] / q ,
    X = 400 * C(m,3) + (non-isotropic part) ,

and tabulated X = 2100, 8100, 19800, 67500 for m = 2, 3, 4, 6.  It could check
m = 2 and m = 6 against committed objects but had no m = 4 object, so it listed
the m = 4 row (X = 19800, isotropic part 1600, non-isotropic part 18200) as a
prediction.

That object does exist in this repo: the Singer-orbit union
research/experiments/w37-dualside-census-20261205/output/census_q7.json
point_side["4"]["z"] is a 200-point set, and K1686 already measured its induced
collinearity graph (2400 edges, degree 24, 1600 triangles, lambda = 2).  This
script re-verifies that the set is an exact 4-ovoid and measures its third
moment on all 2850 lines of PG(3,7), so the m = 4 row becomes a measurement.

It also re-measures m = 2 and m = 6 so that all three rows are produced by one
script from committed data, with the counts asserted.
"""

import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(HERE, "..", "w37-dualside-census-20261205"))
sys.path.insert(0, os.path.join(HERE, "..", "w37-thas-envelope-20261205"))

import geom  # noqa: E402
from quadrangle_ledger import all_pg_lines  # noqa: E402

Q = 7
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)


def main():
    pts, idx, raw = geom.build(Q)
    n = len(pts)
    assert n == 400, n
    iso = [frozenset(L) for L in raw]
    assert len(iso) == 400, len(iso)

    pg = all_pg_lines(pts, idx, Q)
    assert len(pg) == 2850, len(pg)
    iso_set = set(iso)
    noniso = [L for L in pg if L not in iso_set]
    assert len(noniso) == 2450, len(noniso)

    cpath = os.path.join(HERE, "..", "w37-dualside-census-20261205", "output",
                         "census_q7.json")
    census = json.load(open(cpath))
    # m = 2 lives in the independent 2-ovoid campaign (same point ordering);
    # m = 4 and m = 6 are the committed Singer-orbit unions of the census.
    p2 = os.path.join(HERE, "..", "w35-2ovoid-class-20261201",
                      "independent_w37_m2", "result.json")
    m2 = json.load(open(p2))["ovoid_m2"] if os.path.exists(p2) else None
    sources = {2: m2, 4: None, 6: None}

    res = {"design": {"points": n, "isotropic": len(iso), "pg_lines": len(pg),
                      "non_isotropic": len(noniso)}, "rows": {}}

    for m in (2, 4, 6):
        if sources[m] is not None:
            S = frozenset(sources[m])
        else:
            z = census["point_side"][str(m)]["z"]
            S = frozenset(j for j, v in enumerate(z) if v)
        assert len(S) == m * (Q * Q + 1), (m, len(S))

        iso_hist = Counter(len(L & S) for L in iso)
        assert dict(iso_hist) == {m: 400}, (m, dict(iso_hist))

        # collinear triples on all 2850 lines
        X = sum(len(L & S) * (len(L & S) - 1) * (len(L & S) - 2) // 6 for L in pg)
        iso3 = 400 * (m * (m - 1) * (m - 2) // 6)
        # plane type: |S cap Pi| in {(q+1)m - q, (q+1)m} by K1642
        plane_type = sorted({(Q + 1) * m - Q, (Q + 1) * m})
        pred = ((Q + 1) * m - Q)
        # forced value from the plane type alone
        n_in = m * (Q * Q + 1)          # |S|; poles in S
        n_planes = n
        assert n_planes == 400
        X_pred = (n_in * (pred * (pred - 1) * (pred - 2) // 6)
                  + (n_planes - n_in) * ((pred + Q) * (pred + Q - 1) * (pred + Q - 2) // 6)
                  - (len(S) * (len(S) - 1) * (len(S) - 2) // 6)) // Q

        res["rows"][str(m)] = {
            "size": len(S),
            "iso_load_histogram": {str(k): v for k, v in sorted(iso_hist.items())},
            "collinear_triples_X_measured": X,
            "collinear_triples_X_from_plane_type": X_pred,
            "isotropic_part": iso3,
            "non_isotropic_part": X - iso3,
            "plane_type": plane_type,
            "match": X == X_pred,
        }
        print(f"[m={m}] size={len(S)} iso_load={dict(iso_hist)} "
              f"X_measured={X} X_plane_type={X_pred} iso={iso3} "
              f"noniso={X - iso3} match={X == X_pred}", flush=True)

    json.dump(res, open(os.path.join(OUT, "k1710_m4_third_moment.json"), "w"),
              indent=1)
    print("wrote", os.path.join(OUT, "k1710_m4_third_moment.json"))


if __name__ == "__main__":
    main()
