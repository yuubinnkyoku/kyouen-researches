"""Merge w52.c counts + classify.json + verify_geom.json into census.json."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
cl = json.load(open(os.path.join(HERE, "classify.json")))
vg = json.load(open(os.path.join(HERE, "verify_geom.json")))

table = []
for e in cl["census"]:
    d = {"definition": e["definition"],
         "block_system": e["block_system"],
         "m": e["m"],
         "size_of_set": e["set_sizes"][0] if e.get("set_sizes") else (21 * e["m"] if e["definition"] == "defa" else 9 * e["m"]),
         "exists": e["count"] > 0,
         "count": e["count"],
         "n_orbits": e.get("n_orbits"),
         "orbit_sizes": e.get("orbit_sizes"),
         "reverified": e.get("reverified_failures") == 0,
         "all_distinct": e.get("distinct")}
    if e.get("orbits"):
        d["class_invariants"] = [{"orbit_size": o["orbit_size"],
                                  "stabilizer_order": o["stab_order"],
                                  "line_intersection_profile": o["line_intersection_profile"],
                                  "induced_collinearity_edges": o["induced_collinearity_edges"],
                                  "rep_mask_hex": o["representative_mask_hex"],
                                  "rep_points": o["representative_points"]} for o in e["orbits"]]
    table.append(d)

out = {
  "space": {
    "name": "W(5,2)",
    "model": "points = 1-spaces of F_2^6 (63 nonzero vectors); B(x,y)=x0y1+x1y0+x2y3+x3y2+x4y5+x5y4 over F_2",
    "points": 63, "lines": 315, "planes_maximal_totally_isotropic": 135,
    "points_per_line": 3, "points_per_plane": 7,
    "lines_per_point": 15, "planes_per_point": 15,
    "lines_per_plane": 7, "planes_per_line": 3,
    "collinearity_graph": "srg(63,30,13,15)",
    "spectrum": {"30": 1, "3": 35, "-5": 27},
    "group": "Sp(6,2), order 1451520",
    "verification": vg},
  "double_counting": {
    "def_a": "|S|*15 = 315*m  =>  |S| = 21m  =>  m in {0,1,2,3}",
    "def_b": "|S|*15 = 135*m  =>  |S| = 9m   =>  m in {0,...,7}"},
  "max_cap_collinearity_graph": cl["max_cap_size"],
  "hoffman_bound_on_cap": vg["hoffman_alpha_bound"],
  "table": table,
  "conclusions": {
    "def_a_lines": "m-ovoids (meet every LINE in m points) exist only for m=0 (empty set) and m=3 (all 63 points); each is a single orbit. No 1-ovoid (21 points), no 2-ovoid (complement of a 1-ovoid).",
    "def_b_planes": "m-ovoids (meet every PLANE in m points) exist exactly for m in {0,3,4,7}: m=0 empty (1), m=3 with 13384 sets in 3 orbits (sizes 28,1260,12096), m=4 the 13384 complements (3 orbits, same sizes), m=7 the whole space (1). m=1,2,5,6 do not exist.",
    "ovoid_control": "A 1-ovoid w.r.t. lines would be 21 pairwise non-collinear points (a cap); the exact maximum cap of the collinearity graph is 7 (< 21), so no 1-ovoid exists. Analytic control: Hoffman bound gives alpha <= 9 < 21."},
  "literature": {
    "source": "Ceria-Pavese, 'The m-ovoids of W(5,2)', arXiv:2207.01128 / Innovations in Incidence Geometry",
    "their_definition": "meets every MAXIMAL totally isotropic subspace (plane) in m points = our definition (b)",
    "their_result": "W(5,2) has m-ovoids iff m=3, exactly three pairwise non-isomorphic examples (one from an elliptic quadric Q-(5,2), two others)",
    "match": "YES: our def (b) census gives 13384 3-ovoids in exactly 3 Sp(6,2)-orbits, distinguished by Sp-invariants (line-intersection profile). They restrict to m <= 3; the m=4 case is the trivial complement of m=3."},
  "labels": {
    "PROVED": ["|S| = 21m (def a) and |S| = 9m (def b) by double counting",
               "a 1-ovoid w.r.t. lines is a cap, so alpha <= 9 (Hoffman) implies no 1-ovoid"],
    "VERIFIED": ["exhaustive backtracking over all 2^63 subsets (sound pruning) for every m under both definitions",
                 "every reported set re-checked against all 315 lines / 135 planes in an independent Python implementation",
                 "orbit decomposition under the transvection subgroup H <= Sp(6,2)",
                 "exact maximum cap = 7 by exhaustive branch and bound"],
    "HEURISTIC": ["identification of which of the three 3-ovoid classes is the elliptic-quadric one"]}
}
json.dump(out, open(os.path.join(HERE, "census.json"), "w"), indent=1)
print("wrote census.json")
for t in table:
    print(t["definition"], t["m"], t["count"], t["n_orbits"], t["orbit_sizes"])
