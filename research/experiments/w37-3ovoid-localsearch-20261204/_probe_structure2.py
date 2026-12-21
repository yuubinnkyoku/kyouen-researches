"""temporary probe 2: is the (two points, 7 + 7 lines) pattern universal?"""
import json

import numpy as np

from search import Problem


def structure(prob, idx):
    loads = prob.loads(prob.mask_of(idx))
    bad = np.flatnonzero(loads != 3)
    under = [int(L) for L in bad if loads[L] < 3]
    over = [int(L) for L in bad if loads[L] > 3]
    def common(ls):
        if not ls:
            return None
        s = set(prob.line_points[ls[0]].tolist())
        for L in ls[1:]:
            s &= set(prob.line_points[L].tolist())
        return sorted(s)
    cu, co = common(under), common(over)
    return {
        "defect": prob.defect(loads),
        "n_under": len(under), "n_over": len(over),
        "under_concurrent": len(cu or []) == 1,
        "over_concurrent": len(co or []) == 1,
        "under_point": cu[0] if cu and len(cu) == 1 else None,
        "over_point": co[0] if co and len(co) == 1 else None,
    }


def main():
    d = json.load(open("output/best.json", encoding="utf-8"))
    prob = Problem(7, 3)
    inc = [r["best_set"] for r in d["campaign"]["per_restart"]]
    stats = [structure(prob, s) for s in inc]
    n_under7 = sum(1 for s in stats if s["n_under"] == 7 and s["n_over"] == 7)
    both_conc = sum(1 for s in stats if s["under_concurrent"] and s["over_concurrent"])
    print("incumbents", len(stats))
    print("with 7 under + 7 over:", n_under7)
    print("both families concurrent:", both_conc)
    print("defects:", sorted(set(s["defect"] for s in stats)))
    pairs = [(s["over_point"], s["under_point"]) for s in stats]
    print("distinct (over point, under point) pairs:", len(set(pairs)))
    print("example pairs:", pairs[:5])
    xs = set(p[0] for p in pairs if p[0] is not None)
    ys = set(p[1] for p in pairs if p[1] is not None)
    print("distinct over-points:", len(xs), "distinct under-points:", len(ys))

    # details of the headline incumbent
    s0 = inc[0]
    st = stats[0]
    loads = prob.loads(prob.mask_of(s0))
    x, y = st["over_point"], st["under_point"]
    print("headline: over point", x, "in S?", bool(s0.count(x)),
          "| under point", y, "in S?", bool(s0.count(y)))
    print("  x^perp cap S:", int((np.isin(np.flatnonzero(prob.W.form_mat[x] == 0), s0)).sum()),
          " y^perp cap S:", int((np.isin(np.flatnonzero(prob.W.form_mat[y] == 0), s0)).sum()))
    print("  loads on the 8 lines through x:", sorted(int(loads[L]) for L in prob.pt_lines[x]))
    print("  loads on the 8 lines through y:", sorted(int(loads[L]) for L in prob.pt_lines[y]))
    print("  line xy load:", int(loads[prob.pair_line[x, y]]),
          " x~y:", bool(prob.col[x, y]))
    # order of the two points
    print("  is the line xy among the 386 satisfied lines?",
          int(loads[prob.pair_line[x, y]]) == 3)


if __name__ == "__main__":
    main()
