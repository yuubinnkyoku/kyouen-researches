#!/usr/bin/env python3
"""Aggregate round23 evidence from raw logs/JSON into results_summary.json."""
import json
import re
from pathlib import Path

import numpy as np

from geom import Geom

g = Geom()
main = json.loads(Path("main_compact_w16_seed1.json").read_text())
lp = json.loads(Path("lp_probe.json").read_text())

log = Path("logs/main_compact_w16_seed1.log").read_text(errors="replace").splitlines()
progress = []
for ln in log:
    if re.match(r"^#(Bound|\d|Model|Done)", ln) or ln.startswith(("Starting search", "status:", "objective:", "best_bound:", "walltime:", "The solution hint")):
        progress.append(ln)
# aggregate per-worker stats from the Search stats table
workers = {}
in_stats = False
for ln in log:
    if ln.startswith("Search stats"):
        in_stats = True
        continue
    if in_stats:
        m = re.match(r"\s+'([^']+)':\s+(.*)$", ln)
        if not m:
            if workers:
                break
            continue
        nums = [int(x.replace("'", "")) for x in m.group(2).split()]
        if len(nums) >= 7:
            workers[m.group(1)] = {
                "bools": nums[0], "conflicts": nums[1], "branches": nums[2],
                "restarts": nums[3], "backtrack_to_root": nums[4], "backtrack": nums[5],
                "bool_propagations": nums[6],
                "integer_propagations": nums[7] if len(nums) > 7 else None,
            }
totals = {k: sum(w.get(k) or 0 for w in workers.values()) for k in
          ("conflicts", "branches", "restarts", "bool_propagations", "integer_propagations")}

summary = {
    "task": "task-105", "round": 23, "scratch": "scratch/y0-global-round23",
    "question": "Global minimum of E=sum_p(load_p-2)^2 over 100 free lines from the 300 lines outside fixed Y0 in W(3,7); E=0 would be a valid 2-cover disjoint from Y0.",
    "inputs": {
        "geometry": "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt",
        "hints": "research/experiments/w37-y0-plateau-round21-20261227/results_summary.json (E16.all_four_distinct_masks_hex; E24_new_masks[].hex)",
        "geom_sha256": "07bbe155d54718cb7c238a3b1ebdbb720eaee41ea5ca1834b0cfd3502eba2826",
    },
    "observations": {"NP": 400, "NFREE": 300, "free_incidence_degree_per_point": 6,
                     "lines_per_free_line": 8, "total_incidences_selected": 800,
                     "intersecting_free_pairs": 6000, "free_collinearity_graph": "40-regular on 300 vertices"},
    "formulation": {
        "variables": "x_l Bool for 300 free lines, sum x=100; L_p IntVar 0..6 = sum of 6 incident x; I_p IntVar 0..15; objective minimize sum_p I_p = I (integer)",
        "cost": "I_p = C(L_p,2); integer convex-hull chord inequalities I_p >= a*L_p - a(a+1)/2, a=1..5, tight at every integer L_p in 0..6",
        "identity": "E = 2*I - 800 = 2*(I-400) = 2*Q; Q=I-400 is a nonnegative integer for every feasible 100-line mask",
        "valid_cut": "sum I_p >= 400 (Cauchy-Schwarz/incidence count)",
        "hint": "E16:0 (E=16, I=408) complete feasible hint; E16:1..3 and E24:0..2 independently validated as tracked hints (E24 unused in main run)",
        "no_fixed_lines": True, "neighborhood_restrictions": "none",
    },
    "lp_probes": lp["variants"],
    "lp_note": "All LP relaxations (HiGHS, continuous) have optimal objective I=400 (Q=0) or weaker; the pair-AND relaxation without the valid Q>=0 cut goes to Q=-400. LP alone gives no positive lower bound on E.",
    "main_run": {k: main[k] for k in main if k not in ("chosen_local", "chosen_orig", "low", "high", "other")},
    "main_progress_log_lines": progress,
    "main_worker_stats": workers,
    "main_worker_totals": totals,
    "pilot_runs": [],
    "bottom_line": {
        "status": main["status"],
        "incumbent_E": main["E"], "incumbent_I": main["I"],
        "best_bound_I_raw": main["raw_best_bound"],
        "rigorous_lower_bound_I": main["I_lower_bound_int"],
        "rigorous_lower_bound_Q": main["Q_lower_bound_int"],
        "rigorous_lower_bound_E_even": main["E_lower_bound_even"],
        "proved_optimal": False, "proved_no_E_below_16": False,
        "E0_witness_found": False, "new_E16_mask_found": False,
        "summary": "Time-limited FEASIBLE incumbent E=16 (the E16:0 hint itself); dual bound never improved beyond the trivial I>=400 (Q>=0, E>=0). No global nonexistence proof and no E0/E<16 witness. Status at 1200s is FEASIBLE (gap unclosed), equivalently timeout-UnKNOWN with incumbent.",
    },
    "honest_limits": [
        "The run proves nothing beyond the trivial E>=0. It is not a global non-existence proof for E<16 and not a proof of E>=16.",
        "No E0 and no E<16 mask was returned; the only incumbent is the supplied tracked E16:0 hint, independently revalidated.",
        "Pilot runs of the element-table compact variant and the combined pair-AND variant did not reach search start within their 8s budget; their UNKNOWN/raw-bound-0 rows carry no useful E bound and were not used for claims.",
        "Single long run: w16, seed1, OR-Tools CP-SAT 9.15.6755, deterministic time limit 1200s, compact chord model. No second long run or decision-form (E<=14/E<=7) refutation run was completed within the ~35 min timebox.",
    ],
}
for f in ("pilot_compact_element.json", "pilot_combined.json"):
    d = json.loads(Path(f).read_text())
    summary["pilot_runs"].append({k: d.get(k) for k in ("tag", "model", "element", "status", "wall_s", "raw_objective", "raw_best_bound", "hint")})
Path("results_summary.json").write_text(json.dumps(summary, indent=1))
print(json.dumps({"totals": totals, "bottom_line": summary["bottom_line"]}, indent=1))
