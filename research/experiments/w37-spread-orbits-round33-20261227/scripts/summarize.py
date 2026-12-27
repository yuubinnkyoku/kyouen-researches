#!/usr/bin/env python3
"""Extract compact headline results from results/orbit_results.json."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
d = json.load(open(ROUND / "results/orbit_results.json", encoding="utf-8"))
out = {
    "round": "spread-orbits-round33",
    "group_order": d["group"],
    "spread_orbits": d["spread_orbits"],
    "ordered_pair_orbits": {},
    "unordered_side_pair_orbits": {},
    "anchored_rows": d["anchored_K3551_rows_crosscheck"],
    "fixed_S0_anchors": d["fixed_S0_anchors"],
    "global_pullback": d["global_pullback"],
    "corollary": d["corollary"],
    "timings_sec": d["timings_sec"],
    "sources": {"pack": d["pack"], "generators": d["generators"], "geometry": d["geometry"]},
}
for kind in ("8", "1"):
    po = d["ordered_pair_orbits"][kind]
    out["ordered_pair_orbits"]["intersection" + kind] = {
        "total": po["total_ordered_pairs"],
        "orbit_sizes": po["orbit_sizes"],
        "orbits": [
            {k: o[k] for k in (
                "orbit_id", "ordered_pairs", "representative_ordered_pair",
                "stabilizer_order_in_G", "fixed_S0_slice_partner_count",
                "fixed_S0_slice_D_distinct", "fixed_S0_slice_R_distinct_anchors",
                "pullback_distinct_anchors_hit", "pullback_anchor_hit_multiplicity_hist")}
            for o in po["orbits"]
        ],
        "transpose_of_ordered_orbit": po["transpose_of_ordered_orbit"],
    }
    out["unordered_side_pair_orbits"]["intersection" + kind] = po["unordered_side_pair_orbits"]
with open(ROUND / "results/summary.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("wrote", ROUND / "results/summary.json")
