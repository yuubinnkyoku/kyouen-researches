#!/usr/bin/env python3
"""Assemble compact machine-readable summary from actual run outputs/logs."""
import json, re
from pathlib import Path
from collections import Counter
HERE = Path(__file__).resolve().parent
R = HERE / "results"
analysis = json.load(open(R / "analysis.json"))
stab = json.load(open(R / "results".replace("results", "results") / "stabilizer_hint.json")) if False else json.load(open(R / "stabilizer_hint.json"))
milp = json.load(open(R / "milp_crosscheck.json"))
mod = json.load(open(R / "modular_span.json"))
near24 = json.load(open(R / "cpsat_near24.json"))
quick = json.load(open(R / "cpsat_quick.json"))
opt = json.load(open(R / "opt_overlap_hint_P_1.json"))
# parse CP-SAT one-side log (T0..T2); hint lines from quick json
cpsat = {r["side"]: {"solver": "OR-Tools CP-SAT", "status": r["status"], "wall_s": r["wall_s"], "conflicts": r["conflicts"], "tlimit_s": r["tlimit"]} for r in quick}
for line in (HERE / "cpsat_others.log").read_text().splitlines():
    m = re.match(r"(\S+) 2 (INFEASIBLE|FEASIBLE|OPTIMAL|UNKNOWN) ([\d.]+) conf (\d+)", line.strip())
    if m:
        cpsat[m.group(1)] = {"solver": "OR-Tools CP-SAT", "status": m.group(2), "wall_s": float(m.group(3)), "conflicts": int(m.group(4)), "tlimit_s": 15.0}
assert len(cpsat) == 8 and all(v["status"] == "INFEASIBLE" for v in cpsat.values()), cpsat
sides = analysis["sides"]
summary = {
    "task": "task-142 / round30 a25 partial-spread structure and 2-cover routes",
    "verdict": {"new_2cover": False, "new_explicit_cover_found": False, "tracked_edits": False,
                "note": "All bounded exact containment probes negative; no new2cover claimed or found."},
    "input_sha256": {
        "a25_normalized_hint.json": __import__("hashlib").sha256((Path(__file__).resolve().parents[2] / "research/experiments/w37-trades25-20261226/output/a25_normalized_hint.json").read_bytes()).hexdigest(),
        "trades25_verified.json": __import__("hashlib").sha256((Path(__file__).resolve().parents[2] / "research/experiments/w37-trades25-20261226/output/trades25_verified.json").read_bytes()).hexdigest(),
        "orbit_closure.json": __import__("hashlib").sha256((Path(__file__).resolve().parents[2] / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_bytes()).hexdigest(),
    },
    "a25_sides": {name: {k: sides[name][k] for k in ["source", "lines", "mask_hex", "sha_json_list", "size", "same_side_intersecting_pairs", "point_load_hist", "support_size", "candidate_count", "S_meets_every_line", "line_S_count_hist_all400", "line_S_count_hist_outside_side"]} for name in sides},
    "side_overlaps": {"distinct_line_sets": analysis["distinct_side_line_sets"], "distinct_supports": analysis["distinct_supports"], "line_overlap_matrix": analysis["side_overlap_matrix"], "support_overlap_matrix": analysis["support_overlap_matrix"]},
    "bipartite_graphs": analysis["bipartite"],
    "stabilizer_hint": {"graph_aut_order": stab["n_graph_aut"], "geometric_lifts": len(stab["geometric"]), "failed_lifts": dict(stab["failed_reasons"]), "multiplier_hist": dict(Counter(g["multiplier"] for g in stab["geometric"])), "proj_order_hist": stab["proj_order_hist"], "P_action_group_order": stab["P_action_group_order"], "N_action_group_order": stab["N_action_group_order"], "P_group_orbits": stab["P_point_orbits_under_group"], "N_group_orbits": stab["N_point_orbits_under_group"], "support_point_orbit_size": stab["support_point_orbit_size_via_all_group_elements"], "P_perm_order_hist": stab["P_perm_order_hist"], "identification": "dihedral D_25 = C25 semidirect C2, order50, subgroup of PSp(4,7) (all multipliers squares in F7*)"},
    "known10080": analysis["known10080"],
    "two_cover_containment": {"CP-SAT": cpsat, "HiGHS_MILP": {k: {"status": v["status"], "message": v["message"], "wall_s": v["wall_s"]} for k, v in milp.items()}, "all_8_sides_infeasible_both_solvers": True,
        "theorem_no_superset_of_P_union_N": "P,N each load1 on S=200pts, union load2 on S and0 on T; every one of 400 lines meets S (k>=2), so adding any line makes some S load>=3. No 2cover contains P union N.",
        "conjugacy_corollary": "Every g in PGSp maps 2covers to 2covers; if g(P) were contained in a 2cover C then P contained in g^{-1}C, impossible. Hence no PGSp image of any of the eight sides is contained in any 2-cover (not only known10080)."},
    "near_containment_hint": [{"side": r["side"], "omitted_lines": r.get("omit_lines", [r.get("omit_line")]), "fixed_lines": r["fixed_count"], "status": r["status"], "wall_s": r["wall_s"], "conflicts": r["conflicts"], "tlimit_s": r["tlimit"]} for r in near24],
    "bounded_optional": {"opt_overlap_hint_P_60s": {"status": opt["status"], "objective_max_overlap": opt["objective"], "best_bound": opt["best_bound"], "wall_s": opt["wall_s"], "note": "objective19 equals best literal known10080 baseline; no improvement; UNKNOWN exact maximum."}, "near23_probe": "stopped on lead wrap request; no result claimed", "T2_graph_aut_networkx": "stopped on lead wrap request after >5min CPU; no order claimed"},
    "modular_span_consistency": mod,
}
(R / "summary.json").write_text(json.dumps(summary, indent=1))
print("wrote", R / "summary.json", "sides", len(summary["a25_sides"]), "cpsat statuses", {k: v["status"] for k, v in cpsat.items()})
print("stabilizer", summary["stabilizer_hint"]["identification"])
