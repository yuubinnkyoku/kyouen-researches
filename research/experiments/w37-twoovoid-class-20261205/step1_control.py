"""Step 1: assert the design parameters of W(3,7) and verify the stored 2-ovoid.

Positive control.  Nothing downstream is trusted unless this passes.
The stored 2-ovoid is read from
  research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json
and every check here is recomputed with this lane's own geometry (geom37.py).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)

from geom37 import Design37, B  # noqa: E402

STORED = os.path.join(REPO, "research", "experiments", "w35-2ovoid-class-20261201",
                      "independent_w37_m2", "result.json")
OUT = os.path.join(HERE, "output", "step1_control.json")


def all_lines_of_pg37(points, idx):
    """Every line of PG(3,7) as a frozenset of point indexes (2850 of them)."""
    lines = {}
    n = len(points)
    for i in range(n):
        x = points[i]
        for j in range(i + 1, n):
            y = points[j]
            members = set()
            for a in range(7):
                for b in range(7):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a * x[k] + b * y[k]) % 7 for k in range(4))
                    # normalise
                    for c in v:
                        if c:
                            inv = pow(c, -1, 7)
                            v = tuple((t * inv) % 7 for t in v)
                            break
                    members.add(idx[v])
            key = frozenset(members)
            if key not in lines:
                lines[key] = (i, j)
    return list(lines)


def main():
    D = Design37()
    par = D.parameters()

    # ---- hard assertions on the design -----------------------------------
    assert par["points"] == 400 == par["expected_points"], par
    assert par["lines"] == 400 == par["expected_lines"], par
    assert par["points_per_line"] == [8], par
    assert par["lines_per_point"] == [8], par
    assert par["total_incidences"] == 3200, par
    assert par["collinear_pairs"] == 11200 == par["expected_collinear_pairs"], par
    assert par["pairs_on_two_lines"] == 0, par
    assert par["all_points_isotropic"] is True
    assert par["each_line_totally_isotropic"] is True
    assert sum(len(x) for x in D.point_lines) == 3200

    # ---- load the stored 2-ovoid ----------------------------------------
    with open(STORED) as f:
        res = json.load(f)
    S = sorted(res["ovoid_m2"])
    assert len(S) == len(set(S)) == 100, len(S)

    # ---- verify it: line histogram exactly {2: 400} ----------------------
    ok, info = D.is_m_ovoid(S, 2)
    assert ok, info
    mask = 0
    for p in S:
        mask |= 1 << p
    hist_mask = D.line_histogram_mask(mask)
    assert hist_mask == {2: 400}, hist_mask

    # ---- second code path: set intersections instead of bit masks --------
    Sset = set(S)
    hist2 = {}
    for L in D.lines:
        c = len(set(L) & Sset)
        hist2[c] = hist2.get(c, 0) + 1
    assert hist2 == {2: 400}, hist2

    # double counting |S| * 8 = 2 * 400
    assert len(S) * 8 == 2 * 400

    # induced collinearity degree: every point of S has exactly 8 neighbours in S
    deg = {}
    for p in S:
        d = 0
        for li in D.point_lines[p]:
            d += sum(1 for x in D.lines[li] if x != p and x in Sset)
        deg[p] = d
    assert set(deg.values()) == {8}, sorted(set(deg.values()))

    # no isotropic line inside S
    assert all(len(set(L) & Sset) < 8 for L in D.lines)

    # ---- the condition constrains ONLY isotropic lines -------------------
    idx = {p: i for i, p in enumerate(D.points)}
    pg_lines = all_lines_of_pg37(D.points, idx)
    iso = {frozenset(L) for L in D.lines}
    noniso_hist = {}
    noniso = 0
    for L in pg_lines:
        if L in iso:
            continue
        noniso += 1
        c = len(L & Sset)
        noniso_hist[c] = noniso_hist.get(c, 0) + 1
    assert noniso == 2850 - 400 == 2450, noniso
    assert sorted(noniso_hist) == [0, 1, 2, 3, 4], sorted(noniso_hist)

    out = {
        "design": par,
        "stored_2ovoid": {
            "path": os.path.relpath(STORED, REPO).replace("\\", "/"),
            "size": len(S),
            "line_histogram": {str(k): v for k, v in sorted(hist_mask.items())},
            "verified_2ovoid_exactly": True,
            "induced_collinearity_degrees": sorted(set(deg.values())),
            "no_isotropic_line_inside": True,
            "point_list": S,
        },
        "non_isotropic_lines": {
            "count": noniso,
            "total_lines_of_PG(3,7)": len(pg_lines),
            "load_histogram_of_stored_2ovoid": {str(k): v for k, v in sorted(noniso_hist.items())},
            "note": "the m-ovoid condition constrains only the 400 isotropic lines; "
                    "non-isotropic lines take 0..4 points, so this is genuinely a "
                    "condition on W(3,7)'s line set and not a PG(3,7) blocking condition",
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "stored_2ovoid"} | {
        "stored_2ovoid": {k: v for k, v in out["stored_2ovoid"].items() if k != "point_list"}}, indent=1))


if __name__ == "__main__":
    main()
