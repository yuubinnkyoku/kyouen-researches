"""Anatomy of the defect-14 incumbents of W(3,7) for m = 3.

This is a *description* of what the search converges to, not a theorem.

For every one of the 200 independent incumbents of search.py (and of the
variant runs) the line-load pattern is the same:

    load 2 : 7 lines      load 3 : 386 lines      load 4 : 7 lines

and, in all 200 cases, the 7 underfull lines are concurrent in a point y, the
7 overfull lines are concurrent in a point x, x and y are collinear, the shared
line xy has load 3, and x, y are both outside S.  Consequently

    |S cap x^perp| = 7*4 + 3 = 31   (a 3-ovoid would give (q+1)m = 24)
    |S cap y^perp| = 7*2 + 3 = 17   (= (q+1)m - q = 17, the value a 3-ovoid
                                     with y in S would have)

so the incumbent is "one overfull tangent plane glued to one underfull tangent
plane along a satisfied line".  The 200 incumbents realise 200 distinct (x,y)
pairs and 200 distinct point sets: the attractor is a whole family, not one
configuration.

The script reports the same statistics for the incumbents saved in
output/best.json; the deeper variant runs are checked by their own artifacts.
"""

from __future__ import annotations

import json

import numpy as np

from search import Problem


def common_point(prob, lines):
    if not lines:
        return None
    s = set(prob.line_points[lines[0]].tolist())
    for L in lines[1:]:
        s &= set(prob.line_points[L].tolist())
    return sorted(s)


def anatomy(prob, idx):
    loads = prob.loads(prob.mask_of(idx))
    bad = np.flatnonzero(loads != prob.m)
    under = [int(L) for L in bad if loads[L] < prob.m]
    over = [int(L) for L in bad if loads[L] > prob.m]
    cu, co = common_point(prob, under), common_point(prob, over)
    row = {
        "defect": prob.defect(loads),
        "load_histogram": prob.histogram(loads),
        "n_underfull": len(under),
        "n_overfull": len(over),
        "underfull_concurrent": len(cu or []) == 1,
        "overfull_concurrent": len(co or []) == 1,
        "under_point": cu[0] if cu and len(cu) == 1 else None,
        "over_point": co[0] if co and len(co) == 1 else None,
    }
    if row["under_point"] is not None and row["over_point"] is not None:
        x, y = row["over_point"], row["under_point"]
        row["points_collinear"] = bool(prob.col[x, y])
        row["shared_line_load"] = int(loads[prob.pair_line[x, y]])
        row["x_in_S"] = bool(x in idx)
        row["y_in_S"] = bool(y in idx)
        row["S_in_x_perp"] = int(np.isin(np.flatnonzero(prob.W.form_mat[x] == 0), idx).sum())
        row["S_in_y_perp"] = int(np.isin(np.flatnonzero(prob.W.form_mat[y] == 0), idx).sum())
    return row


def main():
    d = json.load(open("output/best.json", encoding="utf-8"))
    prob = Problem(7, 3)
    inc = [r["best_set"] for r in d["campaign"]["per_restart"]]
    rows = [anatomy(prob, s) for s in inc]
    n = len(rows)
    print(f"incumbents analysed: {n}")
    print("defects:", sorted(set(r["defect"] for r in rows)))
    print("load histograms:",
          sorted({tuple(sorted(r["load_histogram"].items())) for r in rows}))
    print("7 under + 7 over:",
          sum(1 for r in rows if r["n_underfull"] == 7 and r["n_overfull"] == 7))
    print("both families concurrent:",
          sum(1 for r in rows if r["underfull_concurrent"] and r["overfull_concurrent"]))
    print("x,y collinear with shared line of load 3:",
          sum(1 for r in rows if r.get("points_collinear")
              and r.get("shared_line_load") == 3))
    print("x not in S and y not in S:",
          sum(1 for r in rows if r.get("x_in_S") is False and r.get("y_in_S") is False))
    print("|S cap x^perp| values:", sorted({r.get("S_in_x_perp") for r in rows}))
    print("|S cap y^perp| values:", sorted({r.get("S_in_y_perp") for r in rows}))
    pairs = {(r.get("over_point"), r.get("under_point")) for r in rows}
    print("distinct (x,y) pairs:", len(pairs), " distinct incumbents:",
          len({tuple(sorted(s)) for s in inc}))
    print("target loads for a true 3-ovoid: (q+1)m = 24 outside S, "
          "(q+1)m - q = 17 for a point of S")
    out = {
        "n_incumbents": n,
        "defects": sorted(set(r["defect"] for r in rows)),
        "load_histograms": sorted({tuple(sorted(r["load_histogram"].items()))
                                   for r in rows}),
        "n_with_7_under_7_over": sum(1 for r in rows
                                     if r["n_underfull"] == 7 and r["n_overfull"] == 7),
        "n_both_families_concurrent": sum(
            1 for r in rows if r["underfull_concurrent"] and r["overfull_concurrent"]),
        "n_collinear_shared_line_satisfied": sum(
            1 for r in rows if r.get("points_collinear")
            and r.get("shared_line_load") == 3),
        "n_both_points_outside_S": sum(
            1 for r in rows if r.get("x_in_S") is False and r.get("y_in_S") is False),
        "S_in_x_perp_values": sorted({r.get("S_in_x_perp") for r in rows}),
        "S_in_y_perp_values": sorted({r.get("S_in_y_perp") for r in rows}),
        "n_distinct_pairs": len(pairs),
        "n_distinct_incumbents": len({tuple(sorted(s)) for s in inc}),
        "three_ovoid_reference": {"S_in_x_perp": 24, "S_in_y_perp": 17},
        "rows": rows,
    }
    with open("output/structure.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("wrote output/structure.json")


if __name__ == "__main__":
    main()
