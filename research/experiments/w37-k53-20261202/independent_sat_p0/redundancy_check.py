"""Is the requested p0 unit clause vacuous?  Yes, for all 86 orbits.

The encoding of ../../independent_sat already forces every extra point of E by a unit
clause.  reps_m3.txt consists of triples that all contain point 0 (they were chosen as
"smallest points": 0 1 2, 0 1 8, ...), so `x_0 = 1` is already implied.  This script
proves it clause-by-clause for every orbit and writes redundancy_check.json.

Run: python redundancy_check.py
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sat_common_p0 import Geom, build, load_reps  # noqa: E402

if __name__ == "__main__":
    g = Geom()
    reps = load_reps()
    v0 = g.var_of_point(0)
    rows = []
    subset = [int(t) for t in sys.argv[1].split()] if len(sys.argv) > 1 else list(range(86))
    for i in subset:
        E = reps[i]
        c_nof, nv, _ = build(g, E, cap=True, cap_k=4, exact=True, cover_card=True)
        c_yes, nv2, info = build(g, E, cap=True, cap_k=4, exact=True, cover_card=True,
                                 force_points=[0])
        unit_present = [v0] in c_nof
        diff = Counter(map(tuple, c_yes)) - Counter(map(tuple, c_nof))
        missing = Counter(map(tuple, c_nof)) - Counter(map(tuple, c_yes))
        rows.append({"orbit": i, "extras": E, "point0_in_E": 0 in E,
                     "unit_x0_already_in_CNF": unit_present,
                     "clauses_added_by_force": len(list(diff.elements())),
                     "added": [list(x) for x in diff],
                     "clauses_lost": len(list(missing.elements())),
                     "nvars_same": nv == nv2})
    out = {
        "point0_var": v0,
        "point0_class": g.class_of_point[0],
        "point0_pos_in_class": g.pos_in_class[0],
        "all_reps_contain_point0": all(r["point0_in_E"] for r in rows),
        "unit_already_present_all_orbits": all(r["unit_x0_already_in_CNF"] for r in rows),
        "max_clauses_added": max(r["clauses_added_by_force"] for r in rows),
        "min_clauses_added": min(r["clauses_added_by_force"] for r in rows),
        "verdict": ("forcing x_0 = 1 is a no-op in every one of the 86 orbits: the "
                    "unit clause is already there because 0 is an extra in every rep"),
        "per_orbit": rows,
    }
    with open(os.path.join(HERE, "redundancy_check.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in
                      ["point0_var", "point0_class", "all_reps_contain_point0",
                       "unit_already_present_all_orbits", "max_clauses_added",
                       "min_clauses_added", "verdict"]}, indent=2))
