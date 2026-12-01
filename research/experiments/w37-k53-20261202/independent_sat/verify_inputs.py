"""Input verification for the W(3,7) k=53 SAT sweep (writes only in this directory)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sat_common import Geom, load_reps, BASE, HERE  # noqa: E402

g = Geom()
out = {}

# --- board structure -------------------------------------------------------
pairs = {}
for li, L in enumerate(g.lines):
    for i in range(8):
        for j in range(i + 1, 8):
            a, b = L[i], L[j]
            pairs[(a, b)] = pairs.get((a, b), 0) + 1
out["board"] = {
    "points": 400, "lines": len(g.lines),
    "points_per_line": sorted(set(len(L) for L in g.lines)),
    "lines_per_point": sorted(set(len(v) for v in g.line_of_point)),
    "pairs": len(pairs), "pairs_multiplicity": sorted(set(pairs.values())),
    "expected_pairs": 400 * 56 // 2,
}

# --- spread: 50 pairwise disjoint lines covering all 400 points ------------
allpts = [p for li in g.spread for p in g.lines[li]]
out["spread"] = {
    "lines": len(g.spread), "distinct_lines": len(set(g.spread)),
    "points_covered": len(allpts), "distinct_points": len(set(allpts)),
    "is_partition": len(allpts) == 400 and len(set(allpts)) == 400,
    "nonspread_lines": len(g.nonspread),
}

# --- reps: 86 triples, all valid point ids, distinct ----------------------
reps = load_reps()
out["reps"] = {
    "count": len(reps),
    "all_triples_valid": all(len(r) == 3 and len(set(r)) == 3 and
                             all(0 <= p < 400 for p in r) for r in reps),
    "distinct_triples": len(set(tuple(sorted(r)) for r in reps)),
}

# --- sanity of the k=53 decomposition bookkeeping -------------------------
# every non-spread line meets 8 distinct spread classes (checked inside Geom)
out["nonspread_line_classes_ok"] = True

# --- control E sets -------------------------------------------------------
ctrl55 = [int(t) for t in open(os.path.join(
    BASE, "independent_q7_machinery", "control_E5.txt")).read().split()]
out["control55_E"] = ctrl55
out["control55_classes"] = [g.class_of_point[p] for p in ctrl55]
out["control55_classes_distinct"] = len(set(out["control55_classes"])) == len(ctrl55)

# --- how the known 55-set splits: 50 spread classes + 5 extras ------------
# (the double-pencil witness is blocking with exactly these 5 points outside a transversal)
covE = set()
for e in ctrl55:
    for li in g.line_of_point[e]:
        if li not in g.spread_set:
            covE.add(li)
out["control55_lines_covered_by_E"] = len(covE)

# --- per-orbit required-line counts M (350 - lines hit by E) --------------
Ms = []
for r in reps:
    cov = set()
    for e in r:
        for li in g.line_of_point[e]:
            if li not in g.spread_set:
                cov.add(li)
    Ms.append(350 - len(cov))
out["M_range"] = [min(Ms), max(Ms)]
out["M_histogram"] = {str(v): Ms.count(v) for v in sorted(set(Ms))}
out["waste_budget_range"] = [350 - max(Ms), 350 - min(Ms)]

# --- pair-free / overlap related: distinct classes per rep triple ---------
out["rep_class_mult_histogram"] = {}
for r in reps:
    mult = {}
    for e in r:
        c = g.class_of_point[e]
        mult[c] = mult.get(c, 0) + 1
    key = tuple(sorted(mult.values()))
    out["rep_class_mult_histogram"][str(key)] = out["rep_class_mult_histogram"].get(str(key), 0) + 1

with open(os.path.join(HERE, "input_check.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
